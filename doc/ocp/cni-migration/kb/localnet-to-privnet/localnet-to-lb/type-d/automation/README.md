# Migrate from OVN Localnet to Linux bridge - Type D

[[Back]](../README.md)

## Automation workflow

Input parameters
- upstream interfaces used by ovs localnet instances
- extra upstream interfaces used for linux bridge

Preparation-and-data-collection
- get localnet ovs instances associated with user-provided upstreams
- check if extra upstream interfaces used by linux bridge or ovs instance
- prepare `NodeNetworkConfigurationPolicy` CRD to delete localnet ovs
- detect `ClusterUserDefinedNetwork` CRDs to-be-deleted associated with localnet ovs
- detect `NetworkAttachmentDefinition` owned by cudns
- detect `VirtualMachine` using `NetworkAttachmentDefinition` owned by cudns - these vms will be patched later on
- prepare `NodeNetworkConfigurationPolicy` for linux bridges, one per (extra) upstream interface
- prepare `NetworkAttachmentDefinition` for Virtual Machine to connect to Linux Bridge
- prepare old-to-new multus mapping for every virtual machine that can be patched

User confirmation (Y/N) unless it is disabled

Execution
- clear vitual machine launchers in `Completed` phase from any previous live migration
- stop virtual machines that are not live migration ready
- wait till all stop
- create linux bridge with the extra upstream
- prepare linux bridge nads
- live patch virtual machine networking 
- clear vitual machine launchers in `Completed` phase from two live migrations, otherwise cudn will not delete
- delete ovs localnet and cudn
- create linux bridge with the original upstream
- prepare linux bridge nads
- perform patch of stopped virtual machines like in [workflow a](../../type-a/README.md)
- start virtual machines (the ones not lm ready and not hot patched)
- live patch virtual machine networking 
- decomission linux bridge that uses extra upstream
- wait for virtual machines running

## Example

- [automation setup](../../common/automation/README.md)
- input [task](./task.json)
- workflow [output](./output.md)

```

```

![KPI](./kpi.png)

[[Back]](../README.md)