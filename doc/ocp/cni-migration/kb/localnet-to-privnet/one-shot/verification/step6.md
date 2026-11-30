# Single step migration localnet to privnet - Verification - Step 6

[[Back]](./README.md) [[Prev]](./step5.md) [[Next]](./step7.md)

```
Step 6: Restart cluster
=======================


+----+-------+-------+-------+--------+------+-----+-----+--------+-------------------+-----+
| ID | Node  | Ready | Taint | Memory | Disk | PID | MCP | Role   | IP                | Age |
+----+-------+-------+-------+--------+------+-----+-----+--------+-------------------+-----+
| 1  | bm4-1 | ✓     | ---   | ✓      | ✓    | ✓   | ✓   | Master | 10.58.51.65 (int) | 2d  | 
|    |       |       |       |        |      |     |     | Worker |                   |     | 
+----+-------+-------+-------+--------+------+-----+-----+--------+-------------------+-----+
| 2  | bm4-2 | ✓     | ---   | ✓      | ✓    | ✓   | ✓   | Master | 10.58.51.66 (int) | 3d  | 
|    |       |       |       |        |      |     |     | Worker |                   |     | 
+----+-------+-------+-------+--------+------+-----+-----+--------+-------------------+-----+
| 3  | bm4-3 | ✓     | ---   | ✓      | ✓    | ✓   | ✓   | Master | 10.58.51.67 (int) | 2d  | 
|    |       |       |       |        |      |     |     | Worker |                   |     | 
+----+-------+-------+-------+--------+------+-----+-----+--------+-------------------+-----+

Set Machine Config Pool Pause
-----------------------------
- name: worker
- pause: False

~~~
apiVersion: machineconfiguration.openshift.io/v1
kind: MachineConfigPool
metadata:
  name: worker
spec:
  paused: false
~~~
Patch successful

Set Machine Config Pool Pause
-----------------------------
- name: master
- pause: False

~~~
apiVersion: machineconfiguration.openshift.io/v1
kind: MachineConfigPool
metadata:
  name: master
spec:
  paused: false
~~~
Patch successful

Wait for mcp-initiated cluster nodes restart
--------------------------------------------
Max time: 3600 seconds
Node [bm4-1] Status ['Ready', 'PreferNoSchedule', 'UpdateInProgress']
Node [bm4-2] Status ['Ready', 'PreferNoSchedule', 'UpdateInProgress']
Node [bm4-3] Status ['Ready', 'PreferNoSchedule', 'UpdateInProgress']
Node [bm4-2] Status ['Ready']
Node [bm4-2] Status ['Ready', 'NoSchedule', 'unschedulable']
Node [bm4-2] Status ['Not Ready', 'NoSchedule', 'NoExecute', 'unschedulable', 'unreachable', 'agent-not-ready']
Node [bm4-2] down on restart
Node [bm4-2] Status ['Not Ready', 'NoSchedule', 'NoExecute', 'unschedulable', 'unreachable', 'agent-not-ready', 'not-ready']
Node [bm4-2] Status ['Not Ready', 'NoSchedule', 'NoExecute', 'unschedulable', 'agent-not-ready', 'not-ready']
Node [bm4-2] Status ['Ready', 'NoSchedule', 'NoExecute', 'agent-not-ready', 'not-ready']
Node [bm4-2] Status ['Ready', 'NoSchedule', 'agent-not-ready']
Node [bm4-3] Status ['Ready', 'NoSchedule', 'unschedulable']
Node [bm4-2] Status ['Ready']
Node [bm4-2] back operational
Node [bm4-3] Status ['Not Ready', 'NoSchedule', 'NoExecute', 'unschedulable', 'unreachable', 'agent-not-ready']
Node [bm4-3] down on restart
Node [bm4-3] Status ['Not Ready', 'NoSchedule', 'NoExecute', 'unschedulable', 'unreachable', 'agent-not-ready', 'not-ready']
Node [bm4-3] Status ['Not Ready', 'NoSchedule', 'NoExecute', 'unschedulable', 'agent-not-ready', 'not-ready']
Node [bm4-3] Status ['Not Ready', 'NoSchedule', 'NoExecute', 'agent-not-ready', 'not-ready']
Node [bm4-3] Status ['Ready']
Node [bm4-3] back operational
Node [bm4-1] Status ['Ready', 'NoSchedule', 'unschedulable']
Node [bm4-1] Status ['Not Ready', 'NoSchedule', 'NoExecute', 'unschedulable', 'unreachable', 'agent-not-ready']
Node [bm4-1] down on restart
Node [bm4-1] Status ['Not Ready', 'NoSchedule', 'NoExecute', 'unschedulable', 'agent-not-ready', 'not-ready']
Node [bm4-1] Status ['Not Ready', 'NoSchedule', 'NoExecute', 'agent-not-ready', 'not-ready']
Node [bm4-1] Status ['Ready']
Node [bm4-1] back operational
All nodes restarted
Wait for kubernetes api [30min]...

+----+---------+-------+----------------+---------+---------+--------------+
| ID | Target  | Scope | Workflow       | Changes | Success | Duration [s] |
+----+---------+-------+----------------+---------+---------+--------------+
| 1  | ocp:bm4 | cni   | create migrate | 2       | ✓       | 2054         | 
+----+---------+-------+----------------+---------+---------+--------------+
```

[[Back]](./README.md) [[Prev]](./step5.md) [[Next]](./step7.md)