# Migrate from Localnet to Linux Bridge - Type C

[[Back]](../README.md)

![Overview](./diagram.png)

## Introduction

Instead of performing 2-phased live migration as in [workflow B](../type-b/README.md), leverage Live NAD update feature introduced in Kubevirt versions 1.8 beta as documented [here](https://kubevirt.io/user-guide/network/hotplug/nad_reference/). Supported in OpenShift 4.22+ version.

KubeVirt supports updating the NetworkAttachmentDefinition (NAD) reference on a running Virtual Machine (VM) without requiring a reboot. This allows the user to change the network a VM is connected to by modifying the networkName field and waiting for a live migration of the VMI.

Requirements
- the VM must be live-migratable
- the target NetworkAttachmentDefinition must exist

## Workflow

- create Linux bridge with upstream interface used by ovs localnet, this configuration **moves** upstream away from ovs localnet to linux bridge, breaking connectivity over the secondary interface
- define bridge nad per virtual machine interface
- update multus interface via bridge nad triggering live migration
- decomission cudn and localnet

## Analysis

- [verification](./verification/README.md)
- [automation](./automation/README.md)

## Outcome

>[!NOTE]
>Virtual machines not ready for live migration are stopped, redefined and started

- migration works i.e. virtual machine has network connectivity post-migration without any user intervention
- vm is not restarted or shut down/up, the uptime confirms live migration is doing the trick (applicable to live-migration capable vms)
- vm outage as per workflow design and caused by reusing the same upstream that is disconnected from ovs localnet and plugged into linux bridge, then live update procedure starts
- downtime much lower from [workflow-b](../type-b/README.md), thanks to live migration and no need for 2-step approach

Summary: while virtual machine outage is still non-zero, this workflow has the best characteristics so far

Example workflow execution times

```
+----+----------------------------------------+----------+
| ID | Title                                  | Duration |
+----+----------------------------------------+----------+
| 1  | clear virtual machine launchers        | 00:01    | 
| 2  | stop virtual machines (wait:False)     | 00:00    | 
| 3  | wait virtual machines stopped          | 00:11    | 
| 4  | create linux bridge                    | 00:37    | 
| 5  | create linux bridge nads               | 00:00    | 
| 6  | patch virtual machines networking      | 00:01    | 
| 7  | start virtual machines (wait:False)    | 00:00    | 
| 8  | live patch virtual machines networking | 00:30    | 
| 9  | clear virtual machine launchers        | 00:03    | 
| 10 | delete cudn                            | 00:01    | 
| 11 | delete ovs localnet                    | 00:32    | 
| 12 | wait virtual machines running          | 00:01    | 
+----+----------------------------------------+----------+
```

![KPI](./automation/kpi.png)

[[Back]](../README.md)