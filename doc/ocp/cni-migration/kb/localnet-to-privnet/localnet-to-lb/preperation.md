# Baseline Preparation

[[Back]](./README.md)

## OpenShift

- [lvm storage](../../../lvm/README.md)
- [cnv](../../../cnv/README.md)
- [nfs](../../../nfs/README.md)
- [cdi data import cron](../../../cnv-data-import/README.md)
- [nmstate](../../../nmstate/README.md)

```
$ oc get sc
NAME                 PROVISIONER      RECLAIMPOLICY   VOLUMEBINDINGMODE      ALLOWVOLUMEEXPANSION   AGE
lvms-vg1 (default)   topolvm.io       Delete          WaitForFirstConsumer   true                   28d
nfs-csi              nfs.csi.k8s.io   Delete          Immediate              false                  74m
```

Note: setting lvmcluster owned storageclass lvms-vg1 may required lvmcluster object edit

```
$ oc get lvmclusters.lvm.topolvm.io -n openshift-storage lvmcluster -o yaml
apiVersion: lvm.topolvm.io/v1alpha1
kind: LVMCluster
spec:
  storage:
    deviceClasses:
    - default: true
      name: vg1
```

```
$ oc get dv -A
NAMESPACE                            NAME                           PHASE             PROGRESS   RESTARTS   AGE
openshift-virtualization-os-images   centos-stream9-26b09a61b8d7    Succeeded         100.0%                91m
openshift-virtualization-os-images   fedora-3c9d3f5c2fac            Succeeded         100.0%                100m
```

[[Back]](./README.md)