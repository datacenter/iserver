## Workflow - Step 3 - Change default cni

[[Back]](./README.md) [[Next]](./step4.md)

## Impact on virtual machines

**none**

## Output

```
# iserver set ocp cni --cluster bm6 --cidr 10.253.0.0/16 --host-prefix 24 --manifest C:\user\cilium\clife-1.19.9\ --start 3 --stop 3

OpenShift Workflow - CNI - Migration
====================================

OpenShift Cluster: bm6

Step 3: Change default CNI
==========================


Set Cluster Network Type
------------------------
- type: Cilium
- cidr: 10.253.0.0/16
- host prefix: 24

~~~
apiVersion: config.openshift.io/v1
kind: Network
metadata:
  name: cluster
spec:
  clusterNetwork:
  - cidr: 10.253.0.0/16
    hostPrefix: 24
  networkType: Cilium
status: null
~~~
Patch successful

Patch Network
-------------
- name: cluster

~~~
apiVersion: operator.openshift.io/v1
kind: Network
metadata:
  name: cluster
spec:
  clusterNetwork:
  - cidr: 10.253.0.0/16
    hostPrefix: 24
  defaultNetwork:
    type: Cilium
  deployKubeProxy: false
status: null
~~~
Network [cluster] patched

+----+---------+-------+----------------+---------+---------+--------------+
| ID | Target  | Scope | Workflow       | Changes | Success | Duration [s] |
+----+---------+-------+----------------+---------+---------+--------------+
| 1  | ocp:bm6 | cni   | create migrate | 2       | ✓       | 2            | 
+----+---------+-------+----------------+---------+---------+--------------+
```

[[Back]](./README.md) [[Next]](./step4.md)