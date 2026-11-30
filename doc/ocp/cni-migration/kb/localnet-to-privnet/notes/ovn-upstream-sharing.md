# ovn - upstream interface sharing

[[Back]](./README.md) [[Next]](./ovn-localnet-to-multus.md)

VLAN interface is created on the cluster using `NodeNetworkConfigurationPolicy` as in [here](./vlan-subinterface.md). There are few ways for applications to use it as secondary interface
- pod with macvlan `NetworkAttachmentDefinition` refering to upstream vlan interface as master
- `NodeNetworkConfigurationPolicy` linux bridge with vlan interface upstream for pod or vm to connect with bridge nad
- vm localnet i.e. ovs bridge with vlan interface upstream for pod or vm to connect

The question is if the same upstream interface can be used by multiple configuration options. 

Short answer is: upstream interface **cannot** be shared for different multus options

Let's check that on top of vm localnet. The use case could be migration from localnet to "native multus"

## Linux bridge

If the goal is to connect virtual machines' secondary interface, bridge nad connected to linux bridge is the way to go.

Step 1 - create the linux bridge that uses the same upstream interface as [localnet](./ovn-localnet.md)

```yaml
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: bridge-over-vlan1664
spec:
  desiredState:
    interfaces:
    - name: br1664
      type: linux-bridge
      state: up
      bridge:
        options:
          stp:
            enabled: false
        port:
          - name: bond0.1664
```

```
$ bridge link
113: bond0.1664@bond0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 master br1664 state forwarding priority 32 cost 100
```

bridge is created but that breaks localnet connectivity...

```
c8kv-a#ping 64.64.64.254
Type escape sequence to abort.
Sending 5, 100-byte ICMP Echos to 64.64.64.254, timeout is 2 seconds:
.....
Success rate is 0 percent (0/5)
```

IMPORTANT: when bridge is deleted, vm still has no connection
- interface shut/no-shut no help
- vm recreate: no help
- localnet ovs recreate helped

## macvlan

>[!CAUTION]
>MACVLAN NAD is only supported for pods. It does not work for virtual machines.

Keeping static IP address allocation

```yaml
apiVersion: "k8s.cni.cncf.io/v1"
kind: NetworkAttachmentDefinition
metadata:
  name: vlan1664
  namespace: default
spec:
  config: '{
    "cniVersion": "0.3.1",
    "name": "vlan1664",
    "plugins": [
      {
        "type": "macvlan",
        "master": "bond0.1664",
        "mode": "bridge",
        "ipam": {
          "type": "static"
        }
      }
    ]
  }'
```

Netshoot with 2nd interface using `NetworkAttachmentDefinition`

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: netshoot
  namespace: default
  labels:
    app: netshoot
spec:
  replicas: 1
  selector:
    matchLabels:
      app: netshoot
  template:
    metadata:
      annotations:
        k8s.v1.cni.cncf.io/networks: '[
          {
            "name": "vlan1664",
            "interface": "net1",
            "ips": ["64.64.64.152/24"]
          }
        ]'
      labels:
        app: netshoot
    spec:
      containers:
      - name: netshoot
        image: nicolaka/netshoot:latest
        command: ["/bin/sh", "-c", "sleep inf"]
        securityContext:
          runAsUser: 0
          capabilities:
            add: ["IPC_LOCK","SYS_RESOURCE","NET_RAW", "NET_ADMIN"]
```

Deployment fails since upstream interface is already configured for localnet

```
error adding pod default_netshoot-5bcb974b95-wsbv5 to CNI network "multus-cni-network": 
  plugin type="multus-shim" 
  name="multus-cni-network" failed (add): 
    CmdAdd (shim): 
      CNI request failed with status 400:
        error adding container to network "vlan1664": plugin type="macvlan" failed (add): 
          failed to create macvlan: device or resource busy
```

[[Back]](./README.md) [[Next]](./ovn-localnet-to-multus.md)