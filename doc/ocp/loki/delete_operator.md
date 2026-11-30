# Loki Operator - Delete Operator

[[Back]](./README.md)

## HowTo

```
# iserver delete ocp loki --cluster bm1 --mode operator
```

## Workflow

- delete operator subscription
- delete operator group
- delete namespace

## Requirements

None

## Example

```
# iserver delete ocp loki --cluster bm1 --mode operator

OpenShift Workflow - Loki Operator - Delete Operator
====================================================

OpenShift Cluster: bm1

Delete Subscription
-------------------
- subscription: openshift-operators-redhat/loki-operator
- checking cluster service version...
- csv found and will be deleted: openshift-operators-redhat/loki-operator.v6.7.0
- wait for no subscription
- check cluster service version: openshift-operators-redhat/loki-operator.v6.7.0
- wait for no csv

Delete OperatorGroup
--------------------
- namespace: openshift-operators-redhat
- name: loki-operator
- deleted
Wait for no OperatorGroup openshift-operators-redhat/loki-operator [timeout:60s]

Delete Namespace
----------------
- name: openshift-operators-redhat

Namespace [openshift-operators-redhat] resources
- no deployments
- no daemon_sets
- no replica_sets
- no pods
- no services
- no pvcs
- no jobs
Wait for no Namespace openshift-operators-redhat [timeout:60s]

Completed tasks
- Loki operator removed

+----+----------------+-------+-----------------+---------+---------+--------------+
| ID | Target         | Scope | Workflow        | Changes | Success | Duration [s] |
+----+----------------+-------+-----------------+---------+---------+--------------+
| 1  | ocp:bm1        | loki  | delete operator | 4       | ✓       | 20           | 
+----+----------------+-------+-----------------+---------+---------+--------------+
```

[[Back]](./README.md)