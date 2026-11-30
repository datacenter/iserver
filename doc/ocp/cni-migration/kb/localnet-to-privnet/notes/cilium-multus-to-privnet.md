# cilium - linux bridge to privnet migration

[[Back]](./README.md) [[Next]](./localnet-to-privnet-migration.md)

## Initial State

Possible state after openshift cluster migrated from ovn-k to cilium with virtual machines connected to linux bridge as secondary interfaces
- vlan subinterface(s) [created](./vlan-subinterface.md) to carry secondary traffic towards the fabric
- linux bridge with vlan upstream
- bridge nad for every virtual machine secondary interface
- virtual machine secondary interface configured with multus nad
- effectively all virtual machines' secondary traffic via nad, bridge hit uptream interface towards the fabric

## Goal

- migrate virtual machines secondary interface from "legacy multus" Linux bridge to private network
- reasons why
    - network policy
    - observability

## Workflow #1

- define privnet and pnna as in [here](./cilium-privnet-pnna.md)
- make sure pnna uses different upstream interface than existing Linux bridge
- stop virtual machine
- change interface multus definition and add extra annotation per virtual machine
- start virtual machine

Notes
- good for phased migrations
- keep in mind that virtual machines are assumed to have static ip configured on the secondary interface
- requires extra upstream interface since Linux bridge **cannot** have the same upstream interface ovs localnet as verified [here](./cilium-upstream-sharing.md)

## Workflow #2

- stop all virtual machines connected to linux bridge
- delete linux bridge and bridge nads
- define privnet and pnna as in [here](./cilium-privnet-pnna.md)
- this time pnna can use the same upstream as linux bridge have used
- change interface multus definition and add extra annotation per virtual machine
- start virtual machine

## To be tested

- any chance to avoid virtual machine restart especially in workflow #2

[[Back]](./README.md) [[Next]](./localnet-to-privnet-migration.md)