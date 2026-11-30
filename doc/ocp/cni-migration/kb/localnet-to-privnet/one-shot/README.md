# Single step migration localnet to privnet - Verification

[[Back]](../README.md)

High level workflow based on modified generic [ovn-to-cilkum cni migration](../../../README.md)
- `CiliumConfiguration` allowing for node-by-node `CiliumNodeConfig` controlled migration
- live migration of virtual machines away from migrated node
- decomission ovs localnet on the migrated node
- configure `PrivateNetworkNodeAttachment` on the migrated node
- live migration of the virtual machines back

Notes
- no transition via linux bridge
- entire cluster with running virtual machines transitions from OVN w/ovs-localnet to Cilium with private network
- if the environment is live migration friendly, virtual machines stay up throughout entire workflow

## Analysis

- [verification](./verification/README.md)
- automation (tbd)

## Outcome (based on completed verification)

- migration works i.e. virtual machine has network connectivity post-migration without any user intervention
- assuming live migration works, virtual machines stay up throuhgput entire procedure
- node-by-node ovn-to-cilium migration works
- virtual machine downtime limited to live migration events **only**

![KPI](./verification/kpi.png)

[[Back]](../README.md)