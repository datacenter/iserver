## Workflow - Step 6 - Restart cluster

[[Back]](./README.md) [[Next]](./step7.md)

## Execpted impact on virtual machines

- live migration during node eviction

## Initial openshift state

```
$ oc get node
NAME    STATUS   ROLES                         AGE   VERSION
bm6-1   Ready    control-plane,master,worker   42h   v1.35.5
bm6-2   Ready    control-plane,master,worker   42h   v1.35.5
bm6-3   Ready    control-plane,master,worker   42h   v1.35.5
```

```
$ oc get mcp
NAME     CONFIG                                             UPDATED   UPDATING   DEGRADED   MACHINECOUNT   READYMACHINECOUNT   UPDATEDMACHINECOUNT   DEGRADEDMACHINECOUNT   AGE
master   rendered-master-994ae0c23acc6f98672d4689b6acccbc   False     False      False      3              0                   0                     0                      42h
worker   rendered-worker-4f39423ac26bee2b05fbb581b041343d   True      False      False      0              0                   0                     0                      42h
```

## Initial virtual machine distribution

Virtual Machine | Initial Node
--- | ---
tenant-a/alpine-a | bm6-1
tenant-a/fedora-a | bm6-3
tenant-b/alpine-b | bm6-3
tenant-b/fedora-a | bm6-2

```
$ oc get vm -A
NAMESPACE   NAME       AGE     STATUS    READY
tenant-a    alpine-a   3h46m   Running   True
tenant-a    c8kv-a     3h45m   Stopped   False
tenant-a    fedora-a   3h46m   Running   True
tenant-b    alpine-b   3h46m   Running   True
tenant-b    fedora-b   3h46m   Running   True
```

```
$ oc get pod -n tenant-a -o wide
NAME                           READY   STATUS    RESTARTS   AGE    IP             NODE    NOMINATED NODE   READINESS GATES
virt-launcher-alpine-a-qrjzj   3/3     Running   0          3h1m   10.130.0.156   bm6-1   <none>           1/1
virt-launcher-fedora-a-497xk   2/2     Running   0          3h1m   10.129.0.163   bm6-3   <none>           1/1

$ oc get pod -n tenant-b -o wide
NAME                           READY   STATUS    RESTARTS   AGE    IP             NODE    NOMINATED NODE   READINESS GATES
virt-launcher-alpine-b-jgcfv   3/3     Running   0          3h1m   10.129.0.162   bm6-3   <none>           1/1
virt-launcher-fedora-b-7zqlz   2/2     Running   0          3h1m   10.128.0.227   bm6-2   <none>           1/1
```

## Node reloads

### Initialization

As soon as mcp starts, output from iserver is

```
Node [bm6-1] Status ['Ready', 'PreferNoSchedule', 'UpdateInProgress']
Node [bm6-2] Status ['Ready', 'PreferNoSchedule', 'UpdateInProgress']
Node [bm6-3] Status ['Ready', 'PreferNoSchedule', 'UpdateInProgress']
```

And `VirtualMachineInstanceMigration` record what has happened at this stage

```
$ oc get vmim -A
NAMESPACE   NAME                             PHASE       VMI
tenant-a    kubevirt-workload-update-bhb8c   Succeeded   fedora-a
tenant-a    kubevirt-workload-update-k9xqt   Succeeded   alpine-a
tenant-a    kubevirt-workload-update-kpkz7   Succeeded   fedora-a
tenant-a    kubevirt-workload-update-sd2r7   Succeeded   alpine-a
tenant-b    kubevirt-workload-update-jcpfx   Succeeded   alpine-b
tenant-b    kubevirt-workload-update-pjzx6   Succeeded   fedora-b
tenant-b    kubevirt-workload-update-qjwhc   Succeeded   alpine-b
tenant-b    kubevirt-workload-update-txtxh   Succeeded   fedora-b
```

Taking a loog at the first migration

