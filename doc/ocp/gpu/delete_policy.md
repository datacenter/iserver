# NVIDIA GPU Operator - Delete Policy

[[Back]](./README.md)

## Workflow

Delete cluster policy object.

## Requirements

Monitoring dashboard must not exist.

## Configurable options

```
# iserver set ocp gpu --mode policy
  --cluster TEXT                  Cluster Name
```

## Example

```
# iserver delete ocp gpu --cluster bm1 --mode policy

OpenShift Workflow - GPU Operator - Delete NVIDIA Cluster Policy
================================================================

OpenShift Cluster: bm1

Delete Cluster Policy
---------------------
- name: gpu-cluster-policy
- wait for no cluster policy
- wait for no daemon set nvidia-gpu-operator/gpu-feature-discovery
- wait for no daemon set nvidia-gpu-operator/nvidia-container-toolkit-daemonset
- wait for no daemon set nvidia-gpu-operator/nvidia-dcgm
- wait for no daemon set nvidia-gpu-operator/nvidia-dcgm-exporter
- wait for no daemon set nvidia-gpu-operator/nvidia-device-plugin-daemonset
- wait for no daemon set nvidia-gpu-operator/nvidia-device-plugin-mps-control-daemon
- wait for no daemon set nvidia-gpu-operator/nvidia-driver-daemonset-9.8.20261023-0
- wait for no daemon set nvidia-gpu-operator/nvidia-mig-manager
- wait for no daemon set nvidia-gpu-operator/nvidia-node-status-exporter
- wait for no daemon set nvidia-gpu-operator/nvidia-operator-validator

Completed tasks
- NVIDIA Cluster Policy deleted

+----+----------------+-------+---------------+---------+---------+--------------+
| ID | Target         | Scope | Workflow      | Changes | Success | Duration [s] |
+----+----------------+-------+---------------+---------+---------+--------------+
| 1  | ocp:bm1        | gpu   | delete policy | 1       | ✓       | 17           | 
+----+----------------+-------+---------------+---------+---------+--------------+
```

[[Back]](./README.md)