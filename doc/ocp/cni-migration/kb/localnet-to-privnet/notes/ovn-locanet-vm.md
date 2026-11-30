# ovn - connect vm to localnet

[[Back]](./README.md) [[Next]](./ovn-upstream-sharing.md)

KubeMacPool assigns a permanent, static MAC address to VM's interfaces. It can be disabled/ignored per-namespace using annotation as per [example](./ovn-namespace.md). 

If you stick to default behavior, follow the first example with kubemacpool enabled default behavior. In case for any reason you have kubemacpool disabled, check the rest of the documentation as there are important consequences and caveats when doing so.

## Namespace with kubemacpool enabled (default)

Cat8000v virtual machine [created](./files/vm-localnet-a.yaml) in namespace `tenant-a`
- no annotation required
- second interface `net1` selected cudn using multus nad

```
$ oc get vm -n tenant-a
NAME     AGE   STATUS    READY
c8kv-a   13m   Running   True
```

interface macs on vm crd level due to kubemacpool enabled

```yaml
spec:
  template:
    spec:
      domain:
        devices:
          interfaces:
          - macAddress: 02:2f:6c:e2:98:6b
            masquerade: {}
            name: default
          - bridge: {}
            macAddress: 02:2f:6c:e2:98:6c
            name: net1
```

inside vm

```
GigabitEthernet2 is up, line protocol is up 
  Hardware is vNIC, address is 022f.6ce2.986c (bia 022f.6ce2.986c)
  Internet address is 64.64.64.150/24
```

fabric ping

```
c8kv-a#ping 64.64.64.254
Type escape sequence to abort.
Sending 5, 100-byte ICMP Echos to 64.64.64.254, timeout is 2 seconds:
!!!!!
Success rate is 100 percent (5/5), round-trip min/avg/max = 1/1/2 ms
```

arps

```
c8kv-a#show arp
Protocol  Address          Age (min)  Hardware Addr   Type   Interface
Internet  10.0.2.1               10   0200.0000.0000  ARPA   GigabitEthernet1
Internet  10.0.2.2                -   022f.6ce2.986b  ARPA   GigabitEthernet1
Internet  64.64.64.150            -   022f.6ce2.986c  ARPA   GigabitEthernet2
Internet  64.64.64.254            1   2020.0000.00aa  ARPA   GigabitEthernet2
```

## Namespace with kubemacpool disabled/ignored

Cat8000v virtual machine [created](./files/vm-localnet-b.yaml) in namespace `tenant-b` that is annotated to disable/ignore kubemacpool
- no annotation required
- second interface `net1` selected cudn using multus nad

```
$ oc get vm -n tenant-b
NAME     AGE     STATUS    READY
c8kv-b   2m55s   Running   True
```

no interface macs on vm crd level since kubemacpool disabled/ignored

```yaml
spec:
  template:
    spec:
      domain:
        devices:
          interfaces:
          - masquerade: {}
            name: default
          - bridge: {}
            name: net1
```

only in `VirtualMachineInstance` status

```yaml
status:
  interfaces:
  - infoSource: domain
    ipAddress: 10.130.0.84
    ipAddresses:
    - 10.130.0.84
    linkState: up
    mac: 0a:58:0a:82:00:54
    name: default
    podInterfaceName: eth0
    queueCount: 1
  - infoSource: domain, multus-status
    linkState: up
    mac: ea:68:3d:18:50:df
    name: net1
    podInterfaceName: pod6c270ef2f25
    queueCount: 1
```

inside vm

```
GigabitEthernet2 is up, line protocol is up 
  Hardware is vNIC, address is ea68.3d18.50df (bia ea68.3d18.50df)
  Internet address is 64.64.64.151/24
```

fabric ping

```
c8kv-b#ping 64.64.64.254
Type escape sequence to abort.
Sending 5, 100-byte ICMP Echos to 64.64.64.254, timeout is 2 seconds:
!!!!!
Success rate is 80 percent (4/5), round-trip min/avg/max = 1/1/3 ms
```

c8kv-a ping

```
c8kv-b#ping 64.64.64.150
Type escape sequence to abort.
Sending 5, 100-byte ICMP Echos to 64.64.64.150, timeout is 2 seconds:
.!!!!
Success rate is 80 percent (4/5), round-trip min/avg/max = 1/2/8 ms
```

arps

```
c8kv-b#show arp
Protocol  Address          Age (min)  Hardware Addr   Type   Interface
Internet  10.0.2.1                4   0200.0000.0000  ARPA   GigabitEthernet1
Internet  10.0.2.2                -   0a58.0a82.0054  ARPA   GigabitEthernet1
Internet  64.64.64.150            0   022f.6ce2.986c  ARPA   GigabitEthernet2
Internet  64.64.64.151            -   ea68.3d18.50df  ARPA   GigabitEthernet2
Internet  64.64.64.254            0   2020.0000.00aa  ARPA   GigabitEthernet2
```

