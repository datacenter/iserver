# Migrate from OVN Localnet to Linux bridge - Type D

[[Back]](../README.md)

## Goal

>[!CAUTION]
>OpenShift 4.22.2 with Kubevirt 1.8 and live nad feature supported

- validate feasibility of migration procedure using basic Alpine Linux virtual machine
- extra upstream interface for nad transition

## Initial virtual machine state

Step: check interface mac

In `VirtualMachineInstance`
```
  - infoSource: domain, guest-agent, multus-status
    interfaceName: eth1
    ipAddress: 64.64.64.152
    ipAddresses:
    - 64.64.64.152
    - fe80::5b:96ff:fefa:9fcf
    linkState: up
    mac: 02:5b:96:fa:9f:cf
    name: net1
    podInterfaceName: pod6c270ef2f25
    queueCount: 1
```

inside the vm

```
alpine-a:~$ uptime
 09:45:21 up 6 min,  0 users,  load average: 0.00, 0.00, 0.00

alpine-a:~$ ip a
1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 qdisc noqueue state UNKNOWN group default qlen 1000
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
    inet 127.0.0.1/8 scope host lo
       valid_lft forever preferred_lft forever
    inet6 ::1/128 scope host proto kernel_lo 
       valid_lft forever preferred_lft forever
2: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1400 qdisc pfifo_fast state UP group default qlen 1000
    link/ether 02:5b:96:fa:9f:ce brd ff:ff:ff:ff:ff:ff
    inet 10.0.2.2/24 scope global eth0
       valid_lft forever preferred_lft forever
    inet6 fe80::5b:96ff:fefa:9fce/64 scope link proto kernel_ll 
       valid_lft forever preferred_lft forever
3: eth1: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc pfifo_fast state UP group default qlen 1000
    link/ether 02:5b:96:fa:9f:cf brd ff:ff:ff:ff:ff:ff
    inet 64.64.64.152/24 scope global eth1
       valid_lft forever preferred_lft forever
    inet6 fe80::5b:96ff:fefa:9fcf/64 scope link proto kernel_ll 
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

via this upstream

```
$ ip a l ens9f0.1664
182: ens9f0.1664@ens9f0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue master ovs-system state UP group default qlen 1000
    link/ether b4:96:91:f9:3a:00 brd ff:ff:ff:ff:ff:ff
```

## Prepare linux bridge

In this migration workflow verification, the assumption is that there is an extrea (temporary) upstream interface `ens9f1` to the fabric that connets to the same L2 domain

```yaml
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: vlan1664-2
spec:
  desiredState:
    interfaces:
    - name: ens9f1.1664
      state: up
      type: vlan
      vlan:
        base-iface: ens9f1
        id: 1664
```

```
$ ip a l ens9f1.1664
186: ens9f1.1664@ens9f1: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    link/ether b4:96:91:f9:3a:01 brd ff:ff:ff:ff:ff:ff
```

THe bridge will use this dedicated upstream

```yaml
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: bridge-over-vlan1664-transition
spec:
  desiredState:
    interfaces:
    - name: br1664tr
      type: linux-bridge
      state: up
      bridge:
        options:
          stp:
            enabled: false
        port:
          - name: ens9f1.1664
```

Upstream interface connected to newly created bridge

```
$ ip a l ens9f1.1664
186: ens9f1.1664@ens9f1: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue master br1664tr state UP group default qlen 1000
    link/ether b4:96:91:f9:3a:01 brd ff:ff:ff:ff:ff:ff
```

The traffic via ovs localnet still works since the change so far had zero impact on this part of the setup

![Localnet-with-bridge](./kpi-localnet-with-bridge.png)

Prepare nad

```yaml
apiVersion: k8s.cni.cncf.io/v1
kind: NetworkAttachmentDefinition
metadata:
  name: bridge-tr-1664
  namespace: tenant-a
  annotations:
    k8s.v1.cni.cncf.io/resourceName: bridge.network.kubevirt.io/br1664tr
spec:
  config: '{
    "cniVersion": "0.3.1",
    "name": "br1664tr-tenant-a",
    "type": "bridge",
    "bridge": "br1664tr",
    "ipam": {}
  }'
```

We have now to nad options

```
$ oc get net-attach-def -n tenant-a
NAME                   AGE
bridge-tr-1664         12s
localnet-ens9f0-1664   17m
```

## Live nad update

Edit `VirtualMachine` and change nad

```yaml
spec:
    template:
        spec:
            networks:
            - multus:
                networkName: bridge-tr-1664
                name: net1
```

Migration required condition triggered

```
  - lastProbeTime: null
    lastTransitionTime: "2026-11-18T09:57:46Z"
    reason: AutoMigrationDueToLiveUpdate
    status: "True"
    type: MigrationRequired
```

```
$ oc get vmim -A
NAMESPACE   NAME                             PHASE       VMI
tenant-a    kubevirt-workload-update-pxhgf   Succeeded   alpine-a
```

```
$ oc get pod -n tenant-a
NAME                           READY   STATUS      RESTARTS   AGE
virt-launcher-alpine-a-5c6sh   3/3     Running     0          27s
virt-launcher-alpine-a-tr6n7   0/3     Completed   0          19m
```

More importantly, connection is automatically restored and we have very short unavailability during the actual migration

![kpi-during-migration](./kpi-during-migration.png)

The virtual machine guest OS state is also looking good

```
alpine-a:~$ uptime
 10:00:37 up 21 min,  0 users,  load average: 0.00, 0.00, 0.00

alpine-a:~$ ip a
1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 qdisc noqueue state UNKNOWN group default qlen 1000
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
    inet 127.0.0.1/8 scope host lo
       valid_lft forever preferred_lft forever
    inet6 ::1/128 scope host proto kernel_lo 
       valid_lft forever preferred_lft forever
2: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1400 qdisc pfifo_fast state UP group default qlen 1000
    link/ether 02:5b:96:fa:9f:ce brd ff:ff:ff:ff:ff:ff
    inet 10.0.2.2/24 scope global eth0
       valid_lft forever preferred_lft forever
    inet6 fe80::5b:96ff:fefa:9fce/64 scope link proto kernel_ll 
       valid_lft forever preferred_lft forever
3: eth1: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc pfifo_fast state UP group default qlen 1000
    link/ether 02:5b:96:fa:9f:cf brd ff:ff:ff:ff:ff:ff
    inet 64.64.64.152/24 scope global eth1
       valid_lft forever preferred_lft forever
    inet6 fe80::5b:96ff:fefa:9fcf/64 scope link proto kernel_ll 
       valid_lft forever preferred_lft forever
```

So far so good!

## Transition back to ovs localnet

When transitioning back to ovs localnet, looks like packet loss is only in ovs2lb direction, not in lb2ovs

![kpi-rounds](./kpi-rounds.png)

The possible explanation is that OVS does not run STP by default and puts the new port into Forwarding state immediately (zero outage). When moving from OVS to Linux bridge, the Linux bridge sees a brand-new veth port attach and forces it through STP Listening and Learning timers, dropping all packets for several seconds before allowing traffic to pass.

## Linux bridge optimization

```yaml
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: bridge-over-vlan1664-transition
spec:
  desiredState:
    interfaces:
    - name: br1664tr
      type: linux-bridge
      state: up
      bridge:
        options:
          stp:
            enabled: false
            forward-delay: 2
        port:
          - name: ens9f1.1664
```

Note: setting forward-delay to 0 value is not supported

```
      NmstateError: InvalidArgument: Desired STP forward delay 0 is not in the range of [2,30]
      : failed to execute nmstatectl apply --no-commit --timeout 480: exit status 1
```

Checking the bridge state

```yaml
      - accept-all-mac-addresses: false
        bridge:
          options:
            group-addr: 01:80:C2:00:00:00
            group-forward-mask: 0
            group-fwd-mask: 0
            hash-max: 4096
            mac-ageing-time: 300
            multicast-last-member-count: 2
            multicast-last-member-interval: 100
            multicast-membership-interval: 26000
            multicast-querier: false
            multicast-querier-interval: 25500
            multicast-query-interval: 12500
            multicast-query-response-interval: 1000
            multicast-query-use-ifaddr: false
            multicast-router: auto
            multicast-snooping: true
            multicast-startup-query-count: 2
            multicast-startup-query-interval: 3125
            stp:
              enabled: false
              forward-delay: 2
              hello-time: 2
              max-age: 20
              priority: 32768
            vlan-default-pvid: 1
            vlan-protocol: 802.1q
          port:
          - name: ens9f1.1664
            stp-hairpin-mode: false
            stp-path-cost: 100
            stp-priority: 32
            vlan:
              enable-native: false
              mode: trunk
              trunk-tags:
              - id-range:
                  max: 4094
                  min: 2
```

WHen running the test, still an impact, small but...

![kpi-fwd-delay](./kpi-br-fwd-delay.png)

[[Back]](../README.md)