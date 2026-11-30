# NFS CSI - Delete storage class

[[Back]](./README.md)

## Workflow

- delete storage class if not used by pv/pvc

## Requirements

None

## Configurable options

```
# iserver delete ocp nfs --mode sc
  --cluster TEXT  Cluster name
  --name TEXT          Storage class name
```

## Example

```
# iserver delete ocp nfs --cluster bm1 --mode sc --name nfs-csi

OpenShift Workflow - CSI NFS Driver - Delete Storage Class
==========================================================

OpenShift Cluster: bm1

Delete Storage Class
--------------------
- name: nfs-csi
- no pv/pvc found
- wait for no storage class

Completed tasks
- storage class deleted

+----+---------+-------+-----------+---------+---------+--------------+
| ID | Target  | Scope | Workflow  | Changes | Success | Duration [s] |
+----+---------+-------+-----------+---------+---------+--------------+
| 1  | ocp:bm1 | nfs   | delete sc | 11      | ✓       | 10           | 
+----+---------+-------+-----------+---------+---------+--------------+
```

[[Back]](./README.md)