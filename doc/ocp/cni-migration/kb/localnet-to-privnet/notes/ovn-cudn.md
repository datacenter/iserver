# ovn cudn

[[Back]](./README.md) [[Next]](./ovn-locanet-vm.md)

- static ip address assignment i.e. ipam disabled
- physicalNetworkName refers to bridge mapping

>[!NOTE]
>ipam is supported in localnet however in the context of migration to cilium where ipam does not work on secondary interface, it is better to test static ip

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
      - tenant-b
  network:
    localnet:
      physicalNetworkName: localnet-y
      role: Secondary
      ipam: 
        mode: Disabled
    topology: Localnet
```

Creation of `ClusterUserDefinedNetwork` triggers `NetworkAttachmentDefinition` in eevery selected namespace

```
$ oc get net-attach-def -A
NAMESPACE                  NAME      AGE
tenant-a                   lnet-y    25s
tenant-b                   lnet-y    25s
```

Closer look at one of nads

```yaml
spec:
  config: '{
    "cniVersion":"1.1.0",
    "mtu":1500,
    "name":"cluster_udn_lnet-y",
    "netAttachDefName":"tenant-a/lnet-y",
    "physicalNetworkName":"localnet-y",
    "role":"secondary",
    "topology":"localnet",
    "type":"ovn-k8s-cni-overlay"
  }'
```

[[Back]](./README.md) [[Next]](./ovn-locanet-vm.md)