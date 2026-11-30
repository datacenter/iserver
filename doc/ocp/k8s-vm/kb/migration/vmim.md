# VirtualMachineInstanceMigration object

[[Back]](./README.md)

VMIM object requests **single** virtual machine migration. Can be defined directly (REST API) or it is created by `virctcl migrate` command or when node is evicted.

The spec is intentionally minimal because most migration behavior (timeouts, auto-converge, bandwidth limits, target network) is controlled by `MigrationPolicy` or `HyperConverged` e.g. liveMigrationConfig.

The status shows 
- lifecycle `phase` of migration and phase transition timestamps
- migration state incl. source/target nodes, source/target pods, what interface/port is used for data migration, migration configuration, failure/abort details

## REST API Endpoint

```
https://<API_SERVER>:6443/apis/kubevirt.io/v1/namespaces/<NAMESPACE>/virtualmachineinstancemigrations
```

## Body 

```json
{
  "apiVersion": "kubevirt.io/v1",
  "kind": "VirtualMachineInstanceMigration",
  "metadata": {
    "generateName": "manual-migration-",
    "namespace": "<NAMESPACE>"
  },
  "spec": {
    "vmiName": "<VMI_NAME>"
  }
}
```

Note: using generateName instead of a fixed name ensures every API call generates a unique vmim resource without 409 Conflict errors if you migrate the same VM multiple times.

`spec.vmiName` (Required): The exact name of the running `VirtualMachineInstance` to migrate. It must reside in the same namespace as the vmim object.

`spec.addedNodeSelector` (Optional, OpenShift 4.16+, KubeVirt 1.2_): A map of extra node labels (key: value) injected onto the target virt-launcher pod strictly for this single migration, without permanently modifying the `VirtualMachine` template.

`metadata.annotations / metadata.labels`: Operational metadata or cancellation/override controls (for example, deleting an active vmim cancels an in-flight migration).

### Example: Standard One-Off Live Migration (Using generateName)

```yaml
apiVersion: kubevirt.io/v1
kind: VirtualMachineInstanceMigration
metadata:
  generateName: manual-migrate-fedora-a-
  namespace: tenant-a
  labels:
    triggered-by: admin-maintenance
spec:
  vmiName: fedora-a
```
### Example: Targeted Live Migration to a Specific Destination Node (addedNodeSelector)

```yaml
apiVersion: kubevirt.io/v1
kind: VirtualMachineInstanceMigration
metadata:
  generateName: targeted-migrate-
  namespace: tenant-a
spec:
  vmiName: fedora-a
  addedNodeSelector:
    kubernetes.io/hostname: bm4-3
```

Note: Because addedNodeSelector only applies to that migration's target pod, it will not permanently pin the VM to bm4-3 during future node drains unless the VM itself has nodeSelector/nodeAffinity

## Status

Order | Phase | What-is-happening 
--- | --- | --- 
1 | Pending | The vmim object has been created, and virt-controller is checking preconditions (such as LiveMigratable, parallel migration limits, and exponential backoff timers) 
2 | Scheduling | virt-controller has created the empty target virt-launcher pod on the destination side, and the Kubernetes scheduler is evaluating nodes (nodeSelector, affinity, taints, resources).
3 | Scheduled | The Kubernetes scheduler has bound the target virt-launcher pod to a destination node, and the kubelet is starting its init containers and compute container.
4 | PreparingTarget | virt-handler on the destination node is preparing the local environment, mounts, and direct migration TCP/Unix proxy ports (49152–49153).
5 | TargetReady | The target virt-launcher pod and destination QEMU process are initialized and actively listening for the incoming migration stream.
6 | Running | virt-handler and libvirt/QEMU on the source node are actively transferring VM memory (and ephemeral disk data, if any) across the network to the target node.
7 | Succeeded | Memory sync finished, the guest paused briefly for final cut-over, the target VM is running on the destination node, and the source pod has been cleaned up.
8 | Failed | The migration timed out, encountered a libvirt/network error, or was aborted/deleted; the VM remains running on the original source node.

### Stuck in Pending

- Waiting out MigrationBackoff (up to 5m)
- Cluster/node parallel migration cap reached (parallelMigrationsPerCluster / parallelOutboundMigrationsPerNode)
- VM has LiveMigratable=False

### Stuck in Scheduling

- Target node lacks CPU/RAM/KVM devices
- No nodes match nodeSelector / nodeAffinity
- All other nodes are cordoned

### Stuck in Scheduled

- Slow container image pull on the target node
- Multus CNI error attaching a bridge/VLAN

### Stuck in PreparingTarget

- Storage attachment delay (CSI/PVC) on target node
- virt-handler unhealthy on target node

### Stuck in Running

- Network/MTU blackhole (DataProcessed: 0MiB, as you saw earlier)
- Guest memory dirty rate exceeds bandwidth (completionTimeoutPerGiB / progressTimeout)

### In short: why migration may fail?

- scheduling failure: target nodes do not have enough resources (cpu, memory, huge pages), node selector/affinity prevent scheduling
- storage restrictions: virtual machine uses ReadWriteOnce (RWO) PVC or local host-path disk instead of ReadWriteMany (RWX)
- migration timeouts: high memory churn inside the guest OS prevents the memory sync from converging before timeout expires

## Exponential backoff

KubeVirt starts at 10 seconds (or 30 seconds depending on OpenShift Virtualization version) and doubles after each consecutive failure up to a maximum cap of 300 seconds (5 minutes):
- 1st failure: ~10–30s wait
- 2nd failure: ~20–60s wait
- 3rd failure: ~40–120s wait
- 4th failure: ~80–240s wait
- 5th+ failure: 300s (5 minutes) max cap, measured from the last failed vmim's endTimestamp

Note: in certain coditions such as node drain, deleting of failed vmim will bring exponential backoff calculate to zero level.

You can check the current exponential backoff state for a VM in three ways—by inspecting the VirtualMachineInstance (vmi) conditions, checking the virt-controller logs, or calculating it from the existing Failed vmim objects

### Check the VirtualMachineInstance (vmi) Conditions (Fastest)

When KubeVirt delays a migration due to exponential backoff, virt-controller writes a MigrationBackoff condition (or message) directly onto the VMI object showing why it is waiting and when the backoff expires:

```
oc get vmi <vmi-name> -n <namespace> -o jsonpath='{.status.conditions}' | jq .
```

Look for an entry with "type": "MigrationBackoff" or "reason": "MigrationBackoff"—its message and lastTransitionTime will show the active backoff state.

### Check the virt-controller Logs for the Exact Backoff Timer

virt-controller logs the exact calculated backoff duration and the timestamp when the next migration attempt is scheduled to unblock

```
oc logs -n openshift-cnv -l kubevirt.io=virt-controller --tail=200 | grep -i -E "backoff|<vmi-name>"
```

### Inspect Existing Failed vmim Objects (How KubeVirt Calculates It)

Because KubeVirt derives the backoff delay from the number of consecutive Failed vmim objects and the endTimestamp of the most recent failure, you can list them in chronological order to see the exact delay window

```
oc get vmim -n <namespace> -l kubevirt.io/vmi-name=<vmi-name> \
  --sort-by=.metadata.creationTimestamp \
  -o custom-columns=NAME:.metadata.name,PHASE:.status.phase,CREATED:.metadata.creationTimestamp,ENDED:.status.migrationState.endTimestamp
```

## Delete

The VMIM delete depends on the object state and may depend on node drain. It may also influence exponential backoff calculation

Note that KubeVirt automatically garbage-collects old finished vmim objects once too many accumulate per VMI (keeping only the most recent handful by default), so manual deletion is purely optional for keeping oc get vmim -A tidy or resetting backoff during troubleshooting.

### Succeeded

No impact. The VM is already running on the new target node, and its status.migrationState is recorded on the VMI object itself.

### Failed (No drain active)

Only removes the historical failure record from etcd.

### Failed (Node drain active)

None to the running guest, but KubeVirt's evacuation controller immediately spawns a fresh kubevirt-evacuation-* vmim to retry evacuating the node. Resets the backoff timer because virt-controller calculates exponential backoff by counting existing Failed vmim objects for that VMI.

KubeVirt's virt-controller does not store a hidden backoff counter in memory—instead, it determines how many consecutive times an evacuation has failed by counting the historical Failed vmim objects still present in that namespace for that VMI.
• If 5 Failed vmim objects exist for alpine-b, virt-controller applies the maximum 5-minute backoff delay before starting the 6th attempt.
• If you delete those 5 Failed vmim objects while a node drain is still active, virt-controller sees zero prior failures and immediately starts a new evacuation attempt without waiting 5 minutes.

### Pending / Running

None to the guest OS, but cancels the active migration and cleans up the target virt-launcher pod. If a node drain is still active, the evacuation controller will immediately create a new vmim retry.

[[Back]](./README.md)