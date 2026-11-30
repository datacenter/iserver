# Private Network - local access test setup

[[Back]](./README.md) [[Prev]](./privnet.md) [[Next]](./app.md)

## Step #1 - identify networking layout

- verify network connectivity for example by checking lldp neighbors
- identify interface that will be used for private network local access, can be vlan subinterface over your main kube interface or over dedicated interface(s)
- make sure that fabric is correctly configured to attach the network with matching encap over these interfaces
- fabric configured with vlan1664 and vlan1665 over extra interfaces, with 64.64.64.254/24 and 65.65.65.254/24 gateways respectively

Example

```
# iserver get k8s nns -v lldp --cluster bm6
+----+-------+----------+-------------------+-------+------+-------------+---------------+
| ID | Node  | Ethernet | MAC               | State | LLDP | Nei System  | Nei Interface |
+----+-------+----------+-------------------+-------+------+-------------+---------------+
| 1  | bm6-1 | eno5     | ..:..:..:..:..:.. | V     | V    | switch-A    | Ethernet1/4   | 
| 2  | bm6-1 | eno6     | ..:..:..:..:..:.. | V     | V    | switch-B    | Ethernet1/4   | 
| 9  | bm6-1 | ens9f0   | ..:..:..:..:..:.. | V     | V    | switch-A    | Ethernet1/29  | 
| 10 | bm6-1 | ens9f1   | ..:..:..:..:..:.. | V     | V    | switch-B    | Ethernet1/29  | 
| 11 | bm6-2 | eno5     | ..:..:..:..:..:.. | V     | V    | switch-A    | Ethernet1/5   | 
| 12 | bm6-2 | eno6     | ..:..:..:..:..:.. | V     | V    | switch-B    | Ethernet1/5   | 
| 19 | bm6-2 | ens9f0   | ..:..:..:..:..:.. | V     | V    | switch-A    | Ethernet1/31  | 
| 20 | bm6-2 | ens9f1   | ..:..:..:..:..:.. | V     | V    | switch-B    | Ethernet1/31  | 
| 21 | bm6-3 | eno5     | ..:..:..:..:..:.. | V     | V    | switch-A    | Ethernet1/6   | 
| 22 | bm6-3 | eno6     | ..:..:..:..:..:.. | V     | V    | switch-B    | Ethernet1/6   | 
| 29 | bm6-3 | ens9f0   | ..:..:..:..:..:.. | V     | V    | switch-A    | Ethernet1/30  | 
| 30 | bm6-3 | ens9f1   | ..:..:..:..:..:.. | V     | V    | switch-B    | Ethernet1/30  | 
+----+-------+----------+-------------------+-------+------+-------------+---------------+
```

- main kube interface is bond over eno5, eno6
- interfaces ens9f0 and ens9f1 can be used for private network local access
- network fabric configured with matching setup

## Step #2 - configure upstream interface

Cilium supports two methods of creating vlan subinterface for local access traffic
- managed-mode: when vlan subinterface is created by Cilium
- user-managed-mode: when vlan subinterface is crated by user

The example below follows user-managed-mode option, preparing vlan 1664 on interface ens9f0 on all cluster nodes

```yaml
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: vlan1664
spec:
  desiredState:
    interfaces:
    - name: ens9f0.1664
      state: up
      type: vlan
      vlan:
        base-iface: ens9f0
        id: 1664
```

once applied

```
$ ip a l ens9f0.1664
179: ens9f0.1664@ens9f0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    link/ether b4:96:91:f9:3a:00 brd ff:ff:ff:ff:ff:f
```

## Step #3 - attach bpf 

The newly created vlan subinterface must have associated bpf program, this is controlled with `spec:devices` in cilium configuration

>[!CAUTION]
>Keep your default interface

```yaml
spec:
    devices: bond0.703,ens9f0+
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

## Step #4: create private network node attachment

>[!NOTE]
>pnna definition is with user-defined vlan subinterface since it already exists

```yaml
apiVersion: isovalent.com/v1alpha1
kind: PrivateNetworkNodeAttachment
metadata:
  name: ens9f0-1664-blue-attach
spec:
  privateNetworkRef:
    name: blue
  attachments:
  - interface: ens9f0.1664
```

Verify

```
bm6-1> db/show privnet-node-attachments
Origin                                                 Interface           ParentInterface   Type           Config   NodeSelected   Network   Subnets         Conflict   Status
PrivateNetworkNodeAttachment/ens9f0-1664-blue-attach   ens9f0.1664 (179)   N/A               user-managed   N/A      true           blue      <all-subnets>   none       Done (1.3m ago)
```

Expect to see interface ifIndex in round brackets, remember if ifindex and pnna output is node specific. If you see (!) instead of ifIndex value, it may mean that something went wrong in devices configuration and there is no ebpf program attached to this interface

[[Back]](./README.md) [[Prev]](./privnet.md) [[Next]](./app.md)