# Migrate from OVN Localnet to Linux bridge - Type A

[[Back]](../README.md)

## Automation workflow

Input parameters
- upstream interfaces used by ovs localnet instances

Preparation-and-data-collection
- get localnet ovs instances associated with user-provided upstreams
- prepare `NodeNetworkConfigurationPolicy` CRD to delete localnet ovs
- detect `ClusterUserDefinedNetwork` CRDs to-be-deleted associated with localnet ovs
- detect `NetworkAttachmentDefinition` owned by cudns
- detect `VirtualMachine` using `NetworkAttachmentDefinition` owned by cudns - these vms will be patched later on
- prepare `NodeNetworkConfigurationPolicy` for linux bridges, one per upstream interface
- prepare `NetworkAttachmentDefinition` for Virtual Machine to connect to Linux Bridge
- prepare old-to-new multus mapping for every virtual machine that can be patched

User confirmation (Y/N) unless it is disabled

Execution
- clear virtual machine launchers from any previous live migration
- stop virtual machines then wait until stopped
- delete cudn
- delete ovs localnet
- create linux bridge
- create nads for linux bridge
- patch virtual machine networking
- start virtual machines then wait until running

## Example

- [automation setup](../../common/automation/README.md)
- input [task](./task.json)
- workflow [output](./output.md)

```
+----+-------------------------------------+----------+
| ID | Title                               | Duration |
+----+-------------------------------------+----------+
| 1  | clear virtual machine launchers     | 00:02    | 
| 2  | stop virtual machines (wait:False)  | 00:02    | 
| 3  | wait virtual machines stopped       | 00:11    | 
| 4  | delete cudn                         | 00:01    | 
| 5  | delete ovs localnet                 | 00:33    | 
| 6  | create linux bridge                 | 00:31    | 
| 7  | create linux bridge nads            | 00:01    | 
| 8  | patch virtual machines networking   | 00:04    | 
| 9  | start virtual machines (wait:False) | 00:03    | 
| 10 | wait virtual machines running       | 01:17    | 
+----+-------------------------------------+----------+
```

![KPI](./kpi.png)

[[Back]](../README.md)