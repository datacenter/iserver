## Workflow - Step 2 - Disable cluster network operator

[[Back]](./README.md) [[Next]](./step3.md)

## Impact on virtual machines

**none**

## Output

```
# iserver set ocp cni --cluster bm6 --cidr 10.253.0.0/16 --host-prefix 24 --manifest C:\user\cilium\clife-1.19.9\ --start 2 --stop 2

OpenShift Workflow - CNI - Migration
====================================

OpenShift Cluster: bm6

Step 2: Disable cluster network operator
========================================


Disable network operator management
-----------------------------------

Patch ClusterVersion
--------------------
- name: version

~~~
apiVersion: config.openshift.io/v1
kind: ClusterVersion
metadata:
  name: version
spec:
  overrides:
  - group: apps
    kind: Deployment
    name: network-operator
    namespace: openshift-network-operator
    unmanaged: true
~~~
Continue [Y/N]? y
ClusterVersion [version] patched
Patch successful

Network Operator
----------------

+----+----------------------------+-------+------------+-----------+-----+
| ID | Deployment                 | Ready | Up-To-Date | Available | Age |
+----+----------------------------+-------+------------+-----------+-----+
| 1  | openshift-network-operator | 1/1   | 1          | 1         | 1d  | 
|    | network-operator           |       |            |           |     | 
+----+----------------------------+-------+------------+-----------+-----+

+----+-----------------------------+------------------+---------+---------+-------+-----+
| ID | Replica Set                 | Owner            | Desired | Current | Ready | Age |
+----+-----------------------------+------------------+---------+---------+-------+-----+
| 1  | openshift-network-operator  | Deployment       | 1       | 1       | 1     | 1d  | 
|    | network-operator-85f4757994 | network-operator |         |         |       |     | 
+----+-----------------------------+------------------+---------+---------+-------+-----+

+----+-----------------------------------+-------+---------+--------------------+-------+-------------+-----+------------+-----+
| ID | Pod                               | Ready | Status  | Annotation         | Node  | IP          | Net | Restart    | Age |
+----+-----------------------------------+-------+---------+--------------------+-------+-------------+-----+------------+-----+
| 1  | openshift-network-operator        | 1/1   | Running | Initialized: ✓     | bm6-3 | 10.58.51.72 | 0   | 2 (1d ago) | 1d  | 
|    | network-operator-85f4757994-9fvc5 |       |         | PodScheduled: ✓    |       |             |     |            |     | 
|    |                                   |       |         | ContainersReady: ✓ |       |             |     |            |     | 
|    |                                   |       |         | Ready: ✓           |       |             |     |            |     | 
+----+-----------------------------------+-------+---------+--------------------+-------+-------------+-----+------------+-----+

Configure deployment replicas
-----------------------------
- namespace: openshift-network-operator
- name: network-operator
- replicas: 0

~~~
apiVersion: apps/v1
kind: Deployment
metadata:
  name: network-operator
  namespace: openshift-network-operator
spec:
  replicas: 0
~~~
Continue [Y/N]? y
Patch successful

Wait for desired replica pods...

Delete Config Map
-----------------
- namespace: openshift-network-operator
- name: applied-cluster
- wait for no config map

Set Machine Config Pool Pause
-----------------------------
- name: master
- pause: True

~~~
apiVersion: machineconfiguration.openshift.io/v1
kind: MachineConfigPool
metadata:
  name: master
spec:
  paused: true
~~~
Continue [Y/N]? y
Patch successful

Set Machine Config Pool Pause
-----------------------------
- name: worker
- pause: True

~~~
apiVersion: machineconfiguration.openshift.io/v1
kind: MachineConfigPool
metadata:
  name: worker
spec:
  paused: true
~~~
Continue [Y/N]? y
Patch successful

+----+---------+-------+----------------+---------+---------+--------------+
| ID | Target  | Scope | Workflow       | Changes | Success | Duration [s] |
+----+---------+-------+----------------+---------+---------+--------------+
| 1  | ocp:bm6 | cni   | create migrate | 5       | ✓       | 18           | 
+----+---------+-------+----------------+---------+---------+--------------+
```

[[Back]](./README.md) [[Next]](./step3.md)