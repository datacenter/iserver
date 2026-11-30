# Migrate from Localnet to Linux Bridge - Type B

[[Back]](../README.md)

![Overview](./diagram.png)

## Introduction

Instead of performing virtual machine shutdown to change network connectivity as in [workflow A](../type-a/README.md), leverage NIC Hotplug/Unplug feature introduced in Kubevirt versions 1.4 as documented [here](https://kubevirt.io/user-guide/network/hotplug/interfaces/). Supported in OpenShift 4.18+ version.

Hot unplug is supported only for interfaces connected through bridge binding which is perfect fit for both Localnet and Linux Bridge migration use case.

Hot plug/unplug does not require live migration if
- Multus CNI runs as thick plugin
- [Multus Dynamic Network Controller](https://github.com/k8snetworkplumbingwg/multus-dynamic-networks-controller) is running

OpenShift Virtualization **does not deploy** the controller, so hot plug/unplug is associated with live migration, which means that the virtual machine must have container disk or use live migration capable storage backend.

In case of Localnet to Linux Bridge migration, the same interface with the same mac address should change connection to multus network attachment definition. Otherwise, plugging new interface and unplugging old one, would have definitely an impact on guest OS starting with interface name change. Since the idea here is to make the transition transpartent for guest operating system, we are looking at two step approach

Step 1:
- remove interface by marking it with `state:absent`
- hot unplug will trigger live migration

Step 2:
- once step 1 completes successfully
- hotplug interface with the same mac address and new network nad reference
- hot plug will trigger live migration

Once 2nd migration finishes, the virtual machine has the same interface connected to new network. 

Keeping the same mac address was essential step, otherwise guest OS would detect the interface plugged in step 2 as completely new one, giving it a different name. Note: not all Linux distributions will do that seamlessly. [alpine linux](./alpine.md) needs some tweaking for example.

## Workflow

- create Linux bridge with upstream interface used by ovs localnet, this configuration **moves** upstream away from ovs localnet to linux bridge, breaking connectivity over the secondary interface
- hot unplug multus interface that was connected to ovs localnet triggering live migration
- define bridge nad per virtual machine interface
- hot replug multus interface via bridge nad triggering live migration
- decomission cudn and localnet

## Analysis

- [verification](./verification/README.md)
- [automation](./automation/README.md)

## Outcome

>[!NOTE]
>Virtual machines not ready for live migration are stopped, redefined and started

- migration works i.e. virtual machine has network connectivity post-migration without any user intervention
- vm is not restarted or shut down/up, the uptime confirms live migration is doing the trick
- vm outage as per workflow design and caused by unplug and replug procedure
- downtime very similar to [workflow-a](../type-a/README.md), especially for the relatively fast booting linux virtual machines, for long booting virtual machines, this workflow will cause shorther outage

**Summary**: the fact the vm is not shut down, applications remain up, even if downtime may be similar to previous workflow, makes this approach better from [workflow-a](../type-a/README.md). However, the requirement is live-migration readiness.

Example workflow execution times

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

![KPI](./automation/kpi.png)

[[Back]](../README.md)