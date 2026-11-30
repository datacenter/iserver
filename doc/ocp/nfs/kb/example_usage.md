# Example usage

[[Back]](../README.md)

>[!NOTE]
>Once nfs csi driver is installed

## StorageClass

```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: nfs-csi
provisioner: nfs.csi.k8s.io
parameters:
  server: 10.10.10.10
  share: /mnt/my_shares
reclaimPolicy: Delete
volumeBindingMode: Immediate
```

## PersistentVolumeClaim

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: kubevirt-nfs-disk
  namespace: default
spec:
  accessModes:
    - ReadWriteMany
  volumeMode: Filesystem
  resources:
    requests:
      storage: 1Gi
  storageClassName: nfs-csi
```

## Verify

```
$ oc get pvc
NAME                STATUS   VOLUME                                     CAPACITY   ACCESS MODES   STORAGECLASS   VOLUMEATTRIBUTESCLASS   AGE
kubevirt-nfs-disk   Bound    pvc-e02c9013-a7f1-472b-87ab-7d3a48289e9f   1Gi        RWX            nfs-csi        <unset>                 2m6s
```

```
user@nfs-server:~$ ls /mnt/my_shares/
pvc-e02c9013-a7f1-472b-87ab-7d3a48289e9f
```

## Logs

### Controller

```
$ oc logs -n kube-system csi-nfs-controller-674dbcff8d-kzh55 -c nfs
I1111 14:58:24.533069       1 event.go:389] 
    "Event occurred" object="default/kubevirt-nfs-disk" fieldPath="" kind="PersistentVolumeClaim" apiVersion="v1" type="Normal" reason="Provisioning" 
    message="External provisioner is provisioning volume for claim \"default/kubevirt-nfs-disk\""
I1111 14:58:24.622522       1 controller.go:1021] 
    successfully created PV pvc-e02c9013-a7f1-472b-87ab-7d3a48289e9f for PVC kubevirt-nfs-disk and csi volume name 10.10.10.10#mnt/my_shares#pvc-e02c9013-a7f1-472b-87ab-7d3a48289e9f##
I1111 14:58:24.652028       1 event.go:389] 
    "Event occurred" object="default/kubevirt-nfs-disk" fieldPath="" kind="PersistentVolumeClaim" apiVersion="v1" type="Normal" reason="ProvisioningSucceeded" 
    message="Successfully provisioned volume pvc-e02c9013-a7f1-472b-87ab-7d3a48289e9f"
```

### Node agent

```
$ oc logs -n kube-system csi-nfs-node-7gmzg -c nfs
I1111 14:58:15.701088       1 nfs.go:101] Driver: nfs.csi.k8s.io version: v4.13.6
I1111 14:58:15.701292       1 nfs.go:170] 
DRIVER INFORMATION:
-------------------
Build Date: "2026-10-23T08:52:43Z"
Compiler: gc
Driver Name: nfs.csi.k8s.io
Driver Version: v4.13.6
Git Commit: ""
Go Version: go1.26.10
Platform: linux/amd64

Streaming logs below:
I1111 14:58:15.708375       1 mount_linux.go:334] Detected umount with safe 'not mounted' behavior
I1111 14:58:15.711386       1 server.go:117] Listening for connections on address: &net.UnixAddr{Name:"//csi/csi.sock", Net:"unix"}
I1111 14:58:16.258887       1 utils.go:121] GRPC call: /csi.v1.Identity/GetPluginInfo
I1111 14:58:16.258919       1 utils.go:122] GRPC request: {}
I1111 14:58:16.260686       1 utils.go:137] GRPC response: {"name":"nfs.csi.k8s.io","vendor_version":"v4.13.6"}
I1111 14:58:16.515050       1 utils.go:121] GRPC call: /csi.v1.Identity/GetPluginInfo
I1111 14:58:16.515066       1 utils.go:122] GRPC request: {}
I1111 14:58:16.515107       1 utils.go:137] GRPC response: {"name":"nfs.csi.k8s.io","vendor_version":"v4.13.6"}
I1111 14:58:16.923303       1 utils.go:121] GRPC call: /csi.v1.Node/NodeGetInfo
I1111 14:58:16.923332       1 utils.go:122] GRPC request: {}
I1111 14:58:16.923446       1 utils.go:137] GRPC response: {"node_id":"bm1-1"}
```

[[Back]](../README.md)