# CUDN w/Localnet Topology - Step 3: CUDN

[[Back]](./README.md) [[Prev](./namespace.md)] [[Next]](./pod.md)

`ClusterUserDefinedNetwork` defines
- namespace where it is operational, selected by label or name
- optional ip subnet, format is list of strings, one or two items, ipv4 and/or ipv6 subnet

IP subnet
- if ip subnet is not defined, ip address must be defined statically
- ip address spoofing checks enabled with ip subnet defined
- mac address spoofing checks always-on

Requirements:
- `spec:network:topology` configured with `Localnet`
- `spec:network:localnet:role` configured with `Secondary`
- `spec:network:localnet:physicalNetworkName` configured value must match localnet value in bridge-mappings in [ovs](./ovs.md)

```yaml
apiVersion: k8s.ovn.org/v1
kind: ClusterUserDefinedNetwork
metadata:
  name: lnet-y
spec:
  namespaceSelector:
    matchExpressions:
    - key: kubernetes.io/metadata.name
      operator: In
      values:
      - tenant-a
  network:
    localnet:
      physicalNetworkName: localnet-y
      role: Secondary
      subnets:
      - 66.66.1.0/24
    topology: Localnet
```

CUDN triggers NAD in the selected namespaces with the following example configuration

```
$ oc get net-attach-def -n tenant-a 
NAME     AGE
lnet-y   14s
```

```json
{
  "cniVersion":"1.1.0",
  "mtu":1500,
  "name":"cluster_udn_lnet-y",
  "netAttachDefName":"tenant-a/lnet-y",
  "physicalNetworkName":"localnet-y",
  "role":"secondary",
  "subnets":"66.66.1.0/24",
  "topology":"localnet",
  "type":"ovn-k8s-cni-overlay"
}
```

[[Back]](./README.md) [[Prev](./namespace.md)] [[Next]](./pod.md)