```json
{
    "apiVersion": "kubevirt.io/v1",
    "kind": "VirtualMachineInstanceMigration",
    "metadata": {
        "annotations": {
            "kubevirt.io/latest-observed-api-version": "v1",
            "kubevirt.io/storage-observed-api-version": "v1",
            "kubevirt.io/workloadUpdateMigration": ""
        },
        "creationTimestamp": "2026-11-20T10:00:19Z",
        "generateName": "kubevirt-workload-update-",
        "generation": 1,
        "labels": {
            "kubevirt.io/vmi-name": "fedora-a"
        },
        "name": "kubevirt-workload-update-bhb8c",
        "namespace": "tenant-a",
        "resourceVersion": "1483746",
        "uid": "50682159-8fbd-422a-a8db-b16d8d7f2e73"
    },
    "spec": {
        "vmiName": "fedora-a"
    },
    "status": {
        "migrationState": {
            "completed": true,
            "endTimestamp": "2026-11-20T10:00:26Z",
            "migrationConfiguration": {
                "allowAutoConverge": false,
                "allowPostCopy": false,
                "allowWorkloadDisruption": false,
                "bandwidthPerMigration": "0",
                "completionTimeoutPerGiB": 150,
                "nodeDrainTaintKey": "kubevirt.io/drain",
                "parallelMigrationsPerCluster": 5,
                "parallelOutboundMigrationsPerNode": 2,
                "progressTimeout": 150,
                "unsafeMigrationOverride": false,
                "utilityVolumesTimeout": 150
            },
            "migrationUid": "50682159-8fbd-422a-a8db-b16d8d7f2e73",
            "mode": "PreCopy",
            "sourceNode": "bm6-2",
            "sourcePod": "virt-launcher-fedora-a-l57q8",
            "startTimestamp": "2026-11-20T10:00:24Z",
            "targetDirectMigrationNodePorts": {
                "38995": 0,
                "39525": 49153,
                "45287": 49152
            },
            "targetNode": "bm6-3",
            "targetNodeAddress": "10.129.0.100",
            "targetNodeDomainDetected": true,
            "targetNodeDomainReadyTimestamp": "2026-11-20T10:00:26Z",
            "targetPod": "virt-launcher-fedora-a-497xk"
        },
        "phase": "Succeeded",
        "phaseTransitionTimestamps": [
            {
                "phase": "Pending",
                "phaseTransitionTimestamp": "2026-11-20T10:00:19Z"
            },
            {
                "phase": "Scheduling",
                "phaseTransitionTimestamp": "2026-11-20T10:00:21Z"
            },
            {
                "phase": "Scheduled",
                "phaseTransitionTimestamp": "2026-11-20T10:00:24Z"
            },
            {
                "phase": "PreparingTarget",
                "phaseTransitionTimestamp": "2026-11-20T10:00:24Z"
            },
            {
                "phase": "TargetReady",
                "phaseTransitionTimestamp": "2026-11-20T10:00:24Z"
            },
            {
                "phase": "Running",
                "phaseTransitionTimestamp": "2026-11-20T10:00:24Z"
            },
            {
                "phase": "Succeeded",
                "phaseTransitionTimestamp": "2026-11-20T10:00:26Z"
            }
        ],
        "synchronizationAddresses": [
            "10.129.0.99:9185"
        ]
    }
}
```

### Node bm6-2

The node selection is outside of user control. `bm6-2` was selected first

```
$ oc get node
NAME    STATUS                        ROLES                         AGE   VERSION
bm6-1   Ready                         control-plane,master,worker   42h   v1.35.5
bm6-2   NotReady,SchedulingDisabled   control-plane,master,worker   43h   v1.35.5
bm6-3   Ready                         control-plane,master,worker   43h   v1.35.5
```

State of virtual machines, `fedora-b` virtual machine evicted to `bm6-1`

```
$ oc get pod -n tenant-a -o wide
NAME                           READY   STATUS    RESTARTS   AGE    IP             NODE    NOMINATED NODE   READINESS GATES
virt-launcher-alpine-a-qrjzj   3/3     Running   0          3h8m   10.130.0.156   bm6-1   <none>           1/1
virt-launcher-fedora-a-497xk   2/2     Running   0          3h8m   10.129.0.163   bm6-3   <none>           1/1

$ oc get pod -n tenant-b -o wide
NAME                           READY   STATUS    RESTARTS   AGE     IP             NODE    NOMINATED NODE   READINESS GATES
virt-launcher-alpine-b-jgcfv   3/3     Running   0          3h8m    10.129.0.162   bm6-3   <none>           1/1
virt-launcher-fedora-b-wwm2q   2/2     Running   0          4m36s   10.253.2.152   bm6-1   <none>           1/1
```

