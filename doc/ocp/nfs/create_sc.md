# NFS CSI - Create storage class

[[Back]](./README.md)

## Workflow

- create storage class
- test by creating `PersistentVolumeClaim` if `test` set
- set to default if `default` set

## Requirements

None

## Configurable options

```
# iserver set ocp nfs --mode sc
  --cluster TEXT  Cluster name
  --name TEXT          Storage class name
  --server TEXT        nfs server
  --share TEXT         nfs share
  --test               create test pvc
  --default            set sc as default
```

## Example

```
# iserver set ocp nfs --cluster bm1 --mode sc --name nfs-csi --server 10.10.10.10 --share /mnt/share --test

OpenShift Workflow - CSI NFS Driver - Create Storage Class
==========================================================

OpenShift Cluster: bm1

Create StorageClass
-------------------
- name: nfs-csi

~~~
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: nfs-csi
parameters:
  server: 10.10.10.10
  share: /mnt/my_shares
  mountPermissions: "0777"
provisioner: nfs.csi.k8s.io
reclaimPolicy: Delete
volumeBindingMode: Immediate
~~~
StorageClass [nfs-csi] created
Wait for StorageClass nfs-csi [timeout:180s]

Create Persistent Volume Claim
------------------------------
- namespace: default
- name: 786fe81e4c14
- volume mode: Filesystem
- storage class: nfs-csi
- requests [1Gi] limits [1Gi]

~~~
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: 786fe81e4c14
  namespace: default
spec:
  accessModes:
  - ReadWriteMany
  resources:
    limits:
      storage: 1Gi
    requests:
      storage: 1Gi
  storageClassName: nfs-csi
  volumeMode: Filesystem
~~~

Persistent volume claim created

Wait for pvc...
Wait for pvc pending or bound...

Delete Persistent Volume Claim
------------------------------
- namespace: default
- name: 786fe81e4c14
- wait for no pvc

Completed tasks
- storage class created

+----+---------+-------+-----------+---------+---------+--------------+
| ID | Target  | Scope | Workflow  | Changes | Success | Duration [s] |
+----+---------+-------+-----------+---------+---------+--------------+
| 1  | ocp:bm1 | nfs   | create sc | 13      | ✓       | 11           | 
+----+---------+-------+-----------+---------+---------+--------------+
```

[[Back]](./README.md)