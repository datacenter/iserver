# Cilium Cluster Mesh - Create cluster

## Workflow

- check cilium cni operator state
- check current cilium configuration if cilium mesh is enabled
- patch clusters with new cluster definition
- update cilium configuration
- restart cilium operators and agents
- wait for cilium resources to be back up
- wait for new cluster to be ready

## Requirements

None

## Configurable options

```
# iserver set ocp cilium mesh --mode cluster
  --cluster TEXT            Cluster Name
  --mesh-name TEXT          Cluster mesh name
  --mesh-ip TEXT            Cluster mesh ip
  --mesh-port INTEGER       Cluster mesh port
  --no-wait                 No-wait for cluster mesh up
  --no-confirm              Confirmation mode
```

## Example

```
# iserver set ocp cilium mesh --cluster bm1 --mode cluster --mesh-ip 10.10.10.100 --mesh-port 32380 --mesh-name inb --no-confirm

OpenShift Workflow - Cilium Cluster Mesh - Add cluster
======================================================

OpenShift Cluster: bm1
Cilium cni found

Cluster mesh enabled


Cilium config update
--------------------
~~~
apiVersion: cilium.io/v1alpha1
kind: CiliumConfig
metadata:
  labels:
    app.kubernetes.io/name: clife
  name: ciliumconfig
  resourceVersion: '4637867'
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
    config:
      clusters:
      - ips:
        - 10.10.10.100
        name: inb1
        port: 32380
      enabled: true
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
        kubectl.kubernetes.io/restartedAt: '2026-10-27T14:00:20.451437Z'
~~~
Deployment [cilium/cilium-operator] patched
Daemon set [cilium/cilium] patch successful

Wait for Cilium resources
-------------------------
- pod: cilium-envoy-wnf6t
- pod: cilium-operator-6c78bdf945-mlpqr
- pod: cilium-q6nw6
- pod: clife-controller-manager-dc588845d-n4tv8
- pod: clustermesh-apiserver-694f64db65-x6psd
- deployment: cilium-operator
- deployment: clife-controller-manager
- deployment: clustermesh-apiserver

Wait for cluster [inb1] connected...

+----+--------------+------------+--------------+--------------+---------+--------------+------+-------------+-------+
| ID | Cluster Name | Cluster ID | Cluster IP   | Cluster Port | Summary | Cilium Agent | Node | Node IP     | Ready |
+----+--------------+------------+--------------+--------------+---------+--------------+------+-------------+-------+
| 1  | inb1         | 2          | 10.10.10.100 | 32380        | 1/1     | cilium-q6nw6 | bm1  | 20.20.20.20 | ✓     | 
+----+--------------+------------+--------------+--------------+---------+--------------+------+-------------+-------+

Completed tasks
- Cluster mesh added

+----+---------+-------------+----------------+---------+---------+--------------+
| ID | Target  | Scope       | Workflow       | Changes | Success | Duration [s] |
+----+---------+-------------+----------------+---------+---------+--------------+
| 1  | ocp:bm1 | cilium-mesh | create cluster | 3       | ✓       | 47           | 
+----+---------+-------------+----------------+---------+---------+--------------+
```

[[Back]](./README.md)