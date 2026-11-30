# Single step migration localnet to privnet - Verification - Step 4

[[Back]](./README.md) [[Prev]](./step3.md) [[Next]](./step5.md)

```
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
  bpf:
    hostLegacyRouting: true
  cluster:
    name: default
  clusterHealthPort: 9940
  cni:
    binPath: /var/lib/cni/bin
    chainingMode: portmap
    confPath: /var/run/multus/cni/net.d
    customConf: true
    exclusive: false
    uninstall: false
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
  k8sServiceHost: "api-int.bm4.domain.com"
  k8sServicePort: 6443
  kubeProxyReplacement: "true"
  operator:
    prometheus:
      enabled: true
      serviceMonitor:
        enabled: true
    unmanagedPodWatcher:
      restart: false
  policyEnforcementMode: "never"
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
          value: "api-int.bm4.domain.com"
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
| 1  | cilium                   | 2/2   | 2          | 2         | 4m  | 
|    | cilium-operator          |       |            |           |     | 
+----+--------------------------+-------+------------+-----------+-----+
| 2  | cilium                   | 1/1   | 1          | 1         | 5m  | 
|    | clife-controller-manager |       |            |           |     | 
+----+--------------------------+-------+------------+-----------+-----+

+----+-----------------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| ID | Pod                                     | Ready | Status  | Annotation         | Node  | IP          | Net | Restart | Age |
+----+-----------------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| 1  | cilium                                  | 1/1   | Running | Initialized: ✓     | bm4-2 | 10.58.51.66 | 0   | 0       | 4m  | 
|    | cilium-8flwd                            |       |         | PodScheduled: ✓    |       |             |     |         |     | 
|    |                                         |       |         | ContainersReady: ✓ |       |             |     |         |     | 
|    |                                         |       |         | Ready: ✓           |       |             |     |         |     | 
+----+-----------------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| 2  | cilium                                  | 1/1   | Running | Initialized: ✓     | bm4-1 | 10.58.51.65 | 0   | 0       | 4m  | 
|    | cilium-envoy-jgqqc                      |       |         | PodScheduled: ✓    |       |             |     |         |     | 
|    |                                         |       |         | ContainersReady: ✓ |       |             |     |         |     | 
|    |                                         |       |         | Ready: ✓           |       |             |     |         |     | 
+----+-----------------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| 3  | cilium                                  | 1/1   | Running | Initialized: ✓     | bm4-2 | 10.58.51.66 | 0   | 0       | 4m  | 
|    | cilium-envoy-qnqvj                      |       |         | PodScheduled: ✓    |       |             |     |         |     | 
|    |                                         |       |         | ContainersReady: ✓ |       |             |     |         |     | 
|    |                                         |       |         | Ready: ✓           |       |             |     |         |     | 
+----+-----------------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| 4  | cilium                                  | 1/1   | Running | Initialized: ✓     | bm4-3 | 10.58.51.67 | 0   | 0       | 4m  | 
|    | cilium-envoy-t8xzl                      |       |         | PodScheduled: ✓    |       |             |     |         |     | 
|    |                                         |       |         | ContainersReady: ✓ |       |             |     |         |     | 
|    |                                         |       |         | Ready: ✓           |       |             |     |         |     | 
+----+-----------------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| 5  | cilium                                  | 1/1   | Running | Initialized: ✓     | bm4-1 | 10.58.51.65 | 0   | 0       | 4m  | 
|    | cilium-h6pv8                            |       |         | PodScheduled: ✓    |       |             |     |         |     | 
|    |                                         |       |         | ContainersReady: ✓ |       |             |     |         |     | 
|    |                                         |       |         | Ready: ✓           |       |             |     |         |     | 
+----+-----------------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| 6  | cilium                                  | 1/1   | Running | Initialized: ✓     | bm4-3 | 10.58.51.67 | 0   | 0       | 4m  | 
|    | cilium-mlrqp                            |       |         | PodScheduled: ✓    |       |             |     |         |     | 
|    |                                         |       |         | ContainersReady: ✓ |       |             |     |         |     | 
|    |                                         |       |         | Ready: ✓           |       |             |     |         |     | 
+----+-----------------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| 7  | cilium                                  | 1/1   | Running | Initialized: ✓     | bm4-2 | 10.58.51.66 | 0   | 0       | 4m  | 
|    | cilium-operator-85b64b9776-r5447        |       |         | PodScheduled: ✓    |       |             |     |         |     | 
|    |                                         |       |         | ContainersReady: ✓ |       |             |     |         |     | 
|    |                                         |       |         | Ready: ✓           |       |             |     |         |     | 
+----+-----------------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| 8  | cilium                                  | 1/1   | Running | Initialized: ✓     | bm4-1 | 10.58.51.65 | 0   | 0       | 4m  | 
|    | cilium-operator-85b64b9776-rfrcs        |       |         | PodScheduled: ✓    |       |             |     |         |     | 
|    |                                         |       |         | ContainersReady: ✓ |       |             |     |         |     | 
|    |                                         |       |         | Ready: ✓           |       |             |     |         |     | 
+----+-----------------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| 9  | cilium                                  | 1/1   | Running | Initialized: ✓     | bm4-2 | 10.58.51.66 | 0   | 0       | 5m  | 
|    | clife-controller-manager-7d5fbfd4-mvwjc |       |         | PodScheduled: ✓    |       |             |     |         |     | 
|    |                                         |       |         | ContainersReady: ✓ |       |             |     |         |     | 
|    |                                         |       |         | Ready: ✓           |       |             |     |         |     | 
+----+-----------------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+

+----+---------+-------+----------------+---------+---------+--------------+
| ID | Target  | Scope | Workflow       | Changes | Success | Duration [s] |
+----+---------+-------+----------------+---------+---------+--------------+
| 1  | ocp:bm4 | cni   | create migrate | 23      | ✓       | 705          | 
+----+---------+-------+----------------+---------+---------+--------------+
```

[[Back]](./README.md) [[Prev]](./step3.md) [[Next]](./step5.md)