# Migrate from Linux bridge to Cilium privnet - Type A

[[Back]](../README.md)

![Overview](./diagram.png)

## Workflow

- stop all virtual machines 
- disconnect upstream from linux bridge
- configure private network node attachment with upstream
- change interface multus definition inside virtual machine definition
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

![KPI](./automation/kpi.png)


[[Back]](../README.md)