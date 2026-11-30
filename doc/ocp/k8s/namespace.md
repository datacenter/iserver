# Namespace

[[Back]](./README.md)

## Task

```json
[
    {
        "k8s": {
            "namespace": {
                "name": "aaa",
                "ignore-kubemacppool": true
            }
        }
    }
]
```

## Outcome

```yaml
apiVersion: v1
kind: Namespace
metadata:
  labels:
    mutatevirtualmachines.kubemacpool.io: ignore
  name: aaa
```

## Create workflow

```
Kubernetes Workflow - Namespace - Create
========================================

OpenShift Cluster: bm2

Create Namespace
----------------
- name: aaa

~~~
apiVersion: v1
kind: Namespace
metadata:
  labels:
    mutatevirtualmachines.kubemacpool.io: ignore
  name: aaa
~~~
Namespace [aaa] created
Wait for namespace [timeout:60]...

Check labels
- mutatevirtualmachines.kubemacpool.io:ignore found

Completed tasks
- namespace created

+----+---------+-------+------------------+---------+---------+--------------+
| ID | Target  | Scope | Workflow         | Changes | Success | Duration [s] |
+----+---------+-------+------------------+---------+---------+--------------+
| 1  | ocp:bm2 | k8s   | create namespace | 1       | ✓       | 4            | 
+----+---------+-------+------------------+---------+---------+--------------+
```

## Delete workflow

```
Kubernetes Workflow - Namespace - Delete
========================================

OpenShift Cluster: bm2

Delete Namespace
----------------
- name: aaa

Namespace [aaa] resources
- no deployments
- no daemon_sets
- no replica_sets
- no pods
- no services
- no pvcs
- no jobs
Wait for no Namespace aaa [timeout:60s]

Completed tasks
- namespace deleted

+----+---------+-------+------------------+---------+---------+--------------+
| ID | Target  | Scope | Workflow         | Changes | Success | Duration [s] |
+----+---------+-------+------------------+---------+---------+--------------+
| 1  | ocp:bm2 | k8s   | delete namespace | 1       | ✓       | 15           | 
+----+---------+-------+------------------+---------+---------+--------------+
```

[[Back]](./README.md)