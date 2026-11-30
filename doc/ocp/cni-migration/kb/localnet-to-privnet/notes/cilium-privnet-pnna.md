# cilium - privnet with pnna

[[Back]](./README.md) [[Next]](./cilium-privnet-vm.md)
>[!CAUTION]
>the cilium cluster used for the tests is **different from ovn cluster**. However, the main topic that is investigated is related to in-plance ovn to cilium migration so configs are aliged as much as possible.

## CiliumConfig

```yaml
spec:
  devices: !! make-sure-to-add-pnna-upstream-here !!
  enterprise:
    featureGate:
      approved:
      - PrivateNetworks
      - MultiNetwork
      - PrivateNetworkLocalAccess
    privateNetworks:
      enabled: true
      mode: local-access
      networkAttachmentDefinitions:
        enabled: true
```

## namespace

the same namespaces as in [ovn case](./ovn-namespace.md)

## vlan subinterface

assumption is that vlan subinterface is already [created](./vlan-subinterface.md). Cilium is capable of creating managed vlan subinterface with different `PrivateNetworkNodeAttachment` definition, however the main topic here is migration from OVN to Cilium and in OVN case, vlan will be very likely already defined using `NodeNetworkConfigurationPolicy`

```
$ ip a l eno5.1664
2282: eno5.1664@eno5: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    link/ether 3c:57:31:cc:0d:02 brd ff:ff:ff:ff:ff:ff
```

## Private network

Assuming in-place migration, cilium private network would use the same logic to select namespaces as [cudn](./ovn-cudn.md). However, in cudn case, due to no-ipam, the actual subnet cidr is not defined. in cilium case, it **must** be defined.

```yaml
apiVersion: isovalent.com/v1alpha1
kind: ClusterwidePrivateNetwork
metadata:
  name: blue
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
        localnet: "y"
```

net-attach-def created

```
$ oc get net-attach-def -A
NAMESPACE   NAME            AGE
tenant-a    blue-subnet-0   2m13s
tenant-b    blue-subnet-0   2m13s
```

closer look at nad spec

```yaml
spec:
    config: '{
        "cniVersion": "0.3.1", 
        "type": "cilium-cni", 
        "enable-debug": false,
        "log-format": "text-ts", 
        "log-file": "/var/run/cilium/cilium-cni.log", 
        "private-networks": {"network": "blue", "subnet": "subnet-0"}
    }'
```

## Local access

OVN locanet is very similar to Cilium privnet local-access feature controlled with `PrivateNetworkNodeAttachment` object

```yaml
apiVersion: isovalent.com/v1alpha1
kind: PrivateNetworkNodeAttachment
metadata:
  name: blue-attach
spec:
  attachments:
  - interface: eno5.1664
  privateNetworkRef:
    name: blue
```

If you forget `devices` update in cilium config

```
bm2> db/show privnet-node-attachments
Origin                                     Interface       ParentInterface   Type           Config   NodeSelected   Network   Subnets         Conflict   Status
PrivateNetworkNodeAttachment/blue-attach   eno5.1664 (!)   N/A               user-managed   N/A      true           blue      <all-subnets>   none       Done (16.1m ago)
```

```
bm2> privnet/status
Node                                             bm2                                Status  DEGRADED

  Network blue                                                                              DEGRADED
      Interface "eno5.1664" not selected by Cilium: device has no addresses
    Subnets   10.10.10.0/24
    Routes    No routes defined for network
    Local Endpoints 0                                                              Total Endpoints 0

    Endpoints           ocp (local)         0 Endpoints

    Connected INBs    
      No connected INBs
```

The proper way is having cilium config with

```
devices: bond0.702,eno5+
```

## Transition note

Similar devices configuration **must** be done in the transition step along with br-ex if pnna is created early

[[Back]](./README.md) [[Next]](./cilium-privnet-vm.md)