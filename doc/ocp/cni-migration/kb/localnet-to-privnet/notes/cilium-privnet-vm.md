# cilium - connect vm to privnet

[[Back]](./README.md) [[Next]](./cilium-upstream-sharing.md)

KubeMacPool feature is OpenShift container virtualization specifics, as such the way it works and the impact of disabling this feature is the same regardless of CNI choice. Showing here below the scenario with kubemacpool enabled which is the default and recommended option. Refer to [ovn](./ovn-locanet-vm.md) for generic kubemacpool findings.

## Namespace with kubemacpool enabled (default)

Cat8000v virtual machine [created](./files/vm-privnet-a.yaml) in namespace `tenant-a`

- annotation required

```yaml
spec:
  template:
    metadata:
      annotations:
        privnet.isovalent.com/secondary-network-attachments: '[{"network": "blue", "ipv4": "64.64.64.250"}]'
```

- second interface `net1` selected cudn using multus nad created by [privnet](./cilium-privnet-pnna.md)

`VirtualMachine` object gets mac addresses assigned on-the-fly

```yaml
spec:
  template:
    spec:
      domain:
        devices:
          interfaces:
          - macAddress: 02:47:fe:79:d7:7d
            masquerade: {}
            name: default
          - bridge: {}
            macAddress: 02:47:fe:79:d7:7e
            name: net1        
```

View inside virtual machine

```
c8kv-a#show run int gi2
interface GigabitEthernet2
 ip address 64.64.64.250 255.255.255.0
 negotiation auto
end
```

```
c8kv-a#show int gi2
GigabitEthernet2 is up, line protocol is up 
  Hardware is vNIC, address is 0247.fe79.d77e (bia 0247.fe79.d77e)
  Internet address is 64.64.64.250/24
```

```
8kv-a#ping 64.64.64.254
Type escape sequence to abort.
Sending 5, 100-byte ICMP Echos to 64.64.64.254, timeout is 2 seconds:
.!!!!
Success rate is 80 percent (4/5), round-trip min/avg/max = 1/1/2 ms
```

```
c8kv-a#show arp
Protocol  Address          Age (min)  Hardware Addr   Type   Interface
Internet  10.0.2.1                2   0200.0000.0000  ARPA   GigabitEthernet1
Internet  10.0.2.2                -   0247.fe79.d77d  ARPA   GigabitEthernet1
Internet  64.64.64.250            -   0247.fe79.d77e  ARPA   GigabitEthernet2
Internet  64.64.64.254            1   aebc.def8.e6ed  ARPA   GigabitEthernet2
```

Summary: functionally working fine

[[Back]](./README.md) [[Next]](./cilium-upstream-sharing.md)