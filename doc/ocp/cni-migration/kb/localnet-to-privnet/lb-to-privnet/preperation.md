# Migrate from Linux bridge to Cilium privnet - Test Environment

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

```
$ oc get dv -A
NAMESPACE                            NAME                           PHASE             PROGRESS   RESTARTS   AGE
openshift-virtualization-os-images   centos-stream9-26b09a61b8d7    Succeeded         100.0%                91m
openshift-virtualization-os-images   fedora-3c9d3f5c2fac            Succeeded         100.0%                100m
```

```
$ oc get vm -A
No resources found
```

## Cilium

```
$ cilium status -n cilium
    /¯¯\
 /¯¯\__/¯¯\    Cilium:             OK
 \__/¯¯\__/    Operator:           OK
 /¯¯\__/¯¯\    Envoy DaemonSet:    OK
 \__/¯¯\__/    Hubble Relay:       disabled
    \__/       ClusterMesh:        disabled

DaemonSet              cilium                   Desired: 3, Ready: 3/3, Available: 3/3
DaemonSet              cilium-envoy             Desired: 3, Ready: 3/3, Available: 3/3
Deployment             cilium-operator          Desired: 2, Ready: 2/2, Available: 2/2
Containers:            cilium                   Running: 3
                       cilium-envoy             Running: 3
                       cilium-operator          Running: 2
                       clustermesh-apiserver    
                       hubble-relay             
Cluster Pods:          124/124 managed by Cilium
Helm chart version:    
Image versions         cilium             ...v1.19.9-cee.1...
                       cilium-envoy       ...v1.19.9-cee.1...
                       cilium-operator    ...v1.19.9-cee.1...
```

Changes (patch)

```yaml
spec:
  kubeProxyReplacement: true
  cni:
    chainingMode: none
  enterprise:
    featureGate:
      approved:
      - PrivateNetworks
      - PrivateNetworkLocalAccess
    privateNetworks:
      enabled: true
      mode: local-access
      networkAttachmentDefinitions:
        enabled: true
```

```
oc rollout restart deployment cilium-operator -n cilium
oc rollout restart daemonset cilium -n cilium
```

Expect to get new crds installed e.g.,
- ClusterwidePrivateNetwork
- PrivateNetworkEndpointSlice
- PrivateNetworkExternalEndpoint
- PrivateNetworkNodeAttachment

[[Back]](./README.md)