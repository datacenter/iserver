# Single step migration localnet to privnet - Verification - Step 8

[[Back]](./README.md) [[Prev]](./step7.md)


```
Step 8: Post migration
======================

Approve cilium install plan

Remove ovn-kubernetes namespace
- already removed

Prepare kubeconfig
.kube directory already exists
kubeconfig uploaded

Cilium cli already installed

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
Cluster Pods:          178/176 managed by Cilium
~~~

+----+---------+-------+----------------+---------+---------+--------------+
| ID | Target  | Scope | Workflow       | Changes | Success | Duration [s] |
+----+---------+-------+----------------+---------+---------+--------------+
| 1  | ocp:bm4 | cni   | create migrate | 0       | ✓       | 17           | 
+----+---------+-------+----------------+---------+---------+--------------+
```

[[Back]](./README.md) [[Prev]](./step7.md)