# CUDN w/Localnet Topology - Step 4: POD

[[Back]](./README.md) [[Prev](./cudn.md)] [[Next]](./vm.md)

`Pod` networking options
- **always** connects to Kubernetes POD CIDR
- **may** connect to `ClusterUserDefinedNetwork` as primary interface
- **may** connect to localnet `ClusterUserDefinedNetwork` via secondary interface

In case of localnet `ClusterUserDefinedNetwork` secondary connection
- no `Namespace` label required
- [ClusterUserDefinedNetwork](./cudn.md) must be configured with `role:Secondary`
- `Pod` selects `NetworkAttachmentDefinition` created by `ClusterUserDefinedNetwork`

```yaml
kind: Pod
metadata:
  annotations:
    k8s.v1.cni.cncf.io/networks: lnet-y
```

## Example

```yaml
apiVersion: v1
kind: Pod
metadata:
  annotations:
    k8s.v1.cni.cncf.io/networks: ysphy
  name: p1-1
  namespace: island-y2
spec:
  containers:
  - command:
    - sleep
    - infinite
    image: nicolaka/netshoot:latest
    name: netshoot
```

As the outcome, `Pod` connects to POD CIDR via `eth0` and to localnet via `net1` secondary interface

```
$ oc exec -it -n tenant-a p1 -- ip a 
1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 qdisc noqueue state UNKNOWN group default qlen 1000
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
    inet 127.0.0.1/8 scope host lo
2: eth0@if1421: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1400 qdisc noqueue state UP group default qlen 1000
    link/ether 0a:58:0a:82:01:fb brd ff:ff:ff:ff:ff:ff link-netnsid 0
    inet 10.130.1.251/23 brd 10.130.1.255 scope global eth0
3: net1@if1422: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    link/ether 0a:58:42:42:01:01 brd ff:ff:ff:ff:ff:ff link-netnsid 0
    inet 66.66.1.1/24 brd 66.66.1.255 scope global net1
```

[[Back]](./README.md) [[Prev](./cudn.md)] [[Next]](./vm.md)