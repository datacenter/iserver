# NVIDIA GPU Operator - Create Operator

[[Back]](./README.md)

## Workflow

- create nvidia-gpu-operator with label openshift.io/cluster-monitoring:true
- create operator group
- create subscription with user controlled channel or defaultChannelName

## Requirements

None

## Configurable options

```
# iserver set ocp gpu --mode operator
  --cluster TEXT                  Cluster Name
  --channel TEXT                  Operator channel  [default: __default__]
  --no-confirm                    Confirmation mode
```

## Expected outcome

![OperatorCreate](../images/gpu/operator_create.png)

## Example

```
# iserver set ocp gpu --cluster bm1 --mode operator

OpenShift Workflow - GPU Operator - Create Operator
===================================================

OpenShift Cluster: bm1

Create Namespace
----------------
- name: nvidia-gpu-operator

~~~
apiVersion: v1
kind: Namespace
metadata:
  labels:
    openshift.io/cluster-monitoring: 'true'
  name: nvidia-gpu-operator
~~~
Namespace [nvidia-gpu-operator] created
Wait for namespace [timeout:60]...

Check labels
- openshift.io/cluster-monitoring:true found

Create OperatorGroup
--------------------
- namespace: nvidia-gpu-operator
- name: gpu-operator-group

~~~
apiVersion: operators.coreos.com/v1
kind: OperatorGroup
metadata:
  name: gpu-operator-group
  namespace: nvidia-gpu-operator
spec:
  targetNamespaces:
  - nvidia-gpu-operator
  upgradeStrategy: Default
~~~
OperatorGroup [nvidia-gpu-operator/gpu-operator-group] created
Wait for OperatorGroup nvidia-gpu-operator/gpu-operator-group [timeout:60s]

Create Subscription
-------------------
Subscription: nvidia-gpu-operator/gpu-operator-certified
Source: openshift-marketplace/certified-operators/gpu-operator-certified
Install plan approval: Automatic
Getting subscription and packege manifest information...
Resolving channel name...
Channel: v26.7
- CSV [gpu-operator-certified.v26.7.2]
- CSV Display name [NVIDIA GPU Operator]
- CVS Version [26.7.2]
- CSV Provider [{'name': 'NVIDIA Corporation'}]
- CSV Maturity [stable]

~~~
apiVersion: operators.coreos.com/v1alpha1
kind: Subscription
metadata:
  name: gpu-operator-certified
  namespace: nvidia-gpu-operator
spec:
  channel: v26.7
  installPlanApproval: Automatic
  name: gpu-operator-certified
  source: certified-operators
  sourceNamespace: openshift-marketplace
  startingCSV: gpu-operator-certified.v26.7.2
~~~

Subscription created

Wait for subscription install plan started [timeout:360]...
Install plan: install-fdrxn
Wait for subscription install plan ready [timeout:600]...
Install plan succeeded
Wait for deployment nvidia-gpu-operator/gpu-operator ready (optional: True, allow zero replicas: False, timeout: 600s)...

Completed tasks
- GPU Operator installed

+----+----------------+-------+-----------------+---------+---------+--------------+
| ID | Target         | Scope | Workflow        | Changes | Success | Duration [s] |
+----+----------------+-------+-----------------+---------+---------+--------------+
| 1  | ocp:bm1        | gpu   | create operator | 3       | ✓       | 25           | 
+----+----------------+-------+-----------------+---------+---------+--------------+
```

[[Back]](./README.md)