# Private Network - local access test setup

[[Back]](./README.md) [[Next]](./ns.md)

## Cilium configuration

```yaml
spec:
  kubeProxyReplacement: true
  cni:
    chainingMode: none
  enterprise:
    featureGate:
      approved:
      - PrivateNetworks
      - PrivateNetworkLocalAccess
    privateNetworks:
      enabled: true
      mode: local-access
      networkAttachmentDefinitions:
        enabled: true
```

```
oc rollout restart deployment cilium-operator -n cilium
oc rollout restart daemonset cilium -n cilium
```

Expect to get new crds installed e.g.,
- ClusterwidePrivateNetwork
- PrivateNetworkEndpointSlice
- PrivateNetworkExternalEndpoint
- PrivateNetworkNodeAttachment

[[Back]](./README.md) [[Next]](./ns.md)