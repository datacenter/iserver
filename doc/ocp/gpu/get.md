# NVIDIA GPU Operator - Get Information

[[Back]](./README.md)

## Workflow

Check and show to the user information about
- gpu operator
- cluster policy
- monitoring dashboard

## Example

```
# iserver get ocp gpu --cluster bm1

OpenShift Workflow - GPU Operator - Get Information
===================================================

OpenShift Cluster: bm1

Operator
--------
- subscription: nvidia-gpu-operator/gpu-operator-certified
- channel: v26.7
- csv: gpu-operator-certified.v26.7.2


NVIDIA Cluster Policy
---------------------
- Namespace             : nvidia-gpu-operator
- Name                  : gpu-cluster-policy
- State                 : ready
- Daemon Sets           : 9/9
- DCGM                  : ✓
- DCGM Exporter         : ✓
- DCGM Service Monitor  : ✓
- Device Plugin         : ✓
- Driver                : ✓
- GDR Copy              : ✗
- GDS                   : ✗
- GFD                   : ✓
- Mig Strategy          : none
- Mig Manager           : ✓
- Node Status Exporter  : ✓
- Sandbox Device Plugin : ✓
- Toolkit               : ✓
- VFID Manager          : ✓
- vGPU Device Manager   : ✓
- vGPU Manager          : ✗


+----+-----------------------------------------+-----------+-----------+
| ID | Daemon Set                              | Scheduled | Available |
+----+-----------------------------------------+-----------+-----------+
| 1  | gpu-feature-discovery                   | 1/1       | 1/1       | 
| 2  | nvidia-container-toolkit-daemonset      | 1/1       | 1/1       | 
| 3  | nvidia-dcgm                             | 1/1       | 1/1       | 
| 4  | nvidia-dcgm-exporter                    | 1/1       | 1/1       | 
| 5  | nvidia-device-plugin-daemonset          | 1/1       | 1/1       | 
| 6  | nvidia-device-plugin-mps-control-daemon | 0/0       | 0/0       | 
| 7  | nvidia-driver-daemonset-9.8.20261023-0  | 1/1       | 1/1       | 
| 8  | nvidia-mig-manager                      | 1/1       | 1/1       | 
| 9  | nvidia-node-status-exporter             | 1/1       | 1/1       | 
| 10 | nvidia-operator-validator               | 1/1       | 1/1       | 
+----+-----------------------------------------+-----------+-----------+

~~~
Tue Nov 10 13:25:43 2026       
+-----------------------------------------------------------------------------------------+
| NVIDIA-SMI 595.91.07              Driver Version: 595.91.07      CUDA Version: 13.2     |
+-----------------------------------------+------------------------+----------------------+
| GPU  Name                 Persistence-M | Bus-Id          Disp.A | Volatile Uncorr. ECC |
| Fan  Temp   Perf          Pwr:Usage/Cap |           Memory-Usage | GPU-Util  Compute M. |
|                                         |                        |               MIG M. |
|=========================================+========================+======================|
|   0  NVIDIA A100-PCIE-40GB          On  |   00000000:C1:00.0 Off |                    0 |
| N/A   40C    P0             41W /  250W |       0MiB /  40960MiB |      0%      Default |
|                                         |                        |             Disabled |
+-----------------------------------------+------------------------+----------------------+

+-----------------------------------------------------------------------------------------+
| Processes:                                                                              |
|  GPU   GI   CI              PID   Type   Process name                        GPU Memory |
|        ID   ID                                                               Usage      |
|=========================================================================================|
|  No running processes found                                                             |
+-----------------------------------------------------------------------------------------+
~~~

Monitoring Dashboard
--------------------
- config map: openshift-config-managed/nvidia-dcgm-exporter-dashboard
- dcgm: ready
- dcgm exporter: ready
- service monitors: 3/3

+----+-----------------------------+--------------------+-----------------------------+-------------------------------------------------------+-------------+
| ID | Service Monitor             | Owner              | Endpoint                    | POD                                                   | Prom Target |
+----+-----------------------------+--------------------+-----------------------------+-------------------------------------------------------+-------------+
| 1  | nvidia-gpu-operator         | ClusterPolicy      | nvidia-gpu-operator         | nvidia-gpu-operator/gpu-operator-68dc6897c-4mjcg      | ✓           | 
|    | gpu-operator                | gpu-cluster-policy | gpu-operator                |                                                       |             | 
+----+-----------------------------+--------------------+-----------------------------+-------------------------------------------------------+-------------+
| 2  | nvidia-gpu-operator         | ClusterPolicy      | nvidia-gpu-operator         | nvidia-gpu-operator/nvidia-dcgm-exporter-2rmhr        | ✓           | 
|    | nvidia-dcgm-exporter        | gpu-cluster-policy | nvidia-dcgm-exporter        |                                                       |             | 
+----+-----------------------------+--------------------+-----------------------------+-------------------------------------------------------+-------------+
| 3  | nvidia-gpu-operator         | ClusterPolicy      | nvidia-gpu-operator         | nvidia-gpu-operator/nvidia-node-status-exporter-nxhp7 | ✓           | 
|    | nvidia-node-status-exporter | gpu-cluster-policy | nvidia-node-status-exporter |                                                       |             | 
+----+-----------------------------+--------------------+-----------------------------+-------------------------------------------------------+-------------+
```

[[Back]](./README.md)