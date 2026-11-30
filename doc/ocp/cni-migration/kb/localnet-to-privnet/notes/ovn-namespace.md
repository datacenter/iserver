# ovn - namespace

[[Back]](./README.md) [[Next]](./ovn-cudn.md)

- no need to annotate namespace in any cudn-specific way for localnet secondary
- two namespaces created to check macpool 
- namespace selected by [cudn]() using labels
- this selection is important to trigger `NetworkAttachmentDefinition` auto-creation

```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: tenant-a
  labels:
    localnet: "y"
---
apiVersion: v1
kind: Namespace
metadata:
  name: tenant-b
  labels:
    mutatevirtualmachines.kubemacpool.io: ignore
    localnet: "y"
```

[[Back]](./README.md) [[Next]](./ovn-cudn.md)