## Affinity

## Machine pools approach

Yes, you can achieve the exact same scheduling and migration control using OpenShift MachineConfigPool (MCP) roles—and in fact, grouping nodes by pool role is the cleanest production pattern on OpenShift.
Because OpenShift assigns every node in a MachineConfigPool a matching node-role.kubernetes.io/<pool-name> label automatically, you can target an entire pool of nodes (for example, a dedicated virtualization or bridge-enabled worker pool) instead of maintaining individual node labels or hostnames.

How MachineConfigPool Works with KubeVirt Migrations & Bridges


1. Nodes in a Pool Share a Role Label Automatically

Suppose you create a custom MachineConfigPool (for example, worker-virt or worker-br1664) that selects a subset of your bare-metal worker nodes via nodeSelector

apiVersion: machineconfiguration.openshift.io/v1
kind: MachineConfigPool
metadata:
  name: worker-virt
spec:
  machineConfigSelector:
    matchExpressions:
      - key: machineconfiguration.openshift.io/role
        operator: In
        values: [worker, worker-virt]
  nodeSelector:
    matchLabels:
      node-role.kubernetes.io/worker-virt: ""

Every node in that pool automatically carries node-role.kubernetes.io/worker-virt: "".


2. Pair the Pool with NodeNetworkConfigurationPolicy (NMState)

Instead of manually creating a Linux bridge on a single node, attach your NodeNetworkConfigurationPolicy (nncp) to that same MachineConfigPool label:

apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: br-special-policy
spec:
  nodeSelector:
    node-role.kubernetes.io/worker-virt: ""
  desiredState:
    interfaces:
    - name: br-special
      type: linux-bridge
      state: up
      bridge:
        options:
          stp:
            enabled: false
        port:
        - name: bond0.1666

Now every node in the worker-virt pool is guaranteed to have br-special configured identically—eliminating single-node bottlenecks so VMs can freely live-migrate between nodes in that pool during drains or maintenance.

3. Steer VMs to That Pool (Per-VM or Per-Namespace)

You can bind VMs to the worker-virt pool either individually or across an entire tenant namespace without touching each VM manifest:
• Option A: Namespace-wide default (Recommended for multi-tenant clusters)
Add the openshift.io/node-selector annotation to the namespace (tenant-a), and OpenShift's PodNodeSelector admission controller will automatically inject that nodeSelector into every virt-launcher pod created in that namespace:

oc annotate namespace tenant-a openshift.io/node-selector="node-role.kubernetes.io/worker-virt="

Option B: Per-VM nodeSelector or nodeAffinity
Set nodeSelector directly in the VM's pod template:

spec:
  template:
    spec:
      nodeSelector:
        node-role.kubernetes.io/worker-virt: ""



Summary of Benefits Over Single-Node Bridges

• Zero manual node labeling: The MachineConfigPool role label serves as the single source of truth for both NMState (NodeNetworkConfigurationPolicy) and VM scheduling.
• High availability during drains: Because all nodes in the pool receive the bridge via NMState, a VM can migrate to the pool and also evacuate between nodes inside the pool when a node is drained.
• Optional workload isolation: You can also add a taint to the MachineConfigPool (via MachineConfig or node taints) so non-VM pods stay off your bare-metal virtualization nodes while VMs tolerate the taint.

# ideas

if annotations then copy over first, then modify at will then bring back and reapply

detect if ovs localnet is on all nodes, then that's your blast radius for lb as well

play with ovs localnet per node or common one selecting all nodes (?)

then you can have 3 nodes
- 2 for vms, 1 not for vms
- then some vs will prefer node1, some node2
- remove annotations
- you can split 2 1+1 and do per node migration
- revert annotations and reshuffle to check
as an example that workflow is doing the trick