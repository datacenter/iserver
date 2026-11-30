# Virtual Machine Migration with LB NAD change

[[Back]](./README.md)

Scenario
- Virtual Machine runs on node-A nad is updated with multus/nad that connects it to Linux Bridge
- Linux Bridge is defined via `NodeNetworkConfigurationPolicy` to run on node-B and node-C only
- the cluster has other nodes without LB instantiated on them

## Problem statement

If you do not do anything "special", Kubevirt migration can select any node or node selected by [placement](../placement/README.md) rules, and there is no guarantee that these nodes will have LB configured. In such case, migration would time out and fail, leaving the virtual machine on the original node.

## Node Affinity

To control the virtual machine migration target, use [node affinity](../placement/affinity.md) and more specifically `requiredDuringSchedulingIgnoredDuringExecution` rule. Patch the virtual machine definition with affinity rules making sure they select on of the nodes with LB. Then trigger live migration.

The required node affinity rule can have `nodeSelectorTerms` that can select the nodes by label (matchExpressions) and/or metadata/spec (matchFields).

The workflow would be like this
1. label the nodes
2. create linux bridge on the nodes with label
3. define nodeSelector

Ad.1

```
$ oc label node bm4-1 bm4-3 network.kubevirt.io/br-bond0-1666=true
```

Ad.2

```yaml
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: br-bond0-1666-policy
spec:
  nodeSelector:
    network.kubevirt.io/br-bond0-1666: "true"
  desiredState:
    interfaces:
    - name: bond0.1666
      type: vlan
      state: up
      vlan:
        base-iface: bond0
        id: 1666
    - name: br-bond0-1666
      type: linux-bridge
      state: up
      bridge:
        options:
          stp:
            enabled: false
        port:
        - name: bond0.1666
```

Ad.3

```yaml
spec:
  template:
    spec:
      nodeSelector:
        network.kubevirt.io/br-bond0-1666: "true"
```

## Node Affinity with MachineConfigPool

This approach is quite similar in its essence to previous one, with the main difference that the node label is also used in `MachineConfigPool` and can be not only used for controlling virtual machine placement and live migrations.

Step 1: Create MachineConfigPool

```yaml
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
```

How it works
- `nodeSelector` selects which nodes belong to the pool using labels
- `machineConfigSelector` selects which `MachineConfig` objects (OS settings, kernel arguments, files, systemd units) get merged and applied to those nodes.

The same node label can be then used to
- control where Linux Bridge is created via `NodeNetworkConfigurationPolicy`
- keep non-VM containers away using taints and tolerations
- control virtual machine placement and live migration targets using affinity 

Step 2: Assign node to pool

```
$ oc label node bm4-1 bm4-3 node-role.kubernetes.io/worker-virt=""
```

Step 3: Create Linux Bridge on labeled nodes

```yaml
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: br-bond0-1666-policy
spec:
  nodeSelector:
    node-role.kubernetes.io/worker-virt: ""
  desiredState:
    interfaces:
    - name: bond0.1666
      type: vlan
      state: up
      vlan:
        base-iface: bond0
        id: 1666
    - name: br-bond0-1666
      type: linux-bridge
      state: up
      bridge:
        options:
          stp:
            enabled: false
        port:
        - name: bond0.1666
```

Step 4: VirtualMachine nodeSelector or nodeAffinity

```yaml
apiVersion: kubevirt.io/v1
kind: VirtualMachine
metadata:
  name: fedora-a
  namespace: tenant-a
spec:
  template:
    spec:
      affinity:
        nodeAffinity:
          requiredDuringSchedulingIgnoredDuringExecution:
            nodeSelectorTerms:
            - matchExpressions:
              - key: node-role.kubernetes.io/worker-virt
                operator: Exists
```

```yaml
spec:
  template:
    spec:
      nodeSelector:
        node-role.kubernetes.io/worker-virt: ""
```

## Node Selector

Another approach would be using node label and node selector. if you have specific single node as a target, `nodeSelector` could point to single node by name

```yaml
kind: VirtualMachine
metadata:
  name: fedora-a
  namespace: tenant-a
spec:
  template:
    spec:
      nodeSelector:
        network.kubevirt.io/br-special: "true"
```

```yaml
kind: VirtualMachine
metadata:
  name: fedora-a
  namespace: tenant-a
spec:
  template:
    spec:
      nodeSelector:
        kubernetes.io/hostname: bm4-3
```

The workflow would be like this
1. label the nodes
2. create linux bridge on the nodes with label
3. define nodeSelector

Ad.1

```
$ oc label node bm4-1 bm4-3 network.kubevirt.io/br-bond0-1666=true
```

Ad.2

```yaml
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: br-bond0-1666-policy
spec:
  nodeSelector:
    network.kubevirt.io/br-bond0-1666: "true"
  desiredState:
    interfaces:
    - name: bond0.1666
      type: vlan
      state: up
      vlan:
        base-iface: bond0
        id: 1666
    - name: br-bond0-1666
      type: linux-bridge
      state: up
      bridge:
        options:
          stp:
            enabled: false
        port:
        - name: bond0.1666
```

Ad.3

```yaml
spec:
  template:
    spec:
      nodeSelector:
        network.kubevirt.io/br-bond0-1666: "true"
```

[[Back]](./README.md)