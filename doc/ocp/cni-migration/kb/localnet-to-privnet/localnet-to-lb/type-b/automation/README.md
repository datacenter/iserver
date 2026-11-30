# Migrate from OVN Localnet to Linux bridge - Type B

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
- clear vitual machine launchers in `Completed` phase from any previous live migration
- stop virtual machines that are not live migration ready
- wait till all stop
- create linux bridge with the same upstream, this effectively breaks connectivity for secnodary interface
- prepare linux bridge nads
- perform patch of stopped virtual machines like in [workflow a](../../type-a/README.md)
- hot patch virtual machine networking following the 2-step approach i.e. first `state:absent` hot unplug followed with hog plug to new nad
- as soon as virtual machine migrates for the 2nd time, it immediately reconnects to network as linux bridge is already configured with upstream
- start virtual machines (the ones not lm ready and not hot patched)
- clear vitual machine launchers in `Completed` phase from two live migrations, otherwise cudn will not delete
- delete ovs localnet and cudn
- wait for virtual machines running

## Example

- [automation setup](../../common/automation/README.md)
- input [task](./task.json)
- workflow [output](./output.md)

```
+----+---------------------------------------+----------+
| ID | Title                                 | Duration |
+----+---------------------------------------+----------+
| 1  | clear virtual machine launchers       | 00:01    | 
| 2  | stop virtual machines (wait:False)    | 00:00    | 
| 3  | wait virtual machines stopped         | 00:11    | 
| 4  | create linux bridge                   | 00:36    | 
| 5  | create linux bridge nads              | 00:01    | 
| 6  | patch virtual machines networking     | 00:01    | 
| 7  | start virtual machines (wait:False)   | 00:00    | 
| 8  | hot patch virtual machines networking | 01:46    | 
| 9  | clear virtual machine launchers       | 00:05    | 
| 10 | delete cudn                           | 00:00    | 
| 11 | delete ovs localnet                   | 00:33    | 
| 12 | wait virtual machines running         | 00:00    | 
+----+---------------------------------------+----------+
```

![KPI](./kpi.png)

[[Back]](../README.md)