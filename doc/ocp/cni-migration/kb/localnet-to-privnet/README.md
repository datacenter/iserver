# OVN Localnet to Cilium Private Network

[[Back]](../../README.md)

## Test environment notes

- 3-node bare metal openshift cluster running OCP 4.21+
- Migration target: Cilium 1.19.x
- focus on functionality, not scale
- two privnets over dedicated bonded vlan upstream interface
- virtual machines: Catalyst 8000v connected to two privnets, 2x Fedora and 2x Alpine, one per privnet
- primary virtual machine interface in pod cidr
- static ip address on secondary interface
- vm shutdown, migration, restarts whenever required
- external telegraf checks vm reachability (ping) during migration
- results visualized via prometheus/grafana stack

Success criteria
- virtual machine operation and ip reachable post migration
- in case of live migration, virtual machines expected to stay up with impact related to migration only

## Migration paths

### phased: via linux bridge

High level workflow
- ovn: localnet to linux bridge ([details](./localnet-to-lb/README.md))
- ovn-to-cilium cni migration ([details](./ovn-to-cilium/README.md))
- cilium: linux bridge to privnet ([details](./lb-to-privnet/README.md))

Notes
- each migration phase ends with fully functional setup from networking perspective
- linux bridge connection has limitations related to visibility and network policy compared with both ovs localnet and cilium private network
- if the environment is live migration friendly, virtual machines stay up during every migration phase/step

### single-step: ovs localnet straight to cilium privnet

High level workflow based on modified generic [ovn-to-cilkum cni migration](../../README.md)
- `CiliumConfiguration` allowing for node-by-node `CiliumNodeConfig` controlled migration
- live migration of virtual machines away from migrated node
- decomission ovs localnet on the migrated node
- configure `PrivateNetworkNodeAttachment` on the migrated node
- live migration of the virtual machines back
- [details](./one-shot/README.md)

Notes
- no transition via linux bridge
- entire cluster with running virtual machines transitions from OVN w/ovs-localnet to Cilium with private network
- if the environment is live migration friendly, virtual machines stay up throughout entire workflow

[[Back]](../../README.md)