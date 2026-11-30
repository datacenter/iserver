## Workflow - Step 1 - Checks

[[Back]](./README.md) [[Next]](./step2.md)

## Impact on virtual machines

**none**

## Output

```
# iserver set ocp cni --cluster bm6 --cidr 10.253.0.0/16 --host-prefix 24 --manifest C:\user\cilium\clife-1.19.9\ --start 1 --stop 1

OpenShift Workflow - CNI - Migration
====================================

OpenShift Cluster: bm6

Pre: Check cluster cni
======================


OpenShift Network
-----------------
- Name            : cluster
- Network Type    : OVNKubernetes
- Cluster Network : 10.128.0.0/14
- Host Prefix     : 23
- Service Network : 172.30.0.0/16

Checking cilium registry settings
Registry ... not found in pull secret
Get registry access token
Access token created
~~~
{
    "token_id": "...",
    "access_token": "...",
    "expires_in": 7776000,
    "scope": "applied-permissions/user",
    "token_type": "Bearer",
    "description": "bm6",
    "username": "akaliwod"
}
~~~

Replace Secret
--------------
- namespace: openshift-config
- name: pull-secret

~~~
apiVersion: v1
data:
  .dockerconfigjson: ...
kind: Secret
metadata:
  name: pull-secret
  namespace: openshift-config
type: kubernetes.io/dockerconfigjson
~~~
Secret [openshift-config/pull-secret] replaced
Wait for mcp update [10min]...
Wait for mcp ready [30min]...
Pull secret updated and change propagated to kubelets on cluster nodes

Step 1: Check cluster state and input parameters
================================================

Target cluster network does not overlap with ovn cluster network
Upstream interface of OVS switch: bond0.800

Collect Cluster Operators
-------------------------
- authentication [True]
- baremetal [True]
- cloud-controller-manager [True]
- cloud-credential [True]
- cluster-autoscaler [True]
- config-operator [True]
- console [True]
- control-plane-machine-set [True]
- csi-snapshot-controller [True]
- dns [True]
- etcd [True]
- image-registry [True]
- ingress [True]
- insights [True]
- kube-apiserver [True]
- kube-controller-manager [True]
- kube-scheduler [True]
- kube-storage-version-migrator [True]
- machine-api [True]
- machine-approver [True]
- machine-config [True]
- marketplace [True]
- monitoring [True]
- network [True]
- node-tuning [True]
- olm [True]
- openshift-apiserver [True]
- openshift-controller-manager [True]
- openshift-samples [True]
- operator-lifecycle-manager [True]
- operator-lifecycle-manager-catalog [True]
- operator-lifecycle-manager-packageserver [True]
- service-ca [True]
- storage [True]

+----+---------+-------+----------------+---------+---------+--------------+
| ID | Target  | Scope | Workflow       | Changes | Success | Duration [s] |
+----+---------+-------+----------------+---------+---------+--------------+
| 1  | ocp:bm6 | cni   | create migrate | 1       | ✓       | 73           | 
+----+---------+-------+----------------+---------+---------+--------------+
```

[[Back]](./README.md) [[Next]](./step2.md)