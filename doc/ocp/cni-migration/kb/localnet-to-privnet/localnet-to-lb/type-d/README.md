# Migrate from Localnet to Linux Bridge - Type D

[[Back]](../README.md)

![Overview](./diagram.png)

## Introduction

This is a possible optimization over [workflow c](../type-c/README.md) to minimize the outage cause by single upstream disconnected from ovs localnet to linux bridge during transition. In this workflow, there is an extra interface that can be temporarily used to avoid break-before-make scenario.

## Workflow

- create Linux bridge with **dedicated upstream** and does not breake connectivity over the secondary interface
- define bridge nad per virtual machine interface
- update multus interface via bridge nad triggering live migration
- decomission cudn and localnet
- define bridge and nads on the original upstream
- update multus interface via bridge nad triggering live migration
- decommision bridge and nads on the temporary upstream used for migration

## Analysis

- [verification](./verification/README.md)
- [automation](./automation/README.md)

## Outcome

>[!NOTE]
>Virtual machines not ready for live migration are stopped, redefined and started

- migration works i.e. virtual machine has network connectivity post-migration without any user intervention
- vm is not restarted or shut down/up
- vm outage gets closer to zero, currently related with live migration and probably with mac update or linux bridge timers (tbc)
- downtime even lower than [workflow-c](../type-c/README.md), thanks to extra upstream

Summary: the best characteristics

Example workflow execution times

```
+----+----------------------------------------+----------+
| ID | Title                                  | Duration |
+----+----------------------------------------+----------+
| 1  | clear virtual machine launchers        | 00:01    | 
| 2  | stop virtual machines (wait:False)     | 00:00    | 
| 3  | wait virtual machines stopped          | 00:11    | 
| 4  | create linux bridge                    | 00:31    | 
| 5  | create linux bridge nads               | 00:01    | 
| 6  | live patch virtual machines networking | 00:27    | 
| 7  | clear virtual machine launchers        | 00:02    | 
| 8  | delete cudn                            | 00:00    | 
| 9  | delete ovs localnet                    | 00:33    | 
| 10 | create linux bridge                    | 00:32    | 
| 11 | create linux bridge nads               | 00:00    | 
| 12 | live patch virtual machines networking | 00:38    | 
| 13 | clear virtual machine launchers        | 00:03    | 
| 14 | patch virtual machines networking      | 00:00    | 
| 15 | start virtual machines (wait:False)    | 00:01    | 
| 16 | wait virtual machines running          | 00:05    | 
| 17 | delete bridge via nncp                 | 00:33    | 
| 18 | delete bridge nad                      | 00:00    | 
+----+----------------------------------------+----------+
```

![KPI](./automation/kpi.png)

[[Back]](../README.md)