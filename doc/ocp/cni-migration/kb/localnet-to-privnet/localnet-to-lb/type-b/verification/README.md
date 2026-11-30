# Migrate from OVN Localnet to Linux bridge - Type B

[[Back]](../README.md)

## Goal

- validate feasibility of migration procedure using basic Alpine Linux virtual machine

## Initial state

Step: check interface mac

In `VirtualMachineInstance`
```
  - infoSource: domain, guest-agent, multus-status
    interfaceName: eth1
    ipAddress: 64.64.64.152
    ipAddresses:
    - 64.64.64.152
    - fe80::2f:6cff:fee2:988b
    linkState: up
    mac: 02:2f:6c:e2:98:8b
    name: net1
    podInterfaceName: pod6c270ef2f25
    queueCount: 1
```

inside the vm

```
alpine-a:~$ ip a
1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 qdisc noqueue state UNKNOWN group default qlen 1000
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
    inet 127.0.0.1/8 scope host lo
       valid_lft forever preferred_lft forever
    inet6 ::1/128 scope host proto kernel_lo 
       valid_lft forever preferred_lft forever
2: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1400 qdisc pfifo_fast state UP group default qlen 1000
    link/ether 02:2f:6c:e2:98:8a brd ff:ff:ff:ff:ff:ff
    inet 10.0.2.2/24 scope global eth0
       valid_lft forever preferred_lft forever
    inet6 fe80::2f:6cff:fee2:988a/64 scope link proto kernel_ll 
       valid_lft forever preferred_lft forever
3: eth1: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc pfifo_fast state UP group default qlen 1000
    link/ether 02:2f:6c:e2:98:8b brd ff:ff:ff:ff:ff:ff
    inet 64.64.64.152/24 scope global eth1
       valid_lft forever preferred_lft forever
    inet6 fe80::2f:6cff:fee2:988b/64 scope link proto kernel_ll 
       valid_lft forever preferred_lft forever
```

## hot-unplug an interface 

Edit `VirtualMachine` to define `state:absent` in interface specification of secondary interface

As soon as the change is applied, inside the virtual machine

```
alpine-a:~$ ip a
1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 qdisc noqueue state UNKNOWN group default qlen 1000
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
    inet 127.0.0.1/8 scope host lo
       valid_lft forever preferred_lft forever
    inet6 ::1/128 scope host proto kernel_lo 
       valid_lft forever preferred_lft forever
2: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1400 qdisc pfifo_fast state UP group default qlen 1000
    link/ether 02:2f:6c:e2:98:8a brd ff:ff:ff:ff:ff:ff
    inet 10.0.2.2/24 scope global eth0
       valid_lft forever preferred_lft forever
    inet6 fe80::2f:6cff:fee2:988a/64 scope link proto kernel_ll 
       valid_lft forever preferred_lft forever
```

Live migration is triggered

```
$ oc get pod -n tenant-a
NAME                           READY   STATUS      RESTARTS   AGE
virt-launcher-alpine-a-c6vwp   0/3     Completed   0          13h
virt-launcher-alpine-a-kd6sm   3/3     Running     0          75s
virt-launcher-fedora-a-4xddg   2/2     Running     0          14m
```

## Create bridge with no upstream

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
```

# Create bridge network attachment definition

```yaml
apiVersion: k8s.cni.cncf.io/v1
kind: NetworkAttachmentDefinition
metadata:
  name: lnet-y
  namespace: tenant-a
  annotations:
    k8s.v1.cni.cncf.io/resourceName: bridge.network.kubevirt.io/br1664
spec:
  config: '{
    "cniVersion": "0.3.1",
    "name": "br1664-vm-a",
    "type": "bridge",
    "bridge": "br1664",
    "ipam": {}
  }'
```

# hot plug

Edit the `VirtualMachine` object to define both interface with the same mac address as before and network associated with new nad

```yaml
spec:
  template:
    spec:
      domain:
        interfaces:
        - macAddress: 02:2f:6c:e2:98:8b
          name: net1
          bridge: {}
      networks:
      - name: net1
        multus:
          networkName: lnet-y
