# ovn - localnet

[[Back]](./README.md) [[Next]](./ovn-namespace.md)

via dedicated vlan interface

```yaml
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: localnet-vlan1664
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
        - name: bond0.1664
    ovn:
      bridge-mappings:
      - localnet: localnet-y
        bridge: ovs-localnet-y
        state: present
```

```
$ sudo ovs-vsctl list-br
br-ex
br-int
ovs-localnet-y
```

[[Back]](./README.md) [[Next]](./ovn-namespace.md)