Migration state so far

Virtual Machine | Initial Node | bm6-2 eviction
--- | --- | ---
tenant-a/alpine-a | bm6-1 | ---
tenant-a/fedora-a | bm6-3 | ---
tenant-b/alpine-b | bm6-3 | ---
tenant-b/fedora-a | bm6-2 | bm6-1

`bm6-2` update finished

```
$ oc get node
NAME    STATUS   ROLES                         AGE   VERSION
bm6-1   Ready    control-plane,master,worker   42h   v1.35.5
bm6-2   Ready    control-plane,master,worker   43h   v1.35.5
bm6-3   Ready    control-plane,master,worker   43h   v1.35.5
```

### Node bm6-3

```
$ oc get node
NAME    STATUS                     ROLES                         AGE   VERSION
bm6-1   Ready                      control-plane,master,worker   42h   v1.35.5
bm6-2   Ready                      control-plane,master,worker   43h   v1.35.5
bm6-3   Ready,SchedulingDisabled   control-plane,master,worker   43h   v1.35.5
```

Checking pod launchers, `fedora-a` and `alpine-b` evicted to `bm6-1`

```
$ oc get pod -n tenant-a -o wide
NAME                           READY   STATUS    RESTARTS   AGE     IP             NODE    NOMINATED NODE   READINESS GATES
virt-launcher-alpine-a-qrjzj   3/3     Running   0          3h14m   10.130.0.156   bm6-1   <none>           1/1
virt-launcher-fedora-a-rhc46   2/2     Running   0          51s     10.253.2.193   bm6-1   <none>           1/1

$ oc get pod -n tenant-b -o wide
NAME                           READY   STATUS    RESTARTS   AGE   IP             NODE    NOMINATED NODE   READINESS GATES
virt-launcher-alpine-b-5x8b2   3/3     Running   0          56s   10.253.2.132   bm6-1   <none>           1/1
virt-launcher-fedora-b-wwm2q   2/2     Running   0          10m   10.253.2.152   bm6-1   <none>           1/1
```

Migration state so far

Virtual Machine | Initial Node | bm6-2 eviction | bm6-3 eviction
--- | --- | --- | ---
tenant-a/alpine-a | bm6-1 | --- | ---
tenant-a/fedora-a | bm6-3 | --- | bm6-1
tenant-b/alpine-b | bm6-3 | --- | bm6-1
tenant-b/fedora-a | bm6-2 | bm6-1 | ---

### Node bm6-1

Finally node-1 where all vms where moved....

```
$ oc get pod -n tenant-a -o wide
NAME                           READY   STATUS    RESTARTS   AGE   IP             NODE    NOMINATED NODE   READINESS GATES
virt-launcher-alpine-a-jd24x   3/3     Running   0          49s   10.253.1.25    bm6-2   <none>           1/1
virt-launcher-fedora-a-xkpd9   2/2     Running   0          50s   10.253.1.216   bm6-2   <none>           1/1

$ oc get pod -n tenant-b -o wide
NAME                           READY   STATUS    RESTARTS   AGE   IP             NODE    NOMINATED NODE   READINESS GATES
virt-launcher-alpine-b-x4g9v   3/3     Running   0          28s   10.253.0.195   bm6-3   <none>           1/1
virt-launcher-fedora-b-tt4tn   2/2     Running   0          34s   10.253.0.110   bm6-3   <none>           1/1
```

Final distribution

Virtual Machine | Initial Node | bm6-2 eviction | bm6-3 eviction | bm6-1 eviction | Total migrations
--- | --- | --- | --- | --- | ---
tenant-a/alpine-a | bm6-1 | --- | --- | bm6-2 | 1
tenant-a/fedora-a | bm6-3 | --- | bm6-1 | bm6-2 | 2
tenant-b/alpine-b | bm6-3 | --- | bm6-1 | bm6-3 | 2
tenant-b/fedora-a | bm6-2 | bm6-1 | --- | bm6-3 | 2

Eviction activity. 7 evictions in total

