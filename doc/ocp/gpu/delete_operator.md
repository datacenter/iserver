# NVIDIA GPU Operator - Delete Operator

[[Back]](./README.md)

## Workflow

- delete GPU operator subscription
- delete operator group
- delete namespace

## Requirements

Monitoring dashboard and cluster policy must not exist.

## Configurable options

```
# iserver delete ocp gpu --mode operator
  --cluster TEXT                  Cluster Name
```

## Example

```
# iserver delete ocp gpu --cluster bm1 --mode operator

OpenShift Workflow - GPU Operator - Delete Operator
===================================================

OpenShift Cluster: bm1
No nvidia cluster policy found

Delete Subscription
-------------------
- subscription: nvidia-gpu-operator/gpu-operator-certified
- checking cluster service version...
- csv found and will be deleted: nvidia-gpu-operator/gpu-operator-certified.v26.7.2
- wait for no subscription
- check cluster service version: nvidia-gpu-operator/gpu-operator-certified.v26.7.2
- wait for no csv
Wait for no Deployment nvidia-gpu-operator/gpu-operator [timeout:180s]

Delete OperatorGroup
--------------------
- namespace: nvidia-gpu-operator
- name: gpu-operator-group
- deleted
Wait for no OperatorGroup nvidia-gpu-operator/gpu-operator-group [timeout:60s]

Delete Namespace
----------------
- name: nvidia-gpu-operator

Namespace [nvidia-gpu-operator] resources
- no deployments
- no daemon_sets
- no replica_sets
- no pods
- no services
- no pvcs
- no jobs
Wait for no Namespace nvidia-gpu-operator [timeout:60s]

Completed tasks
- GPU Operator removed

+----+----------------+-------+-----------------+---------+---------+--------------+
| ID | Target         | Scope | Workflow        | Changes | Success | Duration [s] |
+----+----------------+-------+-----------------+---------+---------+--------------+
| 1  | ocp:bm1        | gpu   | delete operator | 4       | ✓       | 23           | 
+----+----------------+-------+-----------------+---------+---------+--------------+
```

[[Back]](./README.md)