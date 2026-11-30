# Single step migration localnet to privnet - Verification - Step 2

[[Back]](./README.md) [[Prev]](./step1.md) [[Next]](./step3.md)

```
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
ClusterVersion [version] patched
Patch successful

Network Operator
----------------

+----+----------------------------+-------+------------+-----------+-----+
| ID | Deployment                 | Ready | Up-To-Date | Available | Age |
+----+----------------------------+-------+------------+-----------+-----+
| 1  | openshift-network-operator | 1/1   | 1          | 1         | 2d  | 
|    | network-operator           |       |            |           |     | 
+----+----------------------------+-------+------------+-----------+-----+

+----+-----------------------------+------------------+---------+---------+-------+-----+
| ID | Replica Set                 | Owner            | Desired | Current | Ready | Age |
+----+-----------------------------+------------------+---------+---------+-------+-----+
| 1  | openshift-network-operator  | Deployment       | 1       | 1       | 1     | 2d  | 
|    | network-operator-85f4757994 | network-operator |         |         |       |     | 
+----+-----------------------------+------------------+---------+---------+-------+-----+

+----+-----------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| ID | Pod                               | Ready | Status  | Annotation         | Node  | IP          | Net | Restart | Age |
+----+-----------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| 1  | openshift-network-operator        | 1/1   | Running | Initialized: ✓     | bm4-1 | 10.58.51.65 | 0   | 0       | 1d  | 
|    | network-operator-85f4757994-xkdvk |       |         | PodScheduled: ✓    |       |             |     |         |     | 
|    |                                   |       |         | ContainersReady: ✓ |       |             |     |         |     | 
|    |                                   |       |         | Ready: ✓           |       |             |     |         |     | 
+----+-----------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+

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
Patch successful

+----+---------+-------+----------------+---------+---------+--------------+
| ID | Target  | Scope | Workflow       | Changes | Success | Duration [s] |
+----+---------+-------+----------------+---------+---------+--------------+
| 1  | ocp:bm4 | cni   | create migrate | 5       | ✓       | 377          | 
+----+---------+-------+----------------+---------+---------+--------------+
```

[[Back]](./README.md) [[Prev]](./step1.md) [[Next]](./step3.md)