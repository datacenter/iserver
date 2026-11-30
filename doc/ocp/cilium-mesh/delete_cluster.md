# Cilium Cluster Mesh - Delete cluster

## Workflow

- check cilium cni operator state
- check current cilium configuration if cilium mesh is enabled
- check if selected cluster is configured 
- delete if needed
- restart cilium operators and agents
- wait for cilium resources to be back up

## Requirements

None

## Configurable options

```
# iserver delete ocp cilium mesh --mode cluster
  --cluster TEXT            Cluster Name
  --mesh-name TEXT          Cluster mesh name
  --mesh-ip TEXT            Cluster mesh ip
  --no-confirm              Confirmation mode
```

## Example

```
# iserver delete ocp cilium mesh --cluster bm1 --mode cluster --mesh-name inb1

OpenShift Workflow - Cilium Cluster Mesh - Delete cluster
=========================================================

OpenShift Cluster: bm1
Cilium cni found

Cluster mesh enabled

Cluster to be deleted

~~~
ips:
- 10.10.10.100
name: inb1
port: 32380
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
  resourceVersion: '4640611'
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
Continue [Y/N]? y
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
        kubectl.kubernetes.io/restartedAt: '2026-10-27T14:02:58.255282Z'
~~~
Deployment [cilium/cilium-operator] patched
Daemon set [cilium/cilium] patch successful

Wait for Cilium resources
-------------------------
- pod: cilium-envoy-wnf6t
- pod: cilium-hm8hr
- pod: cilium-operator-6c7c4cd4f4-5g7g6
- pod: clife-controller-manager-dc588845d-n4tv8
- pod: clustermesh-apiserver-694f64db65-x6psd
- deployment: cilium-operator
- deployment: clife-controller-manager
- deployment: clustermesh-apiserver

Completed tasks
- Cluster mesh deleted

+----+---------+-------------+----------------+---------+---------+--------------+
| ID | Target  | Scope       | Workflow       | Changes | Success | Duration [s] |
+----+---------+-------------+----------------+---------+---------+--------------+
| 1  | ocp:bm1 | cilium-mesh | delete cluster | 3       | ✓       | 61           | 
+----+---------+-------------+----------------+---------+---------+--------------+
```

[[Back]](./README.md)