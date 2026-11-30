# Private Network - local access test setup

[[Back]](./README.md) [[Prev]](./device.md) [[Next]](./setup.md)

## Pod w/primary interface

Define [pod](./file/p1.yaml)

```
$ oc exec -it -n tenant-a p1 -- ip a
183: eth0@if184: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1450 qdisc noqueue state UP group default 
    link/ether 5a:9a:5c:d6:f5:3a brd ff:ff:ff:ff:ff:ff link-netnsid 0
    inet 64.64.64.123/32 scope global eth0
```

Gateway in network fabric

```
$ oc exec -it -n tenant-a p1 -- ping 64.64.64.254
PING 64.64.64.254 (64.64.64.254) 56(84) bytes of data.
64 bytes from 64.64.64.254: icmp_seq=1 ttl=254 time=0.865 ms
```

## Pod w/secondary interface

Define [pod](./file/p2.yaml)

```
$ oc exec -n tenant-a p2 -- ip a
185: eth0@if186: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default 
    link/ether a2:f2:f4:5e:d2:6a brd ff:ff:ff:ff:ff:ff link-netnsid 0
    inet 10.253.2.137/32 scope global eth0
187: eth1@if188: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1450 qdisc noqueue state UP group default 
    link/ether 0a:23:98:94:41:2c brd ff:ff:ff:ff:ff:ff link-netnsid 0
    inet 64.64.64.124/32 scope global eth1
```

Gateway in network fabric

```
$ oc exec -n tenant-a p2 -- ping 64.64.64.254
PING 64.64.64.254 (64.64.64.254) 56(84) bytes of data.
64 bytes from 64.64.64.254: icmp_seq=1 ttl=254 time=0.832 ms
```

## Virtual Machine w/primary interface

Define [virtual machine](./file/alpine1.yaml)

```
alpine1:~$ ip a
2: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1450 qdisc pfifo_fast state UP group default qlen 1000
    link/ether 92:5d:c5:9c:2b:e5 brd ff:ff:ff:ff:ff:ff
    inet 64.64.64.125/24 scope global eth0
```

Gateway in network fabric

```
alpine1:~$ ping 64.64.64.254
PING 64.64.64.254 (64.64.64.254) 56(84) bytes of data.
64 bytes from 64.64.64.254: icmp_seq=1 ttl=254 time=0.661 ms
```

## Virtual Machine w/secondary interface

Define [virtual machine](./file/alpine2.yaml)

```
alpine2:~$ ip a
2: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc pfifo_fast state UP group default qlen 1000
    link/ether 02:82:bc:43:63:3c brd ff:ff:ff:ff:ff:ff
    inet 10.0.2.2/24 scope global eth0
3: eth1: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1450 qdisc pfifo_fast state UP group default qlen 1000
    link/ether 02:82:bc:43:63:3d brd ff:ff:ff:ff:ff:ff
    inet 64.64.64.126/24 scope global eth1
```

Gateway in network fabric

```
alpine2:~$ ping 64.64.64.254
PING 64.64.64.254 (64.64.64.254) 56(84) bytes of data.
64 bytes from 64.64.64.254: icmp_seq=1 ttl=254 time=0.607 ms
```


[[Back]](./README.md) [[Prev]](./privnet.md) [[Next]](./setup.md)