```
$ oc get vmim -A
NAMESPACE   NAME                             PHASE       VMI
tenant-a    kubevirt-evacuation-fq26j        Succeeded   fedora-a
tenant-a    kubevirt-evacuation-kfq7s        Succeeded   fedora-a
tenant-a    kubevirt-evacuation-t2mdr        Succeeded   alpine-a
tenant-b    kubevirt-evacuation-6rbv7        Succeeded   fedora-b
tenant-b    kubevirt-evacuation-7jtkl        Succeeded   fedora-b
tenant-b    kubevirt-evacuation-w84b9        Succeeded   alpine-b
tenant-b    kubevirt-evacuation-zr98b        Succeeded   alpine-b
```

Looking closer at one of the evictions

```json
{
    "apiVersion": "kubevirt.io/v1",
    "kind": "VirtualMachineInstanceMigration",
    "metadata": {
        "annotations": {
            "kubevirt.io/evacuationMigration": "bm6-3",
            "kubevirt.io/latest-observed-api-version": "v1",
            "kubevirt.io/storage-observed-api-version": "v1"
        },
        "creationTimestamp": "2026-11-20T13:14:04Z",
        "generateName": "kubevirt-evacuation-",
        "generation": 1,
        "labels": {
            "kubevirt.io/vmi-name": "fedora-a"
        },
        "name": "kubevirt-evacuation-fq26j",
        "namespace": "tenant-a",
        "resourceVersion": "1639194",
        "uid": "50513fe1-6513-4418-993e-d1e8ae769898"
    },
    "spec": {
        "vmiName": "fedora-a"
    },
    "status": {
        "migrationState": {
            "completed": true,
            "endTimestamp": "2026-11-20T13:14:10Z",
            "migrationConfiguration": {
                "allowAutoConverge": false,
                "allowPostCopy": false,
                "allowWorkloadDisruption": false,
                "bandwidthPerMigration": "0",
                "completionTimeoutPerGiB": 150,
                "network": "live-migration-net",
                "nodeDrainTaintKey": "kubevirt.io/drain",
                "parallelMigrationsPerCluster": 5,
                "parallelOutboundMigrationsPerNode": 2,
                "progressTimeout": 150,
                "unsafeMigrationOverride": false,
                "utilityVolumesTimeout": 150
            },
            "migrationUid": "50513fe1-6513-4418-993e-d1e8ae769898",
            "mode": "PreCopy",
            "sourceNode": "bm6-3",
            "sourcePod": "virt-launcher-fedora-a-497xk",
            "startTimestamp": "2026-11-20T13:14:09Z",
            "targetDirectMigrationNodePorts": {
                "37579": 49152,
                "40707": 49153,
                "46715": 0
            },
            "targetNode": "bm6-1",
            "targetNodeAddress": "172.31.164.2",
            "targetNodeDomainDetected": true,
            "targetNodeDomainReadyTimestamp": "2026-11-20T13:14:10Z",
            "targetPod": "virt-launcher-fedora-a-rhc46"
        },
        "phase": "Succeeded",
        "phaseTransitionTimestamps": [
            {
                "phase": "Pending",
                "phaseTransitionTimestamp": "2026-11-20T13:14:04Z"
            },
            {
                "phase": "Scheduling",
                "phaseTransitionTimestamp": "2026-11-20T13:14:04Z"
            },
            {
                "phase": "Scheduled",
                "phaseTransitionTimestamp": "2026-11-20T13:14:09Z"
            },
            {
                "phase": "PreparingTarget",
                "phaseTransitionTimestamp": "2026-11-20T13:14:09Z"
            },
            {
                "phase": "TargetReady",
                "phaseTransitionTimestamp": "2026-11-20T13:14:09Z"
            },
            {
                "phase": "Running",
                "phaseTransitionTimestamp": "2026-11-20T13:14:09Z"
            },
            {
                "phase": "Succeeded",
                "phaseTransitionTimestamp": "2026-11-20T13:14:10Z"
            }
        ],
        "synchronizationAddresses": [
            "172.31.164.4:9185"
        ]
    }
}
```

## Output