```

Another migration is automatically trigerred

```
$ oc get pod -n tenant-a
NAME                           READY   STATUS      RESTARTS   AGE
virt-launcher-alpine-a-c6vwp   0/3     Completed   0          13h
virt-launcher-alpine-a-kd6sm   0/3     Completed   0          12m
virt-launcher-alpine-a-l7cq2   3/3     Running     0          6m57s
```

However. interface is down even if mac address has not changed

```
alpine-a:~$ ip a
1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 qdisc noqueue state UNKNOWN group default qlen 1000
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
    inet 127.0.0.1/8 scope host lo
       valid_lft forever preferred_lft forever
    inet6 ::1/128 scope host proto kernel_lo 
       valid_lft forever preferred_lft forever
2: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1400 qdisc pfifo_fast state UP group default qlen 1000
    link/ether 02:2f:6c:e2:98:8a brd ff:ff:ff:ff:ff:ff
    inet 10.0.2.2/24 scope global eth0
       valid_lft forever preferred_lft forever
    inet6 fe80::2f:6cff:fee2:988a/64 scope link proto kernel_ll 
       valid_lft forever preferred_lft forever
4: eth1: <BROADCAST,MULTICAST> mtu 1500 qdisc noop state DOWN group default qlen 1000
    link/ether 02:2f:6c:e2:98:8b brd ff:ff:ff:ff:ff:ff
```

After manual `ifconfig eth1 up` and `ifup eth1`

```
alpine-a:~# ifup -f eth1
alpine-a:~# ip a
1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 qdisc noqueue state UNKNOWN group default qlen 1000
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
    inet 127.0.0.1/8 scope host lo
       valid_lft forever preferred_lft forever
    inet6 ::1/128 scope host proto kernel_lo 
       valid_lft forever preferred_lft forever
2: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1400 qdisc pfifo_fast state UP group default qlen 1000
    link/ether 02:2f:6c:e2:98:8a brd ff:ff:ff:ff:ff:ff
    inet 10.0.2.2/24 scope global eth0
       valid_lft forever preferred_lft forever
    inet6 fe80::2f:6cff:fee2:988a/64 scope link proto kernel_ll 
       valid_lft forever preferred_lft forever
4: eth1: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc pfifo_fast state UP group default qlen 1000
    link/ether 02:2f:6c:e2:98:8b brd ff:ff:ff:ff:ff:ff
    inet 64.64.64.152/24 scope global eth1
       valid_lft forever preferred_lft forever
    inet6 fe80::2f:6cff:fee2:988b/64 scope link proto kernel_ll 
       valid_lft forever preferred_lft forever
```

## Decommision localnet

steps as usual
expected outcome is that bonded vlan upstream intf has no longer parent

before

```
$ ip a l bond0.1664
360: bond0.1664@bond0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue master ovs-system state UP group default qlen 1000
    link/ether 3c:26:e4:1e:03:c4 brd ff:ff:ff:ff:ff:ff
```

after

```
$ ip a l bond0.1664
405: bond0.1664@bond0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    link/ether 3c:26:e4:1e:03:c4 brd ff:ff:ff:ff:ff:ff
```

## Update linux bridge upstream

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
          - name: bond0.1664
```

```
$ ip a l bond0.1664
405: bond0.1664@bond0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue master br1664 state UP group default qlen 1000
    link/ether 3c:26:e4:1e:03:c4 brd ff:ff:ff:ff:ff:ff
```

Connectivity is restored 

## automatic fixup mdev approach

```
        - name: cloudinitdisk
          cloudInitNoCloud:
            userData: |
              #cloud-config
              password: ...
              chpasswd: { expire: False }
              manage_etc_hosts: true
              write_files:
                - path: /usr/local/bin/net-hotplug.sh
                  permissions: '0755'
                  owner: root:root
                  content: |
                    #!/bin/sh
                    if [ "$ACTION" = "add" ]; then
                        /sbin/ifup -f "$MDEV"
                    fi
              runcmd:
                - grep -q 'net-hotplug.sh' /etc/mdev.conf || echo 'eth[0-9]+ 0:0 660 */usr/local/bin/net-hotplug.sh' >> /etc/mdev.conf
            networkData: |
              version: 2
              ethernets:
                eth0:
                  dhcp4: true
                eth1:
                  addresses: [ 64.64.64.152/24 ]
```