So far so good...

## virtual machine lifecycle

kubemacpool | tenant | vm | mac allocation
--- | --- | --- | ---
enabled | tenant-a | c8kv-a | when vm created (persistent)
ignored/disabled | tenant-b | c8kv-b | when vm starts (non-persistent)

```
c8kv-a#show int gigabitEthernet 2
GigabitEthernet2 is up, line protocol is up 
  Hardware is vNIC, address is 022f.6ce2.9870 (bia 022f.6ce2.9870)
  Internet address is 64.64.64.150/24
```

```
c8kv-b#show int gigabitEthernet 2
GigabitEthernet2 is up, line protocol is up 
  Hardware is vNIC, address is 2e6b.1c1b.b8db (bia 2e6b.1c1b.b8db)
  Internet address is 64.64.64.151/24
```

After virtcl restart

```
$ virtctl restart -n tenant-a c8kv-a
VM c8kv-a was scheduled to restart
$ virtctl restart -n tenant-b c8kv-b
VM c8kv-b was scheduled to restart
```

mac address is the same

```
c8kv-a#show int gi2
GigabitEthernet2 is up, line protocol is up 
  Hardware is vNIC, address is 022f.6ce2.9870 (bia 022f.6ce2.9870)
  Internet address is 64.64.64.150/24
```

things get completely screwed up

```
c8kv-b#show ip int br
Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet3       unassigned      YES unset  administratively down down    
GigabitEthernet4       unassigned      YES unset  administratively down down 
```

Why?

When you set `mutatevirtualmachines.kubemacpool.io=ignore`, KubeMacPool stops assigning a permanent, static MAC address to your VM's NICs. Instead, every time the VM restarts (which recreates the underlying KubeVirt pod), QEMU/KubeVirt generates brand-new, random MAC addresses for the virtual interfaces.

The guest OS sees the new MAC addresses and thinks two brand new physical network cards have been plugged into the machine. Because it remembers geth1 and geth2 as belonging to the old MAC addresses, it increments the names to geth3 and geth4.

recreating c8kv-b to continue the tests

```
GigabitEthernet2 is up, line protocol is up 
  Hardware is vNIC, address is 4617.095e.af04 (bia 4617.095e.af04)
  Internet address is 64.64.64.151/24
```

After virttl stop/start

```
c8kv-a#show int gi2
GigabitEthernet2 is up, line protocol is up 
  Hardware is vNIC, address is 022f.6ce2.9870 (bia 022f.6ce2.9870)
  Internet address is 64.64.64.150/24
```

in case of c8kv-b, the situation is the same i.e.

```
c8kv-b#show ip int br
Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet3       unassigned      YES unset  administratively down down    
GigabitEthernet4       unassigned      YES unset  administratively down down
```

Ways to fix the problem in case of kubemacpool disabled
- static mac address in vm definition
- Linux changes to force persistent naming without MAC dependencies

## changing namespace kubemacpool settings

Goal: what happens when namespace kubemacpool settings is changed?

Initial state

```
c8kv-a#show int gi2
GigabitEthernet2 is up, line protocol is up 
  Hardware is vNIC, address is 022f.6ce2.9870 (bia 022f.6ce2.9870)
  Internet address is 64.64.64.150/24
```

```
c8kv-b#show int gi2
GigabitEthernet2 is up, line protocol is up 
  Hardware is vNIC, address is 76a3.b866.aa38 (bia 76a3.b866.aa38)
  Internet address is 64.64.64.151/24
```

Let's first change namespace tenant-a

```
$ oc label namespaces tenant-a mutatevirtualmachines.kubemacpool.io=ignore
namespace/tenant-a labeled
```

Then restart virtual machine

```
$ virtctl restart -n tenant-a c8kv-a
VM c8kv-a was scheduled to restart
```

Finally, check localnet interface once vm is back up

```
c8kv-a#show int gi2
GigabitEthernet2 is up, line protocol is up 
  Hardware is vNIC, address is 022f.6ce2.9870 (bia 022f.6ce2.9870)
  Internet address is 64.64.64.150/24
```

The reason is that `VirtualMachine` object was created with kubemacpool enabled and its specification has mac addresses defined e.g.

```yaml
spec:
  template:
    spec:
      domain:
        devices:
          interfaces:
          - macAddress: 02:2f:6c:e2:98:6f
            masquerade: {}
            name: default
          - bridge: {}
            macAddress: 02:2f:6c:e2:98:70
            name: net1
```

Only complete redeployment of virtual machine would change the kubemacpool defined behavior at namespace level.

[[Back]](./README.md) [[Next]](./ovn-upstream-sharing.md)