# Migrate from OVN Localnet to Linux bridge - Type C

[[Back]](../README.md)

## Goal

>[!CAUTION]
>OpenShift 4.22.2 with Kubevirt 1.8 and live nad feature supported

- validate feasibility of migration procedure using basic Alpine Linux virtual machine

## Initial virtual machine state

Step: check interface mac

In `VirtualMachineInstance`
```
  - infoSource: domain, guest-agent, multus-status
    interfaceName: eth1
    ipAddress: 64.64.64.152
    ipAddresses:
    - 64.64.64.152
    - fe80::5b:96ff:fefa:9fcd
    linkState: up
    mac: 02:5b:96:fa:9f:cd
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
    link/ether 02:5b:96:fa:9f:cc brd ff:ff:ff:ff:ff:ff
    inet 10.0.2.2/24 scope global eth0
       valid_lft forever preferred_lft forever
    inet6 fe80::5b:96ff:fefa:9fcc/64 scope link proto kernel_ll 
       valid_lft forever preferred_lft forever
3: eth1: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc pfifo_fast state UP group default qlen 1000
    link/ether 02:5b:96:fa:9f:cd brd ff:ff:ff:ff:ff:ff
    inet 64.64.64.152/24 scope global eth1
       valid_lft forever preferred_lft forever
    inet6 fe80::5b:96ff:fefa:9fcd/64 scope link proto kernel_ll 
       valid_lft forever preferred_lft forever
```

## Initial networking setup

Current connection to ovs localnet is defined with

```yaml
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: localnet-vlan1664
spec:
  desiredState:
    interfaces:
    - name: ovs-localnet-1
      type: ovs-bridge
      state: up
      bridge:
        allow-extra-patch-ports: true
        options:
          stp: false
          mcast-snooping-enable: true
        port:
        - name: ens9f0.1664
    ovn:
      bridge-mappings:
      - localnet: localnet-1
        bridge: ovs-localnet-1
        state: present
```

```yaml
apiVersion: k8s.ovn.org/v1
kind: ClusterUserDefinedNetwork
metadata:
  name: localnet-1664
spec:
  namespaceSelector:
    matchExpressions:
    - key: kubernetes.io/metadata.name
      operator: In
      values:
      - tenant-a
  network:
    localnet:
      physicalNetworkName: localnet-1
      role: Secondary
      ipam: 
        mode: Disabled
    topology: Localnet
```

that triggers nad creation

```
$ oc get net-attach-def -n tenant-a
NAME            AGE
localnet-1664   21m
```

finally the virtual machine network

```yaml
spec:
    template:
        spec:
            networks:
            - name: default
                pod: {}
            - multus:
                networkName: localnet-1664
                name: net1
```

Test virtual machine is reachable from external kpi setup

![KPI-Localnet](./kpi-localnet.png)

## Prepare linux bridge

In this migration workflow verification, the assumption is that there is only one upstream interface to the fabric. there are two options

Flow #1
- create disconnected linux bridge
- migrate nad
- disconnect upstream from ovs localnet to linux bridge

Flow #2
- create linux bridge with the same upstream as ovs localnet
- it will immediately disconnect vms
- migrate nad

In the context of manual verification, it does not matter which one is selected. Picking up #1

```
$ ip a l ens9f0.1664
154: ens9f0.1664@ens9f0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue master ovs-system state UP group default qlen 1000
    link/ether b4:96:91:f9:3a:00 brd ff:ff:ff:ff:ff:ff
```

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
          - name: ens9f0.1664
```

```
$ ip a l ens9f0.1664
169: ens9f0.1664@ens9f0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue master br1664 state UP group default qlen 1000
    link/ether b4:96:91:f9:3a:00 brd ff:ff:ff:ff:ff:ff
```

![Localnet-lost](./connection-lost.png)

Prepare nad

```yaml
apiVersion: k8s.cni.cncf.io/v1
kind: NetworkAttachmentDefinition
metadata:
  name: bridge-1664
  namespace: tenant-a
  annotations:
    k8s.v1.cni.cncf.io/resourceName: bridge.network.kubevirt.io/br1664
spec:
  config: '{
    "cniVersion": "0.3.1",
    "name": "br1664-tenant-a",
    "type": "bridge",
    "bridge": "br1664",
    "ipam": {}
  }'
```

## Live nad update

Edit `VirtualMachine` and change nad

```yaml
spec:
    template:
        spec:
            networks:
            - multus:
                networkName: bridge-1664
                name: net1
```

Migration required condition triggered

```
  - lastProbeTime: null
    lastTransitionTime: "2026-11-18T08:41:20Z"
    reason: AutoMigrationDueToLiveUpdate
    status: "True"
    type: MigrationRequired
```

```
$ oc get vmim -A
NAMESPACE   NAME                             PHASE        VMI
tenant-a    kubevirt-workload-update-mtbjp   Scheduling   alpine-a
```

```
$ oc get pod -n tenant-a
NAME                           READY   STATUS     RESTARTS   AGE
virt-launcher-alpine-a-5g59s   3/3     Running    0          31m
virt-launcher-alpine-a-qpmq2   1/3     Init:2/3   0          62s
```

Once migration is finished

```
$ oc get vmim -A
NAMESPACE   NAME                             PHASE       VMI
tenant-a    kubevirt-workload-update-mtbjp   Succeeded   alpine-a
```

```
$ oc get pod -n tenant-a
NAME                           READY   STATUS      RESTARTS   AGE
virt-launcher-alpine-a-5g59s   0/3     Completed   0          32m
virt-launcher-alpine-a-qpmq2   3/3     Running     0          111s
```

More importantly, connection is automatically restored

![Localnet-lost](./connection-restored.png)

The virtual machine guest OS state is also looking good

```
alpine-a:~$ uptime
 08:45:39 up 34 min,  0 users,  load average: 0.00, 0.00, 0.00

alpine-a:~$ ip a
1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 qdisc noqueue state UNKNOWN group default qlen 1000
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
    inet 127.0.0.1/8 scope host lo
       valid_lft forever preferred_lft forever
    inet6 ::1/128 scope host proto kernel_lo 
       valid_lft forever preferred_lft forever
2: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1400 qdisc pfifo_fast state UP group default qlen 1000
    link/ether 02:5b:96:fa:9f:cc brd ff:ff:ff:ff:ff:ff
    inet 10.0.2.2/24 scope global eth0
       valid_lft forever preferred_lft forever
    inet6 fe80::5b:96ff:fefa:9fcc/64 scope link proto kernel_ll 
       valid_lft forever preferred_lft forever
3: eth1: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc pfifo_fast state UP group default qlen 1000
    link/ether 02:5b:96:fa:9f:cd brd ff:ff:ff:ff:ff:ff
    inet 64.64.64.152/24 scope global eth1
       valid_lft forever preferred_lft forever
    inet6 fe80::5b:96ff:fefa:9fcd/64 scope link proto kernel_ll 
       valid_lft forever preferred_lft forever
```

All good!

[[Back]](../README.md)