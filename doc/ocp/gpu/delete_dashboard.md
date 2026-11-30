# NVIDIA GPU Operator - Delete monitoring dashboard

[[Back]](./README.md)

## Workflow

Delete GPU monitoring dashboard that is stored in Config Map object.

## Requirements

None

## Configurable options

```
# iserver delete ocp gpu --mode dashboard
  --cluster TEXT                  Cluster Name
```

## Example

```
# iserver delete ocp gpu --cluster bm1 --mode dashboard

OpenShift Workflow - GPU Operator - Delete DCGM Dashboard
=========================================================

OpenShift Cluster: bm1

Delete Config Map
-----------------
- namespace: openshift-config-managed
- name: nvidia-dcgm-exporter-dashboard
- wait for no config map

Completed tasks
- GPU Monitoring Dashboard deleted

+----+----------------+-------+------------------+---------+---------+--------------+
| ID | Target         | Scope | Workflow         | Changes | Success | Duration [s] |
+----+----------------+-------+------------------+---------+---------+--------------+
| 1  | ocp:bm1        | gpu   | delete dashboard | 1       | ✓       | 2            | 
+----+----------------+-------+------------------+---------+---------+--------------+
```

[[Back]](./README.md)