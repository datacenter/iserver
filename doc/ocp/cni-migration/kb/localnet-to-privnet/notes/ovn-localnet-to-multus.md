# ovn - localnet to linux bridge migration

[[Back]](./README.md) [[Next]](./cilium-privnet-pnna.md)

## Initial State

- vlan subinterface(s) [created](./vlan-subinterface.md) to carry localnet traffic towards the fabric
- ovs localnet switch [instantiated](./ovn-localnet.md) with vlan upstream
- cudn localnet [created](./ovn-cudn.md) with namespace selected
- network attachment definitions created with `ovn-k8s-cni-overlay` type
- virtual machines deployed with secondary interface connected to multus nad i.e. effectively localnet upstream path

## Goal

- migrate virtual machines secondary interface from localnet to "legacy multus" Linux bridge
- this could be pre-migration step when OVN needs to be migrated to Cilium CNI since localnet constructs are no longer valid post migration

[[Back]](./README.md) [[Next]](./cilium-privnet-pnna.md)