# CUDN w/Localnet Topology - Step 1: OVS

[[Back]](./README.md) [[Prev](./vm.md)] [[Next]](./namespace.md)

The switched localnet topology interconnects the workloads created as Network Attachment Definitions (NADs) through a cluster-wide logical switch to a physical network.
- existing `br-ex` (BridgeExternal) that acts as the main gateway between the virtualized domain and external physical network
- dedicated ovs bridge created with `NodeNetworkConfigurationPolicy` object with configurable upstream connection
    - physical interface
    - vlan subinterface
    - bond interface

> [!NOTE]
> The localnet value defined in `onv.bridge-mappings.localnet` must match the `physicalNetworkName` of CUDN

## Existing `br-ex`

```yaml
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: localnet-brex
spec:
  desiredState:
    ovn:
      bridge-mappings:
      - localnet: localnet-x
        bridge: br-ex
        state: present
```

## Dedicated bridge

```yaml
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: ovs-localnet-y
spec:
  desiredState:
    interfaces:
    - name: ovs-localnet-y
      type: ovs-bridge
      state: up
      bridge:
        allow-extra-patch-ports: true
        options:
          stp: false
          mcast-snooping-enable: true
        port:
        - name: ens11f0
    ovn:
      bridge-mappings:
      - localnet: localnet-y
        bridge: ovs-localnet-y
        state: present
```

As the result, you can expect the OVS instance to be created on all cluster nodes e.g.,

```
$ sudo ovs-vsctl list-br
br-ex
br-int
ovs-localnet-y
```

```
$ sudo ovs-vsctl list-ifaces ovs-localnet-y
ens11f0
```

## Check

When you access OCP cluster and want to figure out if Localnet is provisioned, searching for `NodeNetworkConfigurationPolicy` that configures localnet can be an option, however, it is possible that the object is deleted once the configuration change has been made. It is always safer to check `NodeNetworkState` instead.

You can either inspect the yaml output or using `iserver`

```
# iserver get k8s nns --cluster bm1 -v ovs 
Cluster: bm1 (type: ocp)
|
+----+-------+----------------+-------+--------------------------------------------+------------+------+-------------------------------+
| ID | Node  | OVS            | State | Interface                                  | Localnet   | LLDP | Bridge Options                |
+----+-------+----------------+-------+--------------------------------------------+------------+------+-------------------------------+
| 1  | bm1-1 | br-ex          | V     | bond0.800                                  | localnet-x | X    | datapath =                    | 
|    |       |                |       | br-ex                                      | physnet    |      | fail-mode =                   | 
|    |       |                |       | patch-br-ex_bm1-1-to-br-int                |            |      | mcast-snooping-enable = False | 
|    |       |                |       | patch-br-ex_cluster_udn_a1_bm1-1-to-br-int |            |      | rstp = False                  | 
|    |       |                |       |                                            |            |      | stp:enabled = False           | 
+----+-------+----------------+-------+--------------------------------------------+------------+------+-------------------------------+
| 2  | bm1-1 | ovs-localnet-y | V     | ens11f0                                    | localnet-y | X    | datapath =                    | 
|    |       |                |       |                                            |            |      | fail-mode =                   | 
|    |       |                |       |                                            |            |      | mcast-snooping-enable = True  | 
|    |       |                |       |                                            |            |      | rstp = False                  | 
|    |       |                |       |                                            |            |      | stp:enabled = False           | 
+----+-------+----------------+-------+--------------------------------------------+------------+------+-------------------------------+
| 3  | bm1-2 | br-ex          | V     | bond0.800                                  | localnet-x | X    | datapath =                    | 
|    |       |                |       | br-ex                                      | physnet    |      | fail-mode =                   | 
|    |       |                |       | patch-br-ex_bm1-2-to-br-int                |            |      | mcast-snooping-enable = False | 
|    |       |                |       | patch-br-ex_cluster_udn_a1_bm1-2-to-br-int |            |      | rstp = False                  | 
|    |       |                |       |                                            |            |      | stp:enabled = False           | 
+----+-------+----------------+-------+--------------------------------------------+------------+------+-------------------------------+
| 4  | bm1-2 | ovs-localnet-y | V     | ens11f0                                    | localnet-y | X    | datapath =                    | 
|    |       |                |       |                                            |            |      | fail-mode =                   | 
|    |       |                |       |                                            |            |      | mcast-snooping-enable = True  | 
|    |       |                |       |                                            |            |      | rstp = False                  | 
|    |       |                |       |                                            |            |      | stp:enabled = False           | 
+----+-------+----------------+-------+--------------------------------------------+------------+------+-------------------------------+
| 5  | bm1-3 | br-ex          | V     | bond0.800                                  | localnet-x | X    | datapath =                    | 
|    |       |                |       | br-ex                                      | physnet    |      | fail-mode =                   | 
|    |       |                |       | patch-br-ex_bm1-3-to-br-int                |            |      | mcast-snooping-enable = False | 
|    |       |                |       | patch-br-ex_cluster_udn_a1_bm1-3-to-br-int |            |      | rstp = False                  | 
|    |       |                |       |                                            |            |      | stp:enabled = False           | 
+----+-------+----------------+-------+--------------------------------------------+------------+------+-------------------------------+
| 6  | bm1-3 | ovs-localnet-y | V     | ens11f0                                    | localnet-y | X    | datapath =                    | 
|    |       |                |       |                                            |            |      | fail-mode =                   | 
|    |       |                |       |                                            |            |      | mcast-snooping-enable = True  | 
|    |       |                |       |                                            |            |      | rstp = False                  | 
|    |       |                |       |                                            |            |      | stp:enabled = False           | 
+----+-------+----------------+-------+--------------------------------------------+------------+------+-------------------------------+
```

## Unprovision

It is not enough to delete `NodeNetworkConfigurationPolicy` object created during provisioning step. Once the object is deleted, create another one that defines `state: absent`

```yaml
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: no-ovs-localnet-y
spec:
  desiredState:
    interfaces:
    - name: ovs-localnet-y
      type: ovs-bridge
      state: absent
    ovn:
      bridge-mappings:
      - localnet: localnet-y
        bridge: ovs-localnet-y
        state: absent
```

```yaml
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: no-localnet-brex
spec:
  desiredState:
    ovn:
      bridge-mappings:
      - localnet: localnet-x
        bridge: br-ex
        state: absent
```

[[Back]](./README.md) [[Prev](./vm.md)] [[Next]](./cudn.md)