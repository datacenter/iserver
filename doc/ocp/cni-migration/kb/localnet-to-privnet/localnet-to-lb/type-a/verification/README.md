# Migrate from OVN Localnet to Linux bridge - Type A - Verification

[[Back]](../README.md)

## Setup

Initial state as [here](../../common/README.md):
- vlan upstream
- ovs localnet
- cudn
- alpine linux secondary interface to localnet

## Migration

### stop virtual machine

```
$ virtctl stop -n tenant-a alpine-a
VM alpine-a was scheduled to stop
```

### decomission localnet

- delete [cudn](../../common/cudn.yaml)
- delete [localnet](../../common/localnet.yaml)
- apply [no-localnet](../../common/no-localnet.yaml)
- delete [no-localnet](../../common/no-localnet.yaml)

as the result, upstream interface should no longer be associated with ovs-system

```
$ ip a l ens9f0.1664
102: ens9f0.1664@ens9f0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    link/ether b4:96:91:f9:3a:00 brd ff:ff:ff:ff:ff:ff
```

### create linux bridge

- apply [bridge](./bridge.yaml) that will use the same upstream as previously ovs localnet

as the result, Linux Bridge is expected on every cluster node with upstream

```
$ ip a l ens9f0.1664
102: ens9f0.1664@ens9f0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue master br1664 state UP group default qlen 1000
    link/ether b4:96:91:f9:3a:00 brd ff:ff:ff:ff:ff:ff
```

```
$ sudo bridge link
102: ens9f0.1664@ens9f0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 master br1664 state forwarding priority 32 cost 100
```

### connect virtual machine to linux bridge

- prepare [network attachment definition](./nad.yaml)
- patch virtual machine network definition with new nad

```
$ oc get net-attach-def -n tenant-a 
NAME     AGE
br1664   18s
```

```yaml
spec:
  template:
    spec:
      networks:
      - multus:
          networkName: br1664
        name: net1
```

### verify virtual machine connectivity

Start virtual machine

```
$ virtctl start -n tenant-a alpine-a
VM alpine-a was scheduled to start
```

```
alpine-a:~$ ip a
1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 qdisc noqueue state UNKNOWN group default qlen 1000
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
    inet 127.0.0.1/8 scope host lo
       valid_lft forever preferred_lft forever
    inet6 ::1/128 scope host proto kernel_lo 
       valid_lft forever preferred_lft forever
2: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1400 qdisc pfifo_fast state UP group default qlen 1000
    link/ether 02:82:bc:ad:98:7c brd ff:ff:ff:ff:ff:ff
    inet 10.0.2.2/24 scope global eth0
       valid_lft forever preferred_lft forever
    inet6 fe80::82:bcff:fead:987c/64 scope link proto kernel_ll 
       valid_lft forever preferred_lft forever
3: eth1: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc pfifo_fast state UP group default qlen 1000
    link/ether 02:82:bc:ad:98:7d brd ff:ff:ff:ff:ff:ff
    inet 64.64.64.152/24 scope global eth1
       valid_lft forever preferred_lft forever
    inet6 fe80::82:bcff:fead:987d/64 scope link proto kernel_ll 
       valid_lft forever preferred_lft forever
alpine-a:~$ ping 64.64.65.254 -c 5
ping: -c: Name does not resolve
alpine-a:~$ ping 64.64.64.254
PING 64.64.64.254 (64.64.64.254) 56(84) bytes of data.
64 bytes from 64.64.64.254: icmp_seq=1 ttl=255 time=1.01 ms
64 bytes from 64.64.64.254: icmp_seq=2 ttl=255 time=0.710 ms
64 bytes from 64.64.64.254: icmp_seq=3 ttl=255 time=0.633 ms
```

![KPI](./restored.png)

## Going back

- delete virtual machine
- delete [nad](./nad.yaml)
- delete [bridge](./bridge.yaml)
- apply [no-bridge](./no-bridge.yaml)
- delete [no-bridge](./no-bridge.yaml)
- follow [setup](../../common/README.md) instructions

[[Back]](../README.md)