```
# iserver set ocp cni --cluster bm6 --cidr 10.253.0.0/16 --host-prefix 24 --manifest C:\user\cilium\clife-1.19.9\ --start 6 --stop 6

OpenShift Workflow - CNI - Migration
====================================

OpenShift Cluster: bm6

Step 6: Restart cluster
=======================


+----+-------+-------+-------+--------+------+-----+-----+--------+-------------------+-----+
| ID | Node  | Ready | Taint | Memory | Disk | PID | MCP | Role   | IP                | Age |
+----+-------+-------+-------+--------+------+-----+-----+--------+-------------------+-----+
| 1  | bm6-1 | ✓     | ---   | ✓      | ✓    | ✓   | ✓   | Master | 10.58.51.70 (int) | 1d  | 
|    |       |       |       |        |      |     |     | Worker |                   |     | 
+----+-------+-------+-------+--------+------+-----+-----+--------+-------------------+-----+
| 2  | bm6-2 | ✓     | ---   | ✓      | ✓    | ✓   | ✓   | Master | 10.58.51.71 (int) | 1d  | 
|    |       |       |       |        |      |     |     | Worker |                   |     | 
+----+-------+-------+-------+--------+------+-----+-----+--------+-------------------+-----+
| 3  | bm6-3 | ✓     | ---   | ✓      | ✓    | ✓   | ✓   | Master | 10.58.51.72 (int) | 1d  | 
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
Node [bm6-1] Status ['Ready', 'PreferNoSchedule', 'UpdateInProgress']
Node [bm6-2] Status ['Ready', 'PreferNoSchedule', 'UpdateInProgress']
Node [bm6-3] Status ['Ready', 'PreferNoSchedule', 'UpdateInProgress']
Node [bm6-2] Status ['Ready']
Node [bm6-2] Status ['Ready', 'NoSchedule', 'unschedulable']
Node [bm6-2] Status ['Not Ready', 'NoSchedule', 'NoExecute', 'unschedulable', 'unreachable', 'agent-not-ready']
Node [bm6-2] down on restart
Node [bm6-2] Status ['Not Ready', 'NoSchedule', 'NoExecute', 'unschedulable', 'unreachable', 'agent-not-ready', 'not-ready']
Node [bm6-2] Status ['Not Ready', 'NoSchedule', 'NoExecute', 'unschedulable', 'agent-not-ready', 'not-ready']
Node [bm6-2] Status ['Ready', 'NoSchedule', 'NoExecute', 'agent-not-ready', 'not-ready']
Node [bm6-2] Status ['Ready', 'NoSchedule', 'agent-not-ready']
Node [bm6-3] Status ['Ready', 'NoSchedule', 'unschedulable']
Node [bm6-2] Status ['Ready']
Node [bm6-2] back operational
Node [bm6-3] Status ['Not Ready', 'NoSchedule', 'NoExecute', 'unschedulable', 'unreachable', 'agent-not-ready']
Node [bm6-3] down on restart
Node [bm6-3] Status ['Not Ready', 'NoSchedule', 'NoExecute', 'unschedulable', 'unreachable', 'agent-not-ready', 'not-ready']
Node [bm6-3] Status ['Not Ready', 'NoSchedule', 'NoExecute', 'unschedulable', 'agent-not-ready', 'not-ready']
Node [bm6-3] Status ['Not Ready', 'NoSchedule', 'NoExecute', 'agent-not-ready', 'not-ready']
Node [bm6-3] Status ['Ready']
Node [bm6-3] back operational
Node [bm6-1] Status ['Ready', 'NoSchedule', 'unschedulable']
Node [bm6-1] Status ['Not Ready', 'NoSchedule', 'NoExecute', 'unschedulable', 'unreachable', 'agent-not-ready']
Node [bm6-1] down on restart
Node [bm6-1] Status ['Not Ready', 'NoSchedule', 'NoExecute', 'unschedulable', 'agent-not-ready', 'not-ready']
Node [bm6-1] Status ['Not Ready', 'NoSchedule', 'NoExecute', 'agent-not-ready', 'not-ready']
Node [bm6-1] Status ['Ready']
Node [bm6-1] back operational
All nodes restarted
Wait for kubernetes api [30min]...

+----+---------+-------+----------------+---------+---------+--------------+
| ID | Target  | Scope | Workflow       | Changes | Success | Duration [s] |
+----+---------+-------+----------------+---------+---------+--------------+
| 1  | ocp:bm6 | cni   | create migrate | 2       | ✓       | 2054         | 
+----+---------+-------+----------------+---------+---------+--------------+
```

[[Back]](./README.md) [[Next]](./step7.md)