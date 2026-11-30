# Single step migration localnet to privnet - Verification - Step 5

[[Back]](./README.md) [[Prev]](./step4.md) [[Next]](./step6.md)

```
Step 5: Re-enable OpenShift operator management
===============================================


Delete kube API server pods
---------------------------

+----+--------------------------+-------+---------+--------------------+-------+-------------+-----+------------+-----+
| ID | Pod                      | Ready | Status  | Annotation         | Node  | IP          | Net | Restart    | Age |
+----+--------------------------+-------+---------+--------------------+-------+-------------+-----+------------+-----+
| 1  | openshift-kube-apiserver | 5/5   | Running | Initialized: ✓     | bm4-1 | 10.58.51.65 | 0   | 6 (1d ago) | 1d  | 
|    | kube-apiserver-bm4-1     |       |         | PodScheduled: ✓    |       |             |     |            |     | 
|    |                          |       |         | ContainersReady: ✓ |       |             |     |            |     | 
|    |                          |       |         | Ready: ✓           |       |             |     |            |     | 
+----+--------------------------+-------+---------+--------------------+-------+-------------+-----+------------+-----+
| 2  | openshift-kube-apiserver | 5/5   | Running | Initialized: ✓     | bm4-2 | 10.58.51.66 | 0   | 6 (1d ago) | 1d  | 
|    | kube-apiserver-bm4-2     |       |         | PodScheduled: ✓    |       |             |     |            |     | 
|    |                          |       |         | ContainersReady: ✓ |       |             |     |            |     | 
|    |                          |       |         | Ready: ✓           |       |             |     |            |     | 
+----+--------------------------+-------+---------+--------------------+-------+-------------+-----+------------+-----+
| 3  | openshift-kube-apiserver | 5/5   | Running | Initialized: ✓     | bm4-3 | 10.58.51.67 | 0   | 0          | 1d  | 
|    | kube-apiserver-bm4-3     |       |         | PodScheduled: ✓    |       |             |     |            |     | 
|    |                          |       |         | ContainersReady: ✓ |       |             |     |            |     | 
|    |                          |       |         | Ready: ✓           |       |             |     |            |     | 
+----+--------------------------+-------+---------+--------------------+-------+-------------+-----+------------+-----+

Delete
- kube-apiserver-bm4-1
- kube-apiserver-bm4-2
- kube-apiserver-bm4-3

Delete machine config deployments
---------------------------------

+----+-----------------------------------+-------+------------+-----------+-----+
| ID | Deployment                        | Ready | Up-To-Date | Available | Age |
+----+-----------------------------------+-------+------------+-----------+-----+
| 1  | openshift-machine-config-operator | 1/1   | 1          | 1         | 2d  | 
|    | machine-config-controller         |       |            |           |     | 
+----+-----------------------------------+-------+------------+-----------+-----+
| 2  | openshift-machine-config-operator | 1/1   | 1          | 1         | 3d  | 
|    | machine-config-operator           |       |            |           |     | 
+----+-----------------------------------+-------+------------+-----------+-----+

+----+--------------------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+-----+
| ID | Pod                                        | Ready | Status  | Annotation         | Node  | IP           | Net | Restart | Age |
+----+--------------------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+-----+
| 1  | openshift-machine-config-operator          | 2/2   | Running | Initialized: ✓     | bm4-1 | 10.253.2.16  | 1   | 0       | 37m | 
|    | machine-config-controller-659f6ffff4-4nljj |       |         | PodScheduled: ✓    |       |              |     |         |     | 
|    |                                            |       |         | ContainersReady: ✓ |       |              |     |         |     | 
|    |                                            |       |         | Ready: ✓           |       |              |     |         |     | 
+----+--------------------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+-----+
| 2  | openshift-machine-config-operator          | 1/1   | Running | Initialized: ✓     | bm4-2 | 10.253.0.142 | 1   | 0       | 43m | 
|    | machine-config-operator-99c6b7fc9-7lpm5    |       |         | PodScheduled: ✓    |       |              |     |         |     | 
|    |                                            |       |         | ContainersReady: ✓ |       |              |     |         |     | 
|    |                                            |       |         | Ready: ✓           |       |              |     |         |     | 
+----+--------------------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+-----+

Rollout restart

Take a nap...


Wait for deployment ready

+----+-----------------------------------+-------+------------+-----------+-----+
| ID | Deployment                        | Ready | Up-To-Date | Available | Age |
+----+-----------------------------------+-------+------------+-----------+-----+
| 1  | openshift-machine-config-operator | 1/1   | 1          | 1         | 2d  | 
|    | machine-config-controller         |       |            |           |     | 
+----+-----------------------------------+-------+------------+-----------+-----+
| 2  | openshift-machine-config-operator | 1/1   | 1          | 1         | 3d  | 
|    | machine-config-operator           |       |            |           |     | 
+----+-----------------------------------+-------+------------+-----------+-----+

+----+--------------------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+-----+
| ID | Pod                                        | Ready | Status  | Annotation         | Node  | IP           | Net | Restart | Age |
+----+--------------------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+-----+
| 1  | openshift-machine-config-operator          | 2/2   | Running | Initialized: ✓     | bm4-3 | 10.253.1.113 | 1   | 0       | 11s | 
|    | machine-config-controller-6b7b64984d-9kjdj |       |         | PodScheduled: ✓    |       |              |     |         |     | 
|    |                                            |       |         | ContainersReady: ✓ |       |              |     |         |     | 
|    |                                            |       |         | Ready: ✓           |       |              |     |         |     | 
+----+--------------------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+-----+
| 2  | openshift-machine-config-operator          | 1/1   | Running | Initialized: ✓     | bm4-3 | 10.253.1.98  | 1   | 0       | 10s | 
|    | machine-config-operator-8bbff68cb-qcmtz    |       |         | PodScheduled: ✓    |       |              |     |         |     | 
|    |                                            |       |         | ContainersReady: ✓ |       |              |     |         |     | 
|    |                                            |       |         | Ready: ✓           |       |              |     |         |     | 
+----+--------------------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+-----+

Network Operator
----------------

+----+----------------------------+-------+------------+-----------+-----+
| ID | Deployment                 | Ready | Up-To-Date | Available | Age |
+----+----------------------------+-------+------------+-----------+-----+
| 1  | openshift-network-operator | 0/0   | ---        | ---       | 3d  | 
|    | network-operator           |       |            |           |     | 
+----+----------------------------+-------+------------+-----------+-----+

Configure deployment replicas
-----------------------------
- namespace: openshift-network-operator
- name: network-operator
- replicas: 1

~~~
apiVersion: apps/v1
kind: Deployment
metadata:
  name: network-operator
  namespace: openshift-network-operator
spec:
  replicas: 1
~~~
Patch successful

Wait for desired replica pods...

+----+-----------------------------+------------------+---------+---------+-------+-----+
| ID | Replica Set                 | Owner            | Desired | Current | Ready | Age |
+----+-----------------------------+------------------+---------+---------+-------+-----+
| 1  | openshift-network-operator  | Deployment       | 1       | ---     | ---   | 3d  | 
|    | network-operator-85f4757994 | network-operator |         |         |       |     | 
+----+-----------------------------+------------------+---------+---------+-------+-----+

+----+-----------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| ID | Pod                               | Ready | Status  | Annotation         | Node  | IP          | Net | Restart | Age |
+----+-----------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| 1  | openshift-network-operator        | 0/1   | Pending | Initialized: ✓     | bm4-3 | 10.58.51.67 | 0   | 0       | 1s  | 
|    | network-operator-85f4757994-4jh56 |       |         | PodScheduled: ✓    |       |             |     |         |     | 
|    |                                   |       |         | ContainersReady: ✗ |       |             |     |         |     | 
|    |                                   |       |         | Ready: ✗           |       |             |     |         |     | 
+----+-----------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+

Enable network operator management
----------------------------------

~~~
apiVersion: config.openshift.io/v1
kind: ClusterVersion
metadata:
  name: version
spec:
  overrides: null
~~~
Patch successful

+----+---------+-------+----------------+---------+---------+--------------+
| ID | Target  | Scope | Workflow       | Changes | Success | Duration [s] |
+----+---------+-------+----------------+---------+---------+--------------+
| 1  | ocp:bm4 | cni   | create migrate | 7       | ✓       | 20           | 
+----+---------+-------+----------------+---------+---------+--------------+
```

[[Back]](./README.md) [[Prev]](./step4.md) [[Next]](./step6.md)