## Workflow - Step 5 - Re-enable OpenShift operator management

[[Back]](./README.md) [[Next]](./step6.md)

## Impact on virtual machines

**none**

## Output

```
# iserver set ocp cni --cluster bm6 --cidr 10.253.0.0/16 --host-prefix 24 --manifest C:\user\cilium\clife-1.19.9\ --start 5 --stop 5

OpenShift Workflow - CNI - Migration
====================================

OpenShift Cluster: bm6

Step 5: Re-enable OpenShift operator management
===============================================


Delete kube API server pods
---------------------------

+----+--------------------------+-------+---------+--------------------+-------+-------------+-----+---------+--------+
| ID | Pod                      | Ready | Status  | Annotation         | Node  | IP          | Net | Restart | Age    |
+----+--------------------------+-------+---------+--------------------+-------+-------------+-----+---------+--------+
| 1  | openshift-kube-apiserver | 5/5   | Running | Initialized: ✓     | bm6-1 | 10.58.51.70 | 0   | 0       | 19h46m | 
|    | kube-apiserver-bm6-1     |       |         | PodScheduled: ✓    |       |             |     |         |        | 
|    |                          |       |         | ContainersReady: ✓ |       |             |     |         |        | 
|    |                          |       |         | Ready: ✓           |       |             |     |         |        | 
+----+--------------------------+-------+---------+--------------------+-------+-------------+-----+---------+--------+
| 2  | openshift-kube-apiserver | 5/5   | Running | Initialized: ✓     | bm6-2 | 10.58.51.71 | 0   | 0       | 19h43m | 
|    | kube-apiserver-bm6-2     |       |         | PodScheduled: ✓    |       |             |     |         |        | 
|    |                          |       |         | ContainersReady: ✓ |       |             |     |         |        | 
|    |                          |       |         | Ready: ✓           |       |             |     |         |        | 
+----+--------------------------+-------+---------+--------------------+-------+-------------+-----+---------+--------+
| 3  | openshift-kube-apiserver | 5/5   | Running | Initialized: ✓     | bm6-3 | 10.58.51.72 | 0   | 0       | 19h40m | 
|    | kube-apiserver-bm6-3     |       |         | PodScheduled: ✓    |       |             |     |         |        | 
|    |                          |       |         | ContainersReady: ✓ |       |             |     |         |        | 
|    |                          |       |         | Ready: ✓           |       |             |     |         |        | 
+----+--------------------------+-------+---------+--------------------+-------+-------------+-----+---------+--------+

Delete
- kube-apiserver-bm6-1
- kube-apiserver-bm6-2
- kube-apiserver-bm6-3

Delete machine config deployments
---------------------------------

+----+-----------------------------------+-------+------------+-----------+-----+
| ID | Deployment                        | Ready | Up-To-Date | Available | Age |
+----+-----------------------------------+-------+------------+-----------+-----+
| 1  | openshift-machine-config-operator | 1/1   | 1          | 1         | 1d  | 
|    | machine-config-controller         |       |            |           |     | 
+----+-----------------------------------+-------+------------+-----------+-----+
| 2  | openshift-machine-config-operator | 1/1   | 1          | 1         | 1d  | 
|    | machine-config-operator           |       |            |           |     | 
+----+-----------------------------------+-------+------------+-----------+-----+

+----+--------------------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| ID | Pod                                        | Ready | Status  | Annotation         | Node  | IP          | Net | Restart | Age |
+----+--------------------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| 1  | openshift-machine-config-operator          | 2/2   | Running | Initialized: ✓     | bm6-2 | 10.128.0.56 | 1   | 0       | 1d  | 
|    | machine-config-controller-659f6ffff4-qvnbv |       |         | PodScheduled: ✓    |       |             |     |         |     | 
|    |                                            |       |         | ContainersReady: ✓ |       |             |     |         |     | 
|    |                                            |       |         | Ready: ✓           |       |             |     |         |     | 
+----+--------------------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| 2  | openshift-machine-config-operator          | 1/1   | Running | Initialized: ✓     | bm6-2 | 10.128.0.37 | 1   | 0       | 1d  | 
|    | machine-config-operator-99c6b7fc9-h8np8    |       |         | PodScheduled: ✓    |       |             |     |         |     | 
|    |                                            |       |         | ContainersReady: ✓ |       |             |     |         |     | 
|    |                                            |       |         | Ready: ✓           |       |             |     |         |     | 
+----+--------------------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+

Rollout restart
- openshift-machine-config-operator/machine-config-controller
- openshift-machine-config-operator/machine-config-operator

Take a nap...


Wait for deployment ready
- openshift-machine-config-operator/machine-config-controller
- openshift-machine-config-operator/machine-config-operator

+----+-----------------------------------+-------+------------+-----------+-----+
| ID | Deployment                        | Ready | Up-To-Date | Available | Age |
+----+-----------------------------------+-------+------------+-----------+-----+
| 1  | openshift-machine-config-operator | 1/1   | 1          | 1         | 1d  | 
|    | machine-config-controller         |       |            |           |     | 
+----+-----------------------------------+-------+------------+-----------+-----+
| 2  | openshift-machine-config-operator | 1/1   | 1          | 1         | 1d  | 
|    | machine-config-operator           |       |            |           |     | 
+----+-----------------------------------+-------+------------+-----------+-----+

+----+--------------------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+-----+
| ID | Pod                                        | Ready | Status  | Annotation         | Node  | IP           | Net | Restart | Age |
+----+--------------------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+-----+
| 1  | openshift-machine-config-operator          | 2/2   | Running | Initialized: ✓     | bm6-1 | 10.130.0.165 | 1   | 0       | 10s | 
|    | machine-config-controller-7768449cf5-5xcnt |       |         | PodScheduled: ✓    |       |              |     |         |     | 
|    |                                            |       |         | ContainersReady: ✓ |       |              |     |         |     | 
|    |                                            |       |         | Ready: ✓           |       |              |     |         |     | 
+----+--------------------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+-----+
| 2  | openshift-machine-config-operator          | 1/1   | Running | Initialized: ✓     | bm6-1 | 10.130.0.166 | 1   | 0       | 9s  | 
|    | machine-config-operator-7bb6bf689f-9wpqg   |       |         | PodScheduled: ✓    |       |              |     |         |     | 
|    |                                            |       |         | ContainersReady: ✓ |       |              |     |         |     | 
|    |                                            |       |         | Ready: ✓           |       |              |     |         |     | 
+----+--------------------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+-----+

Network Operator
----------------

+----+----------------------------+-------+------------+-----------+-----+
| ID | Deployment                 | Ready | Up-To-Date | Available | Age |
+----+----------------------------+-------+------------+-----------+-----+
| 1  | openshift-network-operator | 0/0   | ---        | ---       | 1d  | 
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
Continue [Y/N]? y
Patch successful

Wait for desired replica pods...

+----+-----------------------------+------------------+---------+---------+-------+-----+
| ID | Replica Set                 | Owner            | Desired | Current | Ready | Age |
+----+-----------------------------+------------------+---------+---------+-------+-----+
| 1  | openshift-network-operator  | Deployment       | 1       | ---     | ---   | 1d  | 
|    | network-operator-85f4757994 | network-operator |         |         |       |     | 
+----+-----------------------------+------------------+---------+---------+-------+-----+

+----+-----------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| ID | Pod                               | Ready | Status  | Annotation         | Node  | IP          | Net | Restart | Age |
+----+-----------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| 1  | openshift-network-operator        | 0/1   | Pending | Initialized: ✓     | bm6-3 | 10.58.51.72 | 0   | 0       | -1s | 
|    | network-operator-85f4757994-wmbzb |       |         | PodScheduled: ✓    |       |             |     |         |     | 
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
Continue [Y/N]? y
Patch successful

+----+---------+-------+----------------+---------+---------+--------------+
| ID | Target  | Scope | Workflow       | Changes | Success | Duration [s] |
+----+---------+-------+----------------+---------+---------+--------------+
| 1  | ocp:bm6 | cni   | create migrate | 7       | ✓       | 24           | 
+----+---------+-------+----------------+---------+---------+--------------+
```

[[Back]](./README.md) [[Next]](./step6.md)