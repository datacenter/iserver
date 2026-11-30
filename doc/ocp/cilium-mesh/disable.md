# Cilium Cluster Mesh - Disable feature

## Workflow

- check cilium cni operator state
- check current cilium configuration if cilium mesh is configured
- delete spec.cluster.id, spec.cluster.name and spec.clustermesh
- restart cilium operators and agents
- wait for cilium resources to be back up
- delete certificate manager resources 
- delete certificate manager secret 
- deleted root CA secret 

## Requirements

None

## Configurable options

```
# iserver delete ocp cilium mesh --mode feature
  --cluster TEXT     Cluster Name
```

## Example

```
# iserver delete ocp cilium mesh --cluster bm1 --mode feature --no-confirm

OpenShift Workflow - Cilium Cluster Mesh - Disable
==================================================

OpenShift Cluster: bm1
Cilium cni found

Cluster mesh will be disabled
- spec.cluster.id deleted
- spec.cluster.name deleted
- spec.cluster
- spec.clustermesh deleted

Cilium config update
--------------------
~~~
apiVersion: cilium.io/v1alpha1
kind: CiliumConfig
metadata:
  labels:
    app.kubernetes.io/name: clife
  name: ciliumconfig
  resourceVersion: '4697600'
spec:
  clusterHealthPort: 9940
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
        kubectl.kubernetes.io/restartedAt: '2026-10-27T15:49:35.044839Z'
~~~
Deployment [cilium/cilium-operator] patched
Daemon set [cilium/cilium] patch successful

Wait for Cilium resources
-------------------------
- pod: cilium-c5z89
- pod: cilium-envoy-wnf6t
- pod: cilium-operator-c96d7b445-l2vhk
- pod: clife-controller-manager-dc588845d-n4tv8
- deployment: cilium-operator
- deployment: clife-controller-manager

Delete Certificate
------------------
- namespace: cilium
- name: clustermesh-apiserver-admin-cert
- deleted
Wait for no Certificate cilium/clustermesh-apiserver-admin-cert [timeout:60s]

Delete Certificate
------------------
- namespace: cilium
- name: clustermesh-apiserver-remote-cert
- deleted
Wait for no Certificate cilium/clustermesh-apiserver-remote-cert [timeout:60s]

Delete Certificate
------------------
- namespace: cilium
- name: clustermesh-apiserver-server-cert
- deleted
Wait for no Certificate cilium/clustermesh-apiserver-server-cert [timeout:60s]

Delete Secret
-------------
- namespace: cilium
- name: clustermesh-apiserver-admin-cert
- deleted
Wait for no Secret cilium/clustermesh-apiserver-admin-cert [timeout:60s]

Delete Secret
-------------
- namespace: cilium
- name: clustermesh-apiserver-remote-cert
- deleted
Wait for no Secret cilium/clustermesh-apiserver-remote-cert [timeout:60s]

Delete Secret
-------------
- namespace: cilium
- name: clustermesh-apiserver-server-cert
- deleted
Wait for no Secret cilium/clustermesh-apiserver-server-cert [timeout:60s]

Delete Config Map
-----------------
- namespace: cilium
- name: clustermesh-remote-users
- wait for no config map

Completed tasks
- Cluster mesh disabled
- Certificate manager resources deleted

+----+---------+-------------+----------------+---------+---------+--------------+
| ID | Target  | Scope       | Workflow       | Changes | Success | Duration [s] |
+----+---------+-------------+----------------+---------+---------+--------------+
| 1  | ocp:bm1 | cilium-mesh | delete feature | 10      | ✓       | 47           | 
+----+---------+-------------+----------------+---------+---------+--------------+
```

[[Back]](./README.md)