```
alpine-a:~$ ls /usr/local/bin/
net-hotplug.sh
alpine-a:~$ grep hotplug /etc/mdev.conf 
eth[0-9]+ 0:0 660 */usr/local/bin/net-hotplug.sh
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
    link/ether 02:2f:6c:e2:98:a6 brd ff:ff:ff:ff:ff:ff
    inet 10.0.2.2/24 scope global eth0
       valid_lft forever preferred_lft forever
    inet6 fe80::2f:6cff:fee2:98a6/64 scope link proto kernel_ll 
       valid_lft forever preferred_lft forever
3: eth1: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc pfifo_fast state UP group default qlen 1000
    link/ether 02:2f:6c:e2:98:a7 brd ff:ff:ff:ff:ff:ff
    inet 64.64.64.152/24 scope global eth1
       valid_lft forever preferred_lft forever
    inet6 fe80::2f:6cff:fee2:98a7/64 scope link proto kernel_ll 
       valid_lft forever preferred_lft forever
```

but interface still down

```
alpine-a:~$ ip a
1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 qdisc noqueue state UNKNOWN group default qlen 1000
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
    inet 127.0.0.1/8 scope host lo
       valid_lft forever preferred_lft forever
    inet6 ::1/128 scope host proto kernel_lo 
       valid_lft forever preferred_lft forever
2: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1400 qdisc pfifo_fast state UP group default qlen 1000
    link/ether 02:2f:6c:e2:98:a6 brd ff:ff:ff:ff:ff:ff
    inet 10.0.2.2/24 scope global eth0
       valid_lft forever preferred_lft forever
    inet6 fe80::2f:6cff:fee2:98a6/64 scope link proto kernel_ll 
       valid_lft forever preferred_lft forever
4: eth1: <BROADCAST,MULTICAST> mtu 1500 qdisc noop state DOWN group default qlen 1000
    link/ether 02:2f:6c:e2:98:a7 brd ff:ff:ff:ff:ff:ff
```

looks that udev not mdev is used

```
alpine-a:~$ rc-status -a | grep mdev
 mdev                                                              [  started  ]
alpine-a:~$ cat /proc/sys/kernel/hotplug
alpine-a:~$ ps aux | grep -E 'mdev|udev'
 1561 root      0:00 /sbin/udevd
 2611 alpine    0:00 grep -E mdev|udev
```

## automatic fixup udev approach

```yaml
        - name: cloudinitdisk
          cloudInitNoCloud:
            userData: |
              #cloud-config
              password: ...
              chpasswd: { expire: False }
              manage_etc_hosts: true
              write_files:
                - path: /etc/udev/rules.d/99-net-hotplug.rules
                  permissions: '0644'
                  owner: root:root
                  content: |
                    ACTION=="add", SUBSYSTEM=="net", KERNEL=="eth*", RUN+="/sbin/ifup -f $name"
              runcmd:
                - udevadm control --reload-rules
            networkData: |
              version: 2
              ethernets:
                eth0:
                  dhcp4: true
                eth1:
                  addresses: [ 64.64.64.152/24 ]
```

Run steps
- state:absent
- bridge no upstrea
- nad
- edit/patch vm
- delete localnet
- add upstream bridge

```
alpine-a:~$ ip a
1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 qdisc noqueue state UNKNOWN group default qlen 1000
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
    inet 127.0.0.1/8 scope host lo
       valid_lft forever preferred_lft forever
    inet6 ::1/128 scope host proto kernel_lo 
       valid_lft forever preferred_lft forever
2: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1400 qdisc pfifo_fast state UP group default qlen 1000
    link/ether 02:2f:6c:e2:98:a8 brd ff:ff:ff:ff:ff:ff
    inet 10.0.2.2/24 scope global eth0
       valid_lft forever preferred_lft forever
    inet6 fe80::2f:6cff:fee2:98a8/64 scope link proto kernel_ll 
       valid_lft forever preferred_lft forever
4: eth1: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc pfifo_fast state UP group default qlen 1000
    link/ether 02:2f:6c:e2:98:a9 brd ff:ff:ff:ff:ff:ff
    inet 64.64.64.152/24 scope global eth1
       valid_lft forever preferred_lft forever
    inet6 fe80::2f:6cff:fee2:98a9/64 scope link proto kernel_ll 
       valid_lft forever preferred_lft forever
```

All good!

[[Back]](../README.md)