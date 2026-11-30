# user-managed vlan subinterface

[[Back]](./README.md) [[Next]](./ovn-localnet.md)

[localnet](./ovn-localnet.md) could use physical interface or bonded interface as upstream, however, in the context of segmentation and resource sharing, vlan is more practical

```yaml
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: vlan1664
spec:
  desiredState:
    interfaces:
    - name: bond0.1664
      state: up
      type: vlan
      vlan:
        base-iface: bond0
        id: 1664
```

```
$ ip a l bond0.1664
84: bond0.1664@bond0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    link/ether 3c:26:e4:1e:03:c4 brd ff:ff:ff:ff:ff:ff
```

[[Back]](./README.md) [[Next]](./ovn-localnet.md)