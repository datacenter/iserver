# Migration vs. Eviction

[[Back]](./README.md)

VM migration is the technical mechanism that moves a running VM from one node to another, whereas eviction is a cluster-level lifecycle event (like a node drain or descheduler action) that forces workloads off a node—and uses migration as its response when configured to do so.

## Migration

What: the transport process of copying a running VM's memory and state from a source virt-launcher pod to a target virt-launcher pod on another node.

Who initiates: Manually triggered by an administrator (oc virt migrate or creating a vmim object), or automatically triggered by KubeVirt in response to an eviction.

VM impact: Designed for zero downtime; the guest OS keeps running continuously across the move

Kube resource: Creates a VirtualMachineInstanceMigration (vmim) object

## Eviction

What: A node-level trigger (initiated by oc adm drain, MachineConfig updates, node pressure, or the Descheduler) telling Kubernetes to remove pods from a node

Who initiates: Initiated by Kubernetes node maintenance (oc adm drain), cluster upgrades, or automated rebalancing (Descheduler).

VM impact: Depends on the VM's evictionStrategy: can result in a live migration (zero downtime) or pod termination (VM reboot).

Kube resource: Uses the Kubernetes Eviction API (pods/eviction) and PodDisruptionBudgets (PDB).

## Eviction triggering migration

When a node is drained (oc adm drain), Kubernetes tries to evict the virt-launcher pod. KubeVirt intercepts that eviction using a PodDisruptionBudget and checks the VM's spec.template.spec.evictionStrategy:
• LiveMigrate (Default in OpenShift Virtualization): KubeVirt blocks the immediate deletion of the pod, automatically creates an evacuation vmim (named kubevirt-evacuation-*, like the ones you were troubleshooting), live-migrates the VM to a healthy node, and only lets the old pod terminate once the migration succeeds.
• None: KubeVirt allows Kubernetes to terminate the virt-launcher pod immediately without migrating. If the VM's runStrategy is Always (or RerunOnFailure), a new pod starts cold on another node (causing a guest OS reboot).
• LiveMigrateIfPossible: KubeVirt attempts a live migration if the VM supports it, and falls back to terminating and restarting the VM if live migration is blocked (for example, if the VM uses a non-shared ReadWriteOnce disk).
• External: KubeVirt pauses deletion and waits for an external controller (such as a custom cluster autoscaler or third-party orchestrator) to handle moving the workload.

## Summary

• Migration = How a VM moves without rebooting.
• Eviction = Why Kubernetes asks the VM to leave a node.

[[Back]](./README.md)