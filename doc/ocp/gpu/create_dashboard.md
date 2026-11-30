# NVIDIA GPU Operator - Create monitoring dashboard

[[Back]](./README.md)

## Workflow

Create dashboard based on pre-defined and non-configurable source: https://github.com/NVIDIA/dcgm-exporter/raw/main/grafana/dcgm-exporter-dashboard.json

## Requirements

GPU Operator must be [created](./create_operator) and policy [configured](./create_policy.md).

## Configurable options

```
# iserver set ocp gpu --mode dashboard
  --cluster TEXT                  Cluster Name
  --no-confirm                    Confirmation mode
```

## Expected outcome

![DashboardCreate](../images/gpu/dashboard_create.png)

## Example

```
# iserver set ocp gpu --cluster bm1 --mode dashboard

OpenShift Workflow - GPU Operator - Create DCGM Dashboard
=========================================================

OpenShift Cluster: bm1

Monitoring dashboard source: https://github.com/NVIDIA/dcgm-exporter/raw/main/grafana/dcgm-exporter-dashboard.json

Dashboard content downloaded from url: https://github.com/NVIDIA/dcgm-exporter/raw/main/grafana/dcgm-exporter-dashboard.json
ConfigMap admin label: console.openshift.io/dashboard=true
Config map create with dashboard content: openshift-config-managed/nvidia-dcgm-exporter-dashboard

Completed tasks
- GPU Monitoring Dashboard created

+----+----------------+-------+------------------+---------+---------+--------------+
| ID | Target         | Scope | Workflow         | Changes | Success | Duration [s] |
+----+----------------+-------+------------------+---------+---------+--------------+
| 1  | ocp:bm1        | gpu   | create dashboard | 1       | ✓       | 7            | 
+----+----------------+-------+------------------+---------+---------+--------------+
```

[[Back]](./README.md)