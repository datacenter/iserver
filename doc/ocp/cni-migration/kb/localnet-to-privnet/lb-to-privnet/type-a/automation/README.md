# Migrate from Linux bridge to Cilium privnet - Type A

[[Back]](../README.md)

## Automation workflow

Input parameters
- upstream interfaces used by linux bridges
- target private network gateway per upstream
- virtual machine static ip addresses

Preparation-and-data-collection
- get linux bridges associated with user-provided upstream
- prepare `NodeNetworkConfigurationPolicy` CRD to delete linux bridge
- collect `NetworkAttachmentDefinition` CRDs associated with linux bridges
- detect `VirtualMachine` using nads - these vms will be patched later on
- prepare `ClusterwidePrivateNetwork` CRD per upstream, this is where `pnet4` input value is used
- prepare `PrivateNetworkNodeAttachment` CRD per pnet and upstream
- prepare old-to-new multus mapping for every virtual machine that can be patched
- prepare `VirtualMachine` annotations, this is where `map` input value is used
- check CiliumConfig necessary changes and private network readiness

User confirmation (Y/N) unless it is disabled

Execution
- clear virtual machine launchers
- add cilium device
- stop virtual machines (wait:False)
- wait virtual machines stopped
- delete bridge via nncp
- create pnet
- create pnna
- patch virtual machines networking
- start virtual machines (wait:True)
- delete bridge nad

## Example

- [automation setup](../../common/automation/README.md)
- input [task](./task.json)
- workflow [output](./output.md)

```
+----+------------------------------------+----------+
| ID | Title                              | Duration |
+----+------------------------------------+----------+
| 1  | clear virtual machine launchers    | 00:01    | 
| 2  | add cilium device                  | 01:28    | 
| 3  | stop virtual machines (wait:False) | 00:02    | 
| 4  | wait virtual machines stopped      | 00:06    | 
| 5  | delete bridge via nncp             | 00:27    | 
| 6  | create pnet                        | 00:01    | 
| 7  | create pnna                        | 00:00    | 
| 8  | patch virtual machines networking  | 00:04    | 
| 9  | start virtual machines (wait:True) | 00:18    | 
| 10 | delete bridge nad                  | 00:01    | 
+----+------------------------------------+----------+
```

![KPI](./kpi.png)

[[Back]](../README.md)