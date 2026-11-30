## Workflow - Step 8 - Post migration

[[Back]](./README.md)

## Impact on virtual machines

**none**

## Output

```
# iserver set ocp cni --cluster bm6 --cidr 10.253.0.0/16 --host-prefix 24 --manifest C:\user\cilium\clife-1.19.9\ --start 8 --stop 8

OpenShift Workflow - CNI - Migration
====================================

OpenShift Cluster: bm6

Step 8: Post migration
======================

Remove device from cilium config
- patched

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
        kubectl.kubernetes.io/restartedAt: '2026-11-20T13:41:37.248493Z'
~~~
Deployment [cilium/cilium-operator] patched
Daemon set [cilium/cilium] patch successful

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
| 1  | cilium                   | 2/2   | 2          | 2         | 48m | 
|    | cilium-operator          |       |            |           |     | 
+----+--------------------------+-------+------------+-----------+-----+
| 2  | cilium                   | 1/1   | 1          | 1         | 49m | 
|    | clife-controller-manager |       |            |           |     | 
+----+--------------------------+-------+------------+-----------+-----+

+----+-------------------------------------------+-------+-------------+--------------------+-------+-------------+-----+-------------+-----+
| ID | Pod                                       | Ready | Status      | Annotation         | Node  | IP          | Net | Restart     | Age |
+----+-------------------------------------------+-------+-------------+--------------------+-------+-------------+-----+-------------+-----+
| 1  | cilium                                    | 0/1   | Pending     | Initialized: ✗     | bm6-2 | 10.58.51.71 | 0   | 0           | -1s | 
|    | cilium-2vk8w                              |       |             | PodScheduled: ✓    |       |             |     |             |     | 
|    |                                           |       |             | ContainersReady: ✗ |       |             |     |             |     | 
|    |                                           |       |             | Ready: ✗           |       |             |     |             |     | 
+----+-------------------------------------------+-------+-------------+--------------------+-------+-------------+-----+-------------+-----+
| 2  | cilium                                    | 1/1   | Running     | Initialized: ✓     | bm6-3 | 10.58.51.72 | 0   | 1 (16m ago) | 48m | 
|    | cilium-envoy-2zvxk                        |       |             | PodScheduled: ✓    |       |             |     |             |     | 
|    |                                           |       |             | ContainersReady: ✓ |       |             |     |             |     | 
|    |                                           |       |             | Ready: ✓           |       |             |     |             |     | 
+----+-------------------------------------------+-------+-------------+--------------------+-------+-------------+-----+-------------+-----+
| 3  | cilium                                    | 1/1   | Running     | Initialized: ✓     | bm6-2 | 10.58.51.71 | 0   | 1 (28m ago) | 48m | 
|    | cilium-envoy-582fb                        |       |             | PodScheduled: ✓    |       |             |     |             |     | 
|    |                                           |       |             | ContainersReady: ✓ |       |             |     |             |     | 
|    |                                           |       |             | Ready: ✓           |       |             |     |             |     | 
+----+-------------------------------------------+-------+-------------+--------------------+-------+-------------+-----+-------------+-----+
| 4  | cilium                                    | 1/1   | Running     | Initialized: ✓     | bm6-1 | 10.58.51.70 | 0   | 1 (3m ago)  | 48m | 
|    | cilium-envoy-c242m                        |       |             | PodScheduled: ✓    |       |             |     |             |     | 
|    |                                           |       |             | ContainersReady: ✓ |       |             |     |             |     | 
|    |                                           |       |             | Ready: ✓           |       |             |     |             |     | 
+----+-------------------------------------------+-------+-------------+--------------------+-------+-------------+-----+-------------+-----+
| 5  | cilium                                    | 1/1   | Running     | Initialized: ✓     | bm6-3 | 10.58.51.72 | 0   | 0           | 10s | 
|    | cilium-msdxk                              |       |             | PodScheduled: ✓    |       |             |     |             |     | 
|    |                                           |       |             | ContainersReady: ✓ |       |             |     |             |     | 
|    |                                           |       |             | Ready: ✓           |       |             |     |             |     | 
+----+-------------------------------------------+-------+-------------+--------------------+-------+-------------+-----+-------------+-----+
| 6  | cilium                                    | 1/1   | Running     | Initialized: ✓     | bm6-3 | 10.58.51.72 | 0   | 0           | 10s | 
|    | cilium-operator-57bffc4f58-g29sw          |       |             | PodScheduled: ✓    |       |             |     |             |     | 
|    |                                           |       |             | ContainersReady: ✓ |       |             |     |             |     | 
|    |                                           |       |             | Ready: ✓           |       |             |     |             |     | 
+----+-------------------------------------------+-------+-------------+--------------------+-------+-------------+-----+-------------+-----+
| 7  | cilium                                    | 1/1   | Running     | Initialized: ✓     | bm6-1 | 10.58.51.70 | 0   | 0           | 10s | 
|    | cilium-operator-57bffc4f58-j7krp          |       |             | PodScheduled: ✓    |       |             |     |             |     | 
|    |                                           |       |             | ContainersReady: ✓ |       |             |     |             |     | 
|    |                                           |       |             | Ready: ✓           |       |             |     |             |     | 
+----+-------------------------------------------+-------+-------------+--------------------+-------+-------------+-----+-------------+-----+
| 8  | cilium                                    | 1/1   | Running     | Initialized: ✓     | bm6-1 | 10.58.51.70 | 0   | 0           | 10s | 
|    | cilium-pmrbx                              |       |             | PodScheduled: ✓    |       |             |     |             |     | 
|    |                                           |       |             | ContainersReady: ✓ |       |             |     |             |     | 
|    |                                           |       |             | Ready: ✓           |       |             |     |             |     | 
+----+-------------------------------------------+-------+-------------+--------------------+-------+-------------+-----+-------------+-----+
| 9  | cilium                                    | 0/1   | Terminating | Initialized: ✓     | bm6-2 | 10.58.51.71 | 0   | 1           | 48m | 
|    | cilium-r2l6z                              |       |             | PodScheduled: ✓    |       |             |     |             |     | 
|    |                                           |       |             | ContainersReady: ✗ |       |             |     |             |     | 
|    |                                           |       |             | Ready: ✗           |       |             |     |             |     | 
+----+-------------------------------------------+-------+-------------+--------------------+-------+-------------+-----+-------------+-----+
| 10 | cilium                                    | 1/1   | Running     | Initialized: ✓     | bm6-2 | 10.58.51.71 | 0   | 0           | 16m | 
|    | clife-controller-manager-668bb86dfd-kw2lj |       |             | PodScheduled: ✓    |       |             |     |             |     | 
|    |                                           |       |             | ContainersReady: ✓ |       |             |     |             |     | 
|    |                                           |       |             | Ready: ✓           |       |             |     |             |     | 
+----+-------------------------------------------+-------+-------------+--------------------+-------+-------------+-----+-------------+-----+

Approve cilium install plan

Remove ovn-kubernetes namespace
- already removed

Prepare kubeconfig
.kube directory already exists
kubeconfig uploaded

OpenShift Workflow - CLI - Add cilium
=====================================

OpenShift Cluster: bm6
Download: https://github.com/cilium/cilium-cli/releases/download/v0.20.3/cilium-linux-amd64.tar.gz
Uploading file to cluster management node: /tmp/9fd82b17-32ee-48ff-b938-6ba306b28b9a
Unpack: sudo tar xzvfC /tmp/9fd82b17-32ee-48ff-b938-6ba306b28b9a /tmp/
Copy file: sudo sudo mv /tmp/cilium /usr/local/bin/cilium
Change file flags: sudo chmod a+x /usr/local/bin/cilium
Test: cilium version

~~~
cilium-cli: v0.20.3 compiled with go1.27.3 on linux/amd64
cilium image (default): v1.20.3
cilium image (stable): unknown
cilium image (running): unknown. Unable to obtain cilium version. Reason: release: not found
~~~

Completed tasks
- cilium installed

~~~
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
Cluster Pods:          168/168 managed by Cilium
~~~

+----+---------+-------+----------------+---------+---------+--------------+
| ID | Target  | Scope | Workflow       | Changes | Success | Duration [s] |
+----+---------+-------+----------------+---------+---------+--------------+
| 1  | ocp:bm6 | cni   | create migrate | 3       | ✓       | 191          | 
+----+---------+-------+----------------+---------+---------+--------------+
```

[[Back]](./README.md)