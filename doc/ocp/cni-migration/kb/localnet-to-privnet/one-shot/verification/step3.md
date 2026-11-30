# Single step migration localnet to privnet - Verification - Step 3

[[Back]](./README.md) [[Prev]](./step2.md) [[Next]](./step4.md)

```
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
| 1  | ocp:bm4 | cni   | create migrate | 2       | ✓       | 212          | 
+----+---------+-------+----------------+---------+---------+--------------+
```

[[Back]](./README.md) [[Prev]](./step2.md) [[Next]](./step4.md)