# Migrate from Localnet to Linux Bridge - Type A

[[Back]](../README.md)

![Overview](./diagram.png)

## Workflow

- stop all virtual machines connected to localnet
- decomission localnet incl. ovs
- create Linux bridge connected to upstream Linux bridge used previously by ovs localnet
- define bridge nad per virtual machine interface
- change interface multus definition (if nad name is the same, that may be not required)
- start virtual machine

## Analysis

- [verification](./verification/README.md)
- [automation](./automation/README.md)

## Outcome

- migration works i.e. virtual machine has network connectivity post-migration without any user intervention
- vm outage as per workflow design i.e. vm shutdown
- downtime depends on time to execute the migration steps when vm is down **and** vm bootup time
- vm boot time can significantly increase the downtime e.g., c8kv downtime is longer than linux fedora/alpine

Example workflow execution times

```
+----+-------------------------------------+----------+
| ID | Title                               | Duration |
+----+-------------------------------------+----------+
| 1  | clear virtual machine launchers     | 00:02    | 
| 2  | stop virtual machines (wait:False)  | 00:02    | 
| 3  | wait virtual machines stopped       | 00:05    | 
| 4  | delete cudn                         | 00:06    | 
| 5  | delete ovs localnet                 | 00:32    | 
| 6  | create linux bridge                 | 00:32    | 
| 7  | create linux bridge nads            | 00:01    | 
| 8  | patch virtual machines networking   | 00:01    | 
| 9  | start virtual machines (wait:False) | 00:02    | 
| 10 | wait virtual machines running       | 00:10    | 
+----+-------------------------------------+----------+
```

![KPI](./automation/kpi.png)

[[Back]](../README.md)