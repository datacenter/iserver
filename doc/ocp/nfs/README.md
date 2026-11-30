# NFS CSI

[[Back]](../Operations.md)

![Logo](../images/nfs/logo.png)

NFS CSI driver for kubernetes allows Kubernetes to access NFS server. The driver requires an existing and already configured NFSv3 or NFSv4 server. It supports dynamic provisioning of `PersistentVolume` via `PersistentVolumeClaim` by creating a new sub directory under the NFS server. Official [page](https://github.com/kubernetes-csi/csi-driver-nfs/blob/master/README.md)

## Knowledge Base

- [setup nfs server on ubuntu](./kb/nfs_server_ubuntu.md)
- [example usage](./kb/example_usage.md)

create rwx storage for vm
vm migrate

## Commands

Command | Intent | Details
--- | --- | ---
iserver get ocp nfs | check the nfs csi driver state | [Link](./get.md)
iserver set ocp nfs --mode feature | install nfs csi driver | [Link](./enable.md)
iserver set ocp nfs --mode sc | create storage class | [Link](./create_sc.md)
iserver set ocp task | in task way | [Link](./create_task.md)
iserver delete ocp nfs --mode feature | uninstall nfs csi driver | [Link](./delete_feature.md)
iserver delete ocp nfs --mode sc | delete storage class | [Link](./delete_sc.md)
iserver delete ocp task | in task way | [Link](./delete_task.md)

[[Back]](../Operations.md)