# Migrate from OVN Localnet to Linux bridge - Initial verification setup

[[Back]](../../README.md)

>[!CAUTION]
>Different clusters can be used for tests, steps below is just an example or reference

## Cluster Networking

- verify network connectivity for example by checking lldp neighbors
- identify interface that will be used for ovn localnet and multus, can be vlan subinterface over your main kube interface or over dedicated interface(s)
- make sure that fabric is correctly configured to attach the network with matching encap over these interfaces
- fabric configured with vlan1664 and vlan1665 over extra interfaces, with 64.64.64.254/24 and 65.65.65.254/24 gateways respectively

Example

```
# # iserver get k8s nns -v lldp --cluster bm6
+----+-------+----------+-------------------+-------+------+-------------+---------------+
| ID | Node  | Ethernet | MAC               | State | LLDP | Nei System  | Nei Interface |
+----+-------+----------+-------------------+-------+------+-------------+---------------+
| 1  | bm6-1 | eno5     | ..:..:..:..:..:.. | V     | V    | switch-A    | Ethernet1/4   | 
| 2  | bm6-1 | eno6     | ..:..:..:..:..:.. | V     | V    | switch-B    | Ethernet1/4   | 
| 9  | bm6-1 | ens9f0   | ..:..:..:..:..:.. | V     | V    | switch-A    | Ethernet1/29  | 
| 10 | bm6-1 | ens9f1   | ..:..:..:..:..:.. | V     | V    | switch-B    | Ethernet1/29  | 
| 11 | bm6-2 | eno5     | ..:..:..:..:..:.. | V     | V    | switch-A    | Ethernet1/5   | 
| 12 | bm6-2 | eno6     | ..:..:..:..:..:.. | V     | V    | switch-B    | Ethernet1/5   | 
| 19 | bm6-2 | ens9f0   | ..:..:..:..:..:.. | V     | V    | switch-A    | Ethernet1/31  | 
| 20 | bm6-2 | ens9f1   | ..:..:..:..:..:.. | V     | V    | switch-B    | Ethernet1/31  | 
| 21 | bm6-3 | eno5     | ..:..:..:..:..:.. | V     | V    | switch-A    | Ethernet1/6   | 
| 22 | bm6-3 | eno6     | ..:..:..:..:..:.. | V     | V    | switch-B    | Ethernet1/6   | 
| 29 | bm6-3 | ens9f0   | ..:..:..:..:..:.. | V     | V    | switch-A    | Ethernet1/30  | 
| 30 | bm6-3 | ens9f1   | ..:..:..:..:..:.. | V     | V    | switch-B    | Ethernet1/30  | 
+----+-------+----------+-------------------+-------+------+-------------+---------------+
```

- main kube interface is bond over eno5, eno6
- interfaces ens9f0 and ens9f1 can be used for extra multus or ovs-localnet 
- network fabric configured with matching setup

## OVN Localnet

Create [namespace](./ns.yaml)

```
$ oc get ns tenant-a
NAME       STATUS   AGE
tenant-a   Active   3s
```

Prepare [vlan upstream](./vlan.yaml)

```
$ ip a l ens9f0.1664
92: ens9f0.1664@ens9f0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    link/ether b4:96:91:f9:3a:00 brd ff:ff:ff:ff:ff:ff
```

Prepare [localnet](./localnet.yaml) that uses vlan upstream

```
$ sudo ovs-vsctl list-br
br-ex
br-int
ovs-localnet-1
```

Prepare [cudn](./cudn.yaml) associated with localnet

Expect nad to be automatically created

```
$ oc get net-attach-def -n tenant-a
NAME     AGE
cudn-1   52s
```

As the final step let's bring up basic alpine linux [virtual machine](./alpine-a.yaml) that connects secondary interface to locanet and uses nfs (live migration friendly) storage class

```
$ oc get vm -n tenant-a
NAME       AGE    STATUS    READY
alpine-a   102s   Running   True
```

Checking guest OS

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
```

Ping of fabric gateway

```
alpine-a:~$ ping 64.64.64.254
PING 64.64.64.254 (64.64.64.254) 56(84) bytes of data.
64 bytes from 64.64.64.254: icmp_seq=1 ttl=255 time=2.51 ms
64 bytes from 64.64.64.254: icmp_seq=2 ttl=255 time=0.659 ms
64 bytes from 64.64.64.254: icmp_seq=3 ttl=255 time=0.545 ms
64 bytes from 64.64.64.254: icmp_seq=4 ttl=255 time=0.462 ms
```

KPI measurement 

![Initial](./kpi-initial.png)

## Destroy

- delete virtual machine
- delete cudn
- delete localnet nncp by name
- apply new nncp that [deletes localnet](./no-localnet.yaml)
- delete vlan nncp by name
- apply new nncp that [deletes vlan](./no-vlan.yaml)

[[Back]](../../README.md)