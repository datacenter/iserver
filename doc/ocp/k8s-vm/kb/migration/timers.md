# Virtual Machine migration duration and timers

[[Back]](./README.md)

A live migration in OpenShift Virtualization typically takes 1 to 5 seconds for small, idle VMs and tens of seconds to several minutes for large or memory-heavy VMs.

Because KubeVirt uses QEMU/libvirt PreCopy live migration by default—copying RAM pages iteratively over the network while the VM stays running—total duration comes down to a race between how fast the network can copy memory and how fast the guest OS modifies ("dirties") memory

## Total migration timeout

There is no such field defined. Instead, the overall completion timeout is calculated dynamically per VM by multiplying completionTimeoutPerGiB by the VM's total migratable data size (RAM + non-shared ephemeral/container disks).
- guest RAM: spec.domain.memory.guest or resources.requests.memory
- non-shared disks: containerDisk, emptyDisk, and cloudInitNoCloud volumes

Note: The only fixed, static timer in the migration configuration is progressTimeout (default 150 seconds), which aborts a migration if zero bytes are transferred for that many consecutive seconds, regardless of VM size.

If that calculated timeout expires
- If `allowPostCopy`: false (default): KubeVirt aborts the migration (Live migration is not completed after X seconds and has been aborted), marks the vmim as Failed, and leaves the VM running on the source node.
- If `allowPostCopy`: true: Instead of aborting when the calculated timeout expires, KubeVirt switches QEMU from PreCopy to PostCopy mode—immediately resuming the VM on the destination node and fetching remaining memory pages on demand until completion.

## How to check active timers during migration

Why not vmim? That is normal while the migration is actively running. KubeVirt only populates status.migrationState.migrationConfiguration (which displays the active timers and settings) after the migration finishes (Succeeded or Failed), or when it updates the VMI's status.migrationState mid-flight. While a vmim is in the Running phase, status.migrationState on the vmim object only shows sourcePod.

During an active migration, virt-handler writes the full migrationState (including migrationConfiguration, startTimestamp, sourceNode, and targetNode) onto the VirtualMachineInstance object first:

```
oc get vmi alpine-b -n tenant-b -o jsonpath='{.status.migrationState}' | jq .
```

## Estimate

Total migration time = Time-to-create-launcher-pod + Time-to-transfer-data

Time-to-create-launcher-pod will take 3-10 seconds approximately assuming that virt-launcher images are already cached on the target node

Time-to-transfer-data will depend on total data size, effective network bandwidth and guest memory dirty rate.

Total data size: Guest RAM + non-shared disks (containerDisk, emptyDisk, cloudInit)

```
oc get vmi <vmi-name> -n <namespace> -o json | jq '{
  memory: .spec.domain.memory.guest,
  volumes: [.spec.volumes[] | keys]
}'
```

Effective network bandwidth: depends on `bandwidthPerMigration` in-play for the specific virtual machine based on hyperconverged or migrationpolicy
- if non-zero then effective bandwidth is min(migration-nic-speed, bandwidthPerMigration)
- if zero then effective bandwidth is migration-nic-speed / parallelOutboundMigrationsPerNode
- account for 5-10% overhead if TLS is enabled (which is the default)

Guest memory dirty rate is important to assess how long it will take once the memory state is transfered in the first iteration. During that time, the virtual machine is not stopped so dirty rate quantifies how much memory has to be synchronized again to transfer the changes, and then again and possibly again. It repeats until the remaining dirty pages are small enough to freeze the VM for a sub-second final switchover (ExpectedDowntime).

That's why the two important parameters also come to a play
- If allowAutoConverge: true, QEMU throttles guest vCPUs by up to 80–90% until amount of dirty data can be sent in 1.5× to 3× the baseline transfer time.
- If allowPostCopy: true, KubeVirt switches to post-copy once pre-copy stalls or hits timeout, bounding total time to roughly 1–2 passes.
- If both are false, the migration will run until KubeVirt's hard abort ceiling which is completionTimeoutPerGiB * Total-data-size

[[Back]](./README.md)