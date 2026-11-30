## Workflow - Step 4 - Deploy Cilium

[[Back]](./README.md) [[Next]](./step5.md)

## Impact on virtual machines

**none**

## Output

```
# iserver set ocp cni --cluster bm6 --cidr 10.253.0.0/16 --host-prefix 24 --manifest C:\user\cilium\clife-1.19.9\ --start 4 --stop 4

OpenShift Workflow - CNI - Migration
====================================

OpenShift Cluster: bm6

Step 4: Deploy Cilium
=====================


Cilium Manifests Fixup
----------------------

~~~
apiVersion: cilium.io/v1alpha1
kind: CiliumConfig
metadata:
  labels:
    app.kubernetes.io/name: clife
  name: ciliumconfig
spec:
  cluster:
    name: default
  clusterHealthPort: 9940
  cni:
    binPath: /var/lib/cni/bin
    chainingMode: portmap
    confPath: /var/run/multus/cni/net.d
    exclusive: false
  devices: br-ex,bond0.800
  enterprise:
    featureGate:
      approved:
      - CNIChainingMode
  hubble:
    enabled: true
  ipam:
    mode: cluster-pool
    operator:
      clusterPoolIPv4MaskSize: 24
      clusterPoolIPv4PodCIDRList:
      - 10.253.0.0/16
  k8sServiceHost: "api-int.bm6.ocp.domain.com"
  k8sServicePort: 6443
  kubeProxyReplacement: "true"
  operator:
    prometheus:
      enabled: true
      serviceMonitor:
        enabled: true
  prometheus:
    enabled: true
    serviceMonitor:
      enabled: true
  securityContext:
    privileged: true
  tunnelPort: 4789
~~~

~~~
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app.kubernetes.io/managed-by: kustomize
    app.kubernetes.io/name: clife
    control-plane: controller-manager
  name: clife-controller-manager
  namespace: cilium
spec:
  replicas: 1
  selector:
    matchLabels:
      control-plane: controller-manager
  strategy:
    type: Recreate
  template:
    metadata:
      annotations:
        kubectl.kubernetes.io/default-container: manager
      labels:
        control-plane: controller-manager
    spec:
      affinity:
        nodeAffinity:
          requiredDuringSchedulingIgnoredDuringExecution:
            nodeSelectorTerms:
            - matchExpressions:
              - key: kubernetes.io/arch
                operator: In
                values:
                - amd64
                - arm64
              - key: kubernetes.io/os
                operator: In
                values:
                - linux
      containers:
      - args:
        - --health-probe-bind-address=:49081
        - --metrics-bind-address=:18443
        - --leader-elect
        command:
        - /clife-manager
        env:
        - name: NAMESPACE
          valueFrom:
            fieldRef:
              fieldPath: metadata.namespace
        - name: DEVELOPMENT_MODE
          value: 'false'
        - name: KUBERNETES_SERVICE_HOST
          value: "api-int.bm6.ocp.domain.com"
        - name: KUBERNETES_SERVICE_PORT
          value: "6443"
        image: ...
        livenessProbe:
          httpGet:
            path: /healthz
            port: 49081
          initialDelaySeconds: 15
          periodSeconds: 20
        name: manager
        ports:
        - containerPort: 49081
          name: probe
          protocol: TCP
        - containerPort: 18443
          name: metrics
          protocol: TCP
        readinessProbe:
          httpGet:
            path: /readyz
            port: 49081
          initialDelaySeconds: 5
          periodSeconds: 10
        resources:
          limits:
            cpu: 1000m
            memory: 768Mi
          requests:
            cpu: 100m
            memory: 768Mi
        securityContext:
          allowPrivilegeEscalation: false
          capabilities:
            drop:
            - ALL
      hostNetwork: true
      imagePullSecrets:
      - name: cilium-registry-creds
      securityContext:
        runAsNonRoot: true
        seccompProfile:
          type: RuntimeDefault
      serviceAccountName: clife-controller-manager
      terminationGracePeriodSeconds: 10
      tolerations:
      - operator: Exists
~~~
Continue [Y/N]? y

Apply manifests
---------------
- CustomResourceDefinition:ciliumconfigs.cilium.io
- CustomResourceDefinition:registrycredentials.isovalent.com
- Namespace:cilium
- ServiceAccount:clife-controller-manager
- OperatorGroup:clife
- Role:clife-leader-election-role
- Role:clife-prometheus-k8s
- RoleBinding:clife-leader-election-rolebinding
- RoleBinding:clife-prometheus-k8s
- ClusterRole:clife-ciliumconfig-admin-role
- ClusterRole:clife-ciliumconfig-editor-role
- ClusterRole:clife-ciliumconfig-viewer-role
- ClusterRole:clife-manager-role
- ClusterRole:clife-metrics-auth-role
- ClusterRole:clife-metrics-reader
- ClusterRoleBinding:clife-manager-rolebinding
- ClusterRoleBinding:clife-metrics-auth-rolebinding
- ServiceMonitor:clife-controller-manager-metrics-monitor
- NetworkPolicy:dns-default-all-egress
- Service:clife-metrics
- Subscription:clife
- CiliumConfig:ciliumconfig
- Deployment:clife-controller-manager

Multus Update
-------------

Replace ConfigMap
-----------------
- namespace: openshift-multus
- name: multus-daemon-config

~~~
apiVersion: v1
data:
  daemon-config.json: |-
    {
        "cniVersion": "0.3.1",
        "chrootDir": "/hostroot",
        "logToStderr": true,
        "logLevel": "verbose",
        "binDir": "/var/lib/cni/bin",
        "perNodeCertificate": {
            "enabled": true,
            "bootstrapKubeconfig": "/var/lib/kubelet/kubeconfig",
            "certDir": "/etc/cni/multus/certs",
            "certDuration": "24h"
        },
        "cniConfigDir": "/host/etc/cni/net.d",
        "multusConfigFile": "auto",
        "multusAutoconfigDir": "/host/run/multus/cni/net.d",
        "namespaceIsolation": true,
        "globalNamespaces": "default,openshift-multus,openshift-sriov-network-operator,openshift-cnv",
        "readinessindicatorfile": "/host/run/multus/cni/net.d/05-cilium.conflist",
        "daemonSocketDir": "/run/multus/socket",
        "socketDir": "/host/run/multus/socket",
        "auxiliaryCNIChainName": "vendor-cni-chain"
    }
kind: ConfigMap
metadata:
  labels:
    app: multus
    tier: node
  name: multus-daemon-config
  namespace: openshift-multus
  ownerReferences:
  - apiVersion: operator.openshift.io/v1
    blockOwnerDeletion: true
    controller: true
    kind: Network
    name: cluster
    uid: 7644204e-2369-4c90-b1d9-6ae9513df2c9
  resourceVersion: '5551'
~~~
Continue [Y/N]? y
ConfigMap [openshift-multus/multus-daemon-config] replaced

Wait for Cilium resources
-------------------------
Wait for deployment cilium/clife-controller-manager ready (optional: False, allow zero replicas: False, timeout: 600s)...
Wait for deployment cilium/cilium-operator ready (optional: False, allow zero replicas: False, timeout: 600s)...
Wait for daemonset cilium/cilium ready (optional: False, timeout: 600s)...
Wait for daemonset cilium/cilium-envoy ready (optional: False, timeout: 600s)...
Subscription cilium ready

+----+--------------------------+-------+------------+-----------+-----+
| ID | Deployment               | Ready | Up-To-Date | Available | Age |
+----+--------------------------+-------+------------+-----------+-----+
| 1  | cilium                   | 2/2   | 2          | 2         | 6m  | 
|    | cilium-operator          |       |            |           |     | 
+----+--------------------------+-------+------------+-----------+-----+
| 2  | cilium                   | 1/1   | 1          | 1         | 7m  | 
|    | clife-controller-manager |       |            |           |     | 
+----+--------------------------+-------+------------+-----------+-----+

+----+-------------------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| ID | Pod                                       | Ready | Status  | Annotation         | Node  | IP          | Net | Restart | Age |
+----+-------------------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| 1  | cilium                                    | 1/1   | Running | Initialized: ✓     | bm6-3 | 10.58.51.72 | 0   | 0       | 6m  | 
|    | cilium-envoy-2zvxk                        |       |         | PodScheduled: ✓    |       |             |     |         |     | 
|    |                                           |       |         | ContainersReady: ✓ |       |             |     |         |     | 
|    |                                           |       |         | Ready: ✓           |       |             |     |         |     | 
+----+-------------------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| 2  | cilium                                    | 1/1   | Running | Initialized: ✓     | bm6-2 | 10.58.51.71 | 0   | 0       | 6m  | 
|    | cilium-envoy-582fb                        |       |         | PodScheduled: ✓    |       |             |     |         |     | 
|    |                                           |       |         | ContainersReady: ✓ |       |             |     |         |     | 
|    |                                           |       |         | Ready: ✓           |       |             |     |         |     | 
+----+-------------------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| 3  | cilium                                    | 1/1   | Running | Initialized: ✓     | bm6-1 | 10.58.51.70 | 0   | 0       | 6m  | 
|    | cilium-envoy-c242m                        |       |         | PodScheduled: ✓    |       |             |     |         |     | 
|    |                                           |       |         | ContainersReady: ✓ |       |             |     |         |     | 
|    |                                           |       |         | Ready: ✓           |       |             |     |         |     | 
+----+-------------------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| 4  | cilium                                    | 1/1   | Running | Initialized: ✓     | bm6-1 | 10.58.51.70 | 0   | 0       | 6m  | 
|    | cilium-hdlkd                              |       |         | PodScheduled: ✓    |       |             |     |         |     | 
|    |                                           |       |         | ContainersReady: ✓ |       |             |     |         |     | 
|    |                                           |       |         | Ready: ✓           |       |             |     |         |     | 
+----+-------------------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| 5  | cilium                                    | 1/1   | Running | Initialized: ✓     | bm6-3 | 10.58.51.72 | 0   | 0       | 6m  | 
|    | cilium-jlz8r                              |       |         | PodScheduled: ✓    |       |             |     |         |     | 
|    |                                           |       |         | ContainersReady: ✓ |       |             |     |         |     | 
|    |                                           |       |         | Ready: ✓           |       |             |     |         |     | 
+----+-------------------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| 6  | cilium                                    | 1/1   | Running | Initialized: ✓     | bm6-1 | 10.58.51.70 | 0   | 0       | 6m  | 
|    | cilium-operator-7b8d8bcbf4-2jn25          |       |         | PodScheduled: ✓    |       |             |     |         |     | 
|    |                                           |       |         | ContainersReady: ✓ |       |             |     |         |     | 
|    |                                           |       |         | Ready: ✓           |       |             |     |         |     | 
+----+-------------------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| 7  | cilium                                    | 1/1   | Running | Initialized: ✓     | bm6-3 | 10.58.51.72 | 0   | 0       | 6m  | 
|    | cilium-operator-7b8d8bcbf4-shbfd          |       |         | PodScheduled: ✓    |       |             |     |         |     | 
|    |                                           |       |         | ContainersReady: ✓ |       |             |     |         |     | 
|    |                                           |       |         | Ready: ✓           |       |             |     |         |     | 
+----+-------------------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| 8  | cilium                                    | 1/1   | Running | Initialized: ✓     | bm6-2 | 10.58.51.71 | 0   | 0       | 6m  | 
|    | cilium-r2l6z                              |       |         | PodScheduled: ✓    |       |             |     |         |     | 
|    |                                           |       |         | ContainersReady: ✓ |       |             |     |         |     | 
|    |                                           |       |         | Ready: ✓           |       |             |     |         |     | 
+----+-------------------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| 9  | cilium                                    | 1/1   | Running | Initialized: ✓     | bm6-1 | 10.58.51.70 | 0   | 0       | 7m  | 
|    | clife-controller-manager-668bb86dfd-vs2lv |       |         | PodScheduled: ✓    |       |             |     |         |     | 
|    |                                           |       |         | ContainersReady: ✓ |       |             |     |         |     | 
|    |                                           |       |         | Ready: ✓           |       |             |     |         |     | 
+----+-------------------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+

+----+---------+-------+----------------+---------+---------+--------------+
| ID | Target  | Scope | Workflow       | Changes | Success | Duration [s] |
+----+---------+-------+----------------+---------+---------+--------------+
| 1  | ocp:bm6 | cni   | create migrate | 24      | ✓       | 451          | 
+----+---------+-------+----------------+---------+---------+--------------+
```

[[Back]](./README.md) [[Next]](./step5.md)