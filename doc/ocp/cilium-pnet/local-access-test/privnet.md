# Private Network - local access test setup

[[Back]](./README.md) [[Prev]](./ns.md) [[Next]](./device.md)

## Private Network 

```yaml
apiVersion: isovalent.com/v1alpha1
kind: ClusterwidePrivateNetwork
metadata:
  name: blue
spec:
  networkAttachmentDefinitions:
    namespaceSelector:
      matchExpressions:
      - key: kubernetes.io/metadata.name
        operator: In
        values:
        - tenant-a
  subnets:
  - cidrv4: 64.64.64.0/24
    name: subnet-0
```

Expect to get `NetworkAttachmentDefinition` automatically created in the selected namespace

```
$ oc get net-attach-def -n tenant-a
NAME             AGE
blue-subnet-0    43s
```

Expect `OK` status here

```
$ kubectl exec -ti ds/cilium -n cilium -c cilium-agent -- cilium-dbg shell
bm6-1> privnet/status
Node                                            bm6-1                                     Status  OK

  Network blue                                                                                    OK
    Subnets   64.64.64.0/24
    Routes    No routes defined for network
    Local Endpoints 0                                                              Total Endpoints 0

    Endpoints           default (local)     0 Endpoints

    Connected INBs    
      No connected INBs
    

bm6-1> 
```

[[Back]](./README.md) [[Prev]](./ns.md) [[Next]](./device.md)