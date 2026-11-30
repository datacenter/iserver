# cilium - upstream interface sharing

[[Back]](./README.md) [[Next]](./cilium-multus-to-privnet.md)

The migration scenario evaluated here
- ovn localnet [migrated](./ovn-localnet-to-multus.md) to linux bridge
- ovn to cilium migration
- virtual machines connected to linux bridge should still work in cilium
- migrate virtual machines from linux bridge (ships-in-the-night multus) to private network local access for network policy and observability

The question is if the same upstream interface can be used by multiple configuration options. 

Short answer is: upstream interface **cannot** be shared for different multus options

## proof

>[!NOTE]
>The tests below are kind of the other way round i.e. where Linux bridge is added on top of privnet, however, it confirms that both cannot coexist anyway

Let's add bridge over eno5 vlan subinterface used for pnna

```yaml
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: bridge-over-vlan1664
spec:
  desiredState:
    interfaces:
    - name: br1664
      type: linux-bridge
      state: up
      bridge:
        options:
          stp:
            enabled: false
        port:
          - name: eno5.1664
```

once activated, connectivity over pnna fails

```
c8kv-a#ping 64.64.64.254
Type escape sequence to abort.
Sending 5, 100-byte ICMP Echos to 64.64.64.254, timeout is 2 seconds:
.....
Success rate is 0 percent (0/5)
```

Once bridge is deleted, the way to recover connectivity
- vm interface shut/no-shut: no connectivity
- vm restart: no connectivity
- vm redeployed: no connectivity
- things work only after complete recreate i.e., pnet, pnna, vm

[[Back]](./README.md) [[Next]](./cilium-multus-to-privnet.md)