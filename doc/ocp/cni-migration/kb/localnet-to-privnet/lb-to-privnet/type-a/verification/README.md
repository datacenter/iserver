# Migrate from Linux bridge to Cilium privnet - Type A

[[Back]](../README.md)

Starting point
- single Alpine linux virtual machine connected with secondary interface to Linux bridge
- proper connection to the network
- as documented [here](../../common/README.md)

![Initial](./kpi-initial.png)

Workflow
- stop all virtual machines 
- delete linux bridge and nad
- configure private network and private network node attachment with upstream
- change interface multus definition inside virtual machine definition
- start virtual machine

## Step: stop virtual machine

```
$ virtctl stop -n tenant-a alpine-a
VM alpine-a was scheduled to stop
$ oc get vm -n tenant-a
NAME       AGE   STATUS    READY
alpine-a   9h    Stopped   False
```

## Step: delete bridge and nads

```yaml
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: bridge-over-ens9f0-1664
spec:
  desiredState:
    interfaces:
    - name: br-ens9f0-1664
      type: linux-bridge
      state: absent
      bridge:
        options:
          stp:
            enabled: false
        port:
          - name: ens9f0.1664
```

```
$ ip a l ens9f0.1664
241: ens9f0.1664@ens9f0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    link/ether b4:96:91:f9:3a:00 brd ff:ff:ff:ff:ff:ff
```

nad-to-be-deleted [reference](../../common/nad.yaml)

## Step: create private network

```yaml
apiVersion: isovalent.com/v1alpha1
kind: ClusterwidePrivateNetwork
metadata:
  name: pnet1
spec:
  subnets:
  - name: subnet-0
    cidrv4: 64.64.64.0/24
    routes:
    - destination: 0.0.0.0/0
      gateway: 64.64.64.254
  networkAttachmentDefinitions:
    namespaceSelector:
      matchLabels:
        kubernetes.io/metadata.name: tenant-a
```

NAD is expected to be auto-created as per definition

```
$ oc get net-attach-def -n tenant-a
NAME             AGE
pnet1-subnet-0   9s
```

## Step: update cilium config devices

Edit cilium config to add upstream interface used by local access. 

>[!CAUTION]
>Keep your default interface

```yaml
spec:
  devices: bond0.800,ens9f0+
```

```
oc rollout restart deployment cilium-operator -n cilium
oc rollout restart daemonset cilium -n cilium
```

Verify

```
$ kubectl exec -ti ds/cilium -n cilium -c cilium-agent -- bpftool net list -j | python -mjson.tool | grep 1664
                "devname": "ens9f0.1664",
                "devname": "ens9f0.1664",
```

## Step: create private network node attachment

>[!NOTE]
>pnna definition is with user-defined vlan subinterface since it already exists

```yaml
apiVersion: isovalent.com/v1alpha1
kind: PrivateNetworkNodeAttachment
metadata:
  name: pnet1-attach
spec:
  privateNetworkRef:
    name: pnet1
  attachments:
  - interface: ens9f0.1664
```

Verify

```
$ kubectl exec -ti ds/cilium -n cilium -c cilium-agent -- cilium-dbg shell
bm6-1> db/show privnet-node-attachments
Origin                                      Interface           ParentInterface   Type           Config   NodeSelected   Network   Subnets         Conflict   Status
PrivateNetworkNodeAttachment/pnet1-attach   ens9f0.1664 (241)   N/A               user-managed   N/A      true           pnet1     <all-subnets>   none       Done (13.7s ago)
```

expect to see interface ifIndex in round brackets. If you see (!) it may mean that something went wrong in devices configuration and there is no ebpf program attached to this interface

## Step: reconfigure virtual machine

```yaml
spec:
    template:
        metadata:
            annotations:
                privnet.isovalent.com/secondary-network-attachments: '[{"network": "pnet1", "ipv4": "64.64.64.152"}]'
        spec:
            networks:
            - multus:
                networkName: pnet1-subnet-0
              name: net1
```

## Step: start virtual machine

```
$ virtctl start -n tenant-a alpine-a
VM alpine-a was scheduled to start
```

verify

```
alpine-a:~$ ping 64.64.64.254
PING 64.64.64.254 (64.64.64.254) 56(84) bytes of data.
64 bytes from 64.64.64.254: icmp_seq=1 ttl=254 time=1.03 ms
64 bytes from 64.64.64.254: icmp_seq=2 ttl=254 time=0.533 ms
```

![Back](./kpi-back.png)

## Going back to linux bridge

>[!NOTE]
>there is no need to change devices configuration in ciliumconfig to get connectivity via linux bridge

- shutdown vm
- delete pnna
- delete pnet
- create linux bridge and nad
- patch vm
- start vm

[[Back]](../README.md)