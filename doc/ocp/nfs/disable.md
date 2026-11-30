# NFS CSI - Disable feature

[[Back]](./README.md)

## Workflow

- uninstall helm


## Requirements

None

## Configurable options

```
# iserver delete ocp nfs --mode feature
  --cluster TEXT  Cluster name
  --version TEXT  Helm chart version
```

## Example

```
# iserver delete ocp ocp nfs --cluster bm1 --mode feature

OpenShift Workflow - CSI NFS Driver - Uninstall
===============================================

OpenShift Cluster: bm1
Uninstall helm csi-driver-nfs
Helm release uninstalled
Wait for no Deployment kube-system/csi-nfs-controller [timeout:180s]
Wait for no DaemonSet kube-system/csi-nfs-node [timeout:180s]
Wait for no ReplicaSet kube-system/csi-nfs-controller-674dbcff8d [timeout:180s]
Wait for no Pod kube-system/csi-nfs-controller-674dbcff8d-j9nvb [timeout:180s]
csi nfs resources gone

Completed tasks
- csi nfs uninstalled

+----+---------+-------+----------------+---------+---------+--------------+
| ID | Target  | Scope | Workflow       | Changes | Success | Duration [s] |
+----+---------+-------+----------------+---------+---------+--------------+
| 1  | ocp:bm1 | nfs   | delete feature | 10      | ✓       | 44           | 
+----+---------+-------+----------------+---------+---------+--------------+
```

[[Back]](./README.md)