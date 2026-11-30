# NVIDIA GPU Operator - Create Policy

[[Back]](./README.md)

## Workflow

Create cluster policy based on 
- filename defined with --filename option with expected ClusterPolicy CRD in yaml format
- default `ClusterPolicy` from GPU operator subscription channel 

## Requirements

GPU Operator must be [created](./create_operator).

## Configurable options

```
# iserver set ocp gpu --mode policy
  --cluster TEXT                  Cluster Name
  --filename TEXT                 NVIDIA Cluster Policy (optional with filename)
  --no-confirm                    Confirmation mode
```

>[!NOTE]
>Task supports extra `overwrite` parameter that contains specific policy settings to be applied on top of either default policy or the provided filename. 

```json
[
    {
        "gpu": {
            "policy": {
                "overwrite": {
                    "cdi": {
                        "enabled": false
                    },
                    "mig": {
                        "strategy": "none"
                    }
                }
            }
        }
    }
]
```

## Expected outcome

![PolicyCreate](../images/gpu/policy_create.png)

## Example

```
# iserver set ocp gpu --cluster bm1 --mode policy

OpenShift Workflow - GPU Operator - Create NVIDIA Cluster Policy
================================================================

OpenShift Cluster: bm1

Create NVIDIA Cluster Policy
----------------------------

~~~
apiVersion: nvidia.com/v1
kind: ClusterPolicy
metadata:
  name: gpu-cluster-policy
spec:
  ccManager:
    enabled: true
  cdi:
    enabled: false
    nriPluginEnabled: false
  daemonsets:
    rollingUpdate:
      maxUnavailable: '1'
    updateStrategy: RollingUpdate
  dcgm:
    enabled: true
  dcgmExporter:
    config:
      name: ''
    enabled: true
    serviceMonitor:
      enabled: true
  devicePlugin:
    config:
      default: ''
      name: ''
    enabled: true
    mps:
      root: /run/nvidia/mps
  driver:
    certConfig:
      name: ''
    enabled: true
    kernelModuleConfig:
      name: ''
    kernelModuleType: open
    licensingConfig:
      nlsEnabled: true
      secretName: ''
    repoConfig:
      configMapName: ''
    upgradePolicy:
      autoUpgrade: true
      drain:
        deleteEmptyDir: false
        enable: false
        force: false
        timeoutSeconds: 300
      maxParallelUpgrades: 1
      maxUnavailable: 25%
      podDeletion:
        deleteEmptyDir: false
        force: false
        timeoutSeconds: 300
      waitForCompletion:
        timeoutSeconds: 0
    useNvidiaDriverCRD: false
    virtualTopology:
      config: ''
  gdrcopy:
    enabled: false
  gds:
    enabled: false
  gfd:
    enabled: true
  kataSandboxDevicePlugin:
    enabled: true
  mig:
    strategy: none
  migManager:
    enabled: true
  nodeStatusExporter:
    enabled: true
  operator:
    use_ocp_driver_toolkit: true
  sandboxDevicePlugin:
    enabled: true
  sandboxWorkloads:
    defaultWorkload: container
    enabled: false
    mode: kubevirt
  toolkit:
    enabled: true
  validator:
    plugin:
      env: []
  vfioManager:
    enabled: true
  vgpuDeviceManager:
    enabled: true
  vgpuManager:
    enabled: false
~~~

Cluster policy created

Wait for cluster policy [timeout:60]...
Sleep for 30s...
Wait for cluster policy ready [timeout:180]...

Completed tasks
- NVIDIA Cluster Policy created

+----+----------------+-------+---------------+---------+---------+--------------+
| ID | Target         | Scope | Workflow      | Changes | Success | Duration [s] |
+----+----------------+-------+---------------+---------+---------+--------------+
| 1  | ocp:bm1        | gpu   | create policy | 1       | ✓       | 261          | 
+----+----------------+-------+---------------+---------+---------+--------------+
```

[[Back]](./README.md)