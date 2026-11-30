# Cilium Cluster Mesh - Enable feature

## Workflow

- check cilium cni operator state
- check current cilium configuration
- enable cilium mesh with user provided cluster mesh id, name and node port
- restart cilium operators and agents
- wait for cilium resources to be back up

## Requirements

[Certificate manager](../cert-manager/README.md) if API server enabled

## Configurable options

```
# iserver set ocp cilium mesh --mode feature
  --cluster TEXT                  Cluster name
  --mesh-id INTEGER               Cluster mesh id
  --mesh-name TEXT                Cluster mesh name
  --api                           API server enabled
  --mesh-port INTEGER             Cluster mesh port
  --replicas INTEGER              Replicas
  --kv                            API server enabled
  --auth [cluster|legacy]         Authentication mode  [default: cluster]
  --issuer TEXT                   Issuer
  --cluster-issuer TEXT           ClusterIssuer
  --no-wait                       No-wait for cluster mesh up
  --no-confirm                    Confirmation mode
```

## Example

```
# iserver set ocp cilium mesh \
    --cluster bm1 \
    --mode feature \
    --mesh-id 1 \
    --mesh-name ocp \
    --api \
    --mesh-port 32379 \
    --issuer cilium \
    --no-confirm

OpenShift Workflow - Cilium Cluster Mesh - Enable
=================================================

OpenShift Cluster: bm1
Cilium cni found

Cluster mesh configuration
--------------------------
~~~
cluster:
  id: 1
  name: ocp
clustermesh:
  apiserver:
    kvstoremesh:
      enabled: false
    nodePort: 32379
    replicas: 1
    service: {}
    tls:
      authMode: cluster
      auto:
        certManagerIssuerRef:
          group: cert-manager.io
          kind: Issuer
          name: cilium
        certValidityDuration: 365
        enabled: true
        method: certmanager
    type: NodePort
  useAPIServer: true
~~~

Cilium config update
--------------------
~~~
apiVersion: cilium.io/v1alpha1
kind: CiliumConfig
metadata:
  labels:
    app.kubernetes.io/name: clife
  name: ciliumconfig
  resourceVersion: '4644830'
spec:
  cluster:
    id: 1
    name: ocp
  clusterHealthPort: 9940
  clustermesh:
    apiserver:
      kvstoremesh:
        enabled: false
      nodePort: 32379
      replicas: 1
      service: {}
      tls:
        authMode: cluster
        auto:
          certManagerIssuerRef:
            group: cert-manager.io
            kind: Issuer
            name: cilium
          certValidityDuration: 365
          enabled: true
          method: certmanager
      type: NodePort
    useAPIServer: true
  cni:
    binPath: /var/lib/cni/bin
    chainingMode: none
    confPath: /var/run/multus/cni/net.d
    exclusive: false
  enterprise:
    featureGate:
      approved:
      - CNIChainingMode
      - PrivateNetworks
    privateNetworks:
      enabled: true
  hubble:
    enabled: true
  ipam:
    mode: cluster-pool
    operator:
      clusterPoolIPv4MaskSize: 23
      clusterPoolIPv4PodCIDRList:
      - 10.128.0.0/14
  kubeProxyReplacement: true
  operator:
    prometheus:
      enabled: true
      serviceMonitor:
        enabled: true
    replicas: 1
  prometheus:
    enabled: true
    serviceMonitor:
      enabled: true
  securityContext:
    privileged: true
  sessionAffinity: true
  tunnelPort: 4789
~~~
CiliumConfig CRD replaced
Cilium configuration valid
Forced agent reload
Forced operator reload

Patch Deployment
----------------
- namespace: cilium
- name: cilium-operator

~~~
apiVersion: apps/v1
kind: Deployment
metadata:
  name: cilium-operator
  namespace: cilium
spec:
  template:
    metadata:
      annotations:
        kubectl.kubernetes.io/restartedAt: '2026-10-27T15:46:09.219176Z'
~~~
Deployment [cilium/cilium-operator] patched
Daemon set [cilium/cilium] patch successful
Check if configmap clustermesh-remote-users created automatically

Create ConfigMap
----------------
- namespace: cilium
- name: clustermesh-remote-users

~~~
apiVersion: v1
kind: ConfigMap
metadata:
  annotations:
    meta.helm.sh/release-name: cilium-release
    meta.helm.sh/release-namespace: cilium
  labels:
    app.kubernetes.io/managed-by: Helm
  name: clustermesh-remote-users
  namespace: cilium
~~~
ConfigMap [cilium/clustermesh-remote-users] created
Wait for ConfigMap cilium/clustermesh-remote-users [timeout:60s]

Wait for Cilium resources
-------------------------
- pod: cilium-6zhp2
- pod: cilium-envoy-wnf6t
- pod: cilium-operator-6c577475ff-v68xm
- pod: clife-controller-manager-dc588845d-n4tv8
- pod: clustermesh-apiserver-694f64db65-nrm4c
- deployment: cilium-operator
- deployment: clife-controller-manager
- deployment: clustermesh-apiserver

Completed tasks
- Cluster mesh enabled

+----+---------+-------------+----------------+---------+---------+--------------+
| ID | Target  | Scope       | Workflow       | Changes | Success | Duration [s] |
+----+---------+-------------+----------------+---------+---------+--------------+
| 1  | ocp:bm1 | cilium-mesh | create feature | 4       | ✓       | 89           | 
+----+---------+-------------+----------------+---------+---------+--------------+
```
[[Back]](./README.md)