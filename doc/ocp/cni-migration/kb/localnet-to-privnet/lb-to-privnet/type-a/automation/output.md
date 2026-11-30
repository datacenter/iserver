```
# iserver set ocp task --cluster bm6 --filename .\tasks\net-migrate\bm6\lb-to-pnet\type_a.json


OpenShift Workflow - Network Migration - Linux Bridge to Isovalent Private Network - Type A
===========================================================================================

OpenShift Cluster: bm6

============================================================================================
Linux bridge to-be-deleted associated with user-provided upstreams: ens9f0.1664, ens9f0.1665
============================================================================================


+----+-----------------------------------+-----------+------------------------+-------------------------------------+
| ID | Node Network Configuration Policy | Status    | Reason                 | Spec                                |
+----+-----------------------------------+-----------+------------------------+-------------------------------------+
| 1  | bridge-over-ens9f0-1664           | Available | SuccessfullyConfigured | {                                   | 
|    |                                   |           |                        |   "desiredState": {                 | 
|    |                                   |           |                        |     "interfaces": [                 | 
|    |                                   |           |                        |       {                             | 
|    |                                   |           |                        |         "bridge": {                 | 
|    |                                   |           |                        |           "options": {              | 
|    |                                   |           |                        |             "stp": {                | 
|    |                                   |           |                        |               "enabled": false      | 
|    |                                   |           |                        |             }                       | 
|    |                                   |           |                        |           },                        | 
|    |                                   |           |                        |           "port": [                 | 
|    |                                   |           |                        |             {                       | 
|    |                                   |           |                        |               "name": "ens9f0.1664" | 
|    |                                   |           |                        |             }                       | 
|    |                                   |           |                        |           ]                         | 
|    |                                   |           |                        |         },                          | 
|    |                                   |           |                        |         "name": "br-ens9f0-1664",   | 
|    |                                   |           |                        |         "state": "up",              | 
|    |                                   |           |                        |         "type": "linux-bridge"      | 
|    |                                   |           |                        |       }                             | 
|    |                                   |           |                        |     ]                               | 
|    |                                   |           |                        |   }                                 | 
|    |                                   |           |                        | }                                   | 
+----+-----------------------------------+-----------+------------------------+-------------------------------------+
| 2  | bridge-ens9f0-1665                | Available | SuccessfullyConfigured | {                                   | 
|    |                                   |           |                        |   "desiredState": {                 | 
|    |                                   |           |                        |     "interfaces": [                 | 
|    |                                   |           |                        |       {                             | 
|    |                                   |           |                        |         "bridge": {                 | 
|    |                                   |           |                        |           "options": {              | 
|    |                                   |           |                        |             "stp": {                | 
|    |                                   |           |                        |               "enabled": false      | 
|    |                                   |           |                        |             }                       | 
|    |                                   |           |                        |           },                        | 
|    |                                   |           |                        |           "port": [                 | 
|    |                                   |           |                        |             {                       | 
|    |                                   |           |                        |               "name": "ens9f0.1665" | 
|    |                                   |           |                        |             }                       | 
|    |                                   |           |                        |           ]                         | 
|    |                                   |           |                        |         },                          | 
|    |                                   |           |                        |         "name": "br-ens9f0-1665",   | 
|    |                                   |           |                        |         "state": "up",              | 
|    |                                   |           |                        |         "type": "linux-bridge"      | 
|    |                                   |           |                        |       }                             | 
|    |                                   |           |                        |     ]                               | 
|    |                                   |           |                        |   }                                 | 
|    |                                   |           |                        | }                                   | 
+----+-----------------------------------+-----------+------------------------+-------------------------------------+

==========================
CRD to delete linux bridge
==========================

~~~
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: bridge-over-ens9f0-1664
spec:
  desiredState:
    interfaces:
    - bridge:
        options:
          stp:
            enabled: false
        port:
        - name: ens9f0.1664
      name: br-ens9f0-1664
      state: absent
      type: linux-bridge
---
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: bridge-ens9f0-1665
spec:
  desiredState:
    interfaces:
    - bridge:
        options:
          stp:
            enabled: false
        port:
        - name: ens9f0.1665
      name: br-ens9f0-1665
      state: absent
      type: linux-bridge
~~~

=============================================================
NADs to-be-remapped-and-deleted associated with linux bridges
=============================================================


+----+-------------------------------+--------+-------------------------------+------+
| ID | Network Attachment Definition | Type   | Config                        | Age  |
+----+-------------------------------+--------+-------------------------------+------+
| 1  | tenant-a                      | bridge | {                             | 1h6m | 
|    | br-ens9f0-1664                |        |   "cniVersion": "0.3.1",      |      | 
|    |                               |        |   "type": "bridge",           |      | 
|    |                               |        |   "name": "br-ens9f0-1664",   |      | 
|    |                               |        |   "bridge": "br-ens9f0-1664", |      | 
|    |                               |        |   "ipam": {}                  |      | 
|    |                               |        | }                             |      | 
+----+-------------------------------+--------+-------------------------------+------+
| 2  | tenant-a                      | bridge | {                             | 1h6m | 
|    | br-ens9f0-1665                |        |   "cniVersion": "0.3.1",      |      | 
|    |                               |        |   "type": "bridge",           |      | 
|    |                               |        |   "name": "br-ens9f0-1665",   |      | 
|    |                               |        |   "bridge": "br-ens9f0-1665", |      | 
|    |                               |        |   "ipam": {}                  |      | 
|    |                               |        | }                             |      | 
+----+-------------------------------+--------+-------------------------------+------+
| 3  | tenant-b                      | bridge | {                             | 1h6m | 
|    | br-ens9f0-1665                |        |   "cniVersion": "0.3.1",      |      | 
|    |                               |        |   "type": "bridge",           |      | 
|    |                               |        |   "name": "br-ens9f0-1665",   |      | 
|    |                               |        |   "bridge": "br-ens9f0-1665", |      | 
|    |                               |        |   "ipam": {}                  |      | 
|    |                               |        | }                             |      | 
+----+-------------------------------+--------+-------------------------------+------+

======================================================================================
VirtualMachines using selected NetworkAttachmentDefinition objects and will be updated
======================================================================================


+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-------+
| ID | Virtual Machine | CPU | Memory | Disk          | Interface      | Status  | Restart Reqd | Migration Reqd | Live Migration | Age   |
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-------+
| 1  | tenant-a        | N/A | 256Mi  | containerdisk | default (masq) | Running | ✗            | ✗              | ✓              | 1h10m | 
|    | alpine-a        |     |        | cloudinitdisk | net1           |         |              |                |                |       | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-------+
| 2  | tenant-a        | 1   | 4Gi    | rootdisk      | default (masq) | Running | ✗            | ✗              | ✗              | 1h3m  | 
|    | c8kv-a          |     |        | day0          | net1           |         |              |                |                |       | 
|    |                 |     |        |               | net2           |         |              |                |                |       | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-------+
| 3  | tenant-a        | N/A | 4Gi    | rootdisk      | default (masq) | Running | ✗            | ✗              | ✓              | 1h10m | 
|    | fedora-a        |     |        | cloudinitdisk | net1           |         |              |                |                |       | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-------+
| 4  | tenant-b        | N/A | 256Mi  | containerdisk | default (masq) | Running | ✗            | ✗              | ✓              | 1h5m  | 
|    | alpine-b        |     |        | cloudinitdisk | net1           |         |              |                |                |       | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-------+
| 5  | tenant-b        | N/A | 4Gi    | rootdisk      | default (masq) | Running | ✗            | ✗              | ✓              | 1h10m | 
|    | fedora-b        |     |        | cloudinitdisk | net1           |         |              |                |                |       | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-------+

+----+-------------+-------+-----+-------+----------------------------+------------------+---------------------------------------------+---------+-------+
| ID | VM Instance | Node  | CPU | Mem   | Disk                       | PVC              | Interface                                   | State   | Age   |
+----+-------------+-------+-----+-------+----------------------------+------------------+---------------------------------------------+---------+-------+
| 1  | tenant-a    | bm6-3 | 1   | 256Mi | containerdisk              | ---              | [default] 10.253.0.180 (pod:masq)           | Running | 1h10m | 
|    | alpine-a    |       |     |       | cloudinitdisk              | ---              | [net1] 64.64.64.152 (multus:br-ens9f0-1664) |         |       | 
+----+-------------+-------+-----+-------+----------------------------+------------------+---------------------------------------------+---------+-------+
| 2  | tenant-a    | bm6-3 | 1   | 4Gi   | rootdisk/vda - 10Gi        | c8kv-a           | [default] 10.253.0.199 (pod:masq)           | Running | 1h3m  | 
|    | c8kv-a      |       |     |       | day0                       | ---              | [net1] --- (multus:br-ens9f0-1664)          |         |       | 
|    |             |       |     |       |                            |                  | [net2] --- (multus:br-ens9f0-1665)          |         |       | 
+----+-------------+-------+-----+-------+----------------------------+------------------+---------------------------------------------+---------+-------+
| 3  | tenant-a    | bm6-3 | 2   | 4Gi   | rootdisk/vda - 34144990004 | fedora9-rootdisk | [default] 10.253.0.141 (pod:masq)           | Running | 1h9m  | 
|    | fedora-a    |       |     |       | cloudinitdisk              | ---              | [net1] 64.64.64.151 (multus:br-ens9f0-1664) |         |       | 
+----+-------------+-------+-----+-------+----------------------------+------------------+---------------------------------------------+---------+-------+
| 4  | tenant-b    | bm6-3 | 1   | 256Mi | containerdisk              | ---              | [default] 10.253.0.19 (pod:masq)            | Running | 1h5m  | 
|    | alpine-b    |       |     |       | cloudinitdisk              | ---              | [net1] 65.65.65.152 (multus:br-ens9f0-1665) |         |       | 
+----+-------------+-------+-----+-------+----------------------------+------------------+---------------------------------------------+---------+-------+
| 5  | tenant-b    | bm6-3 | 2   | 4Gi   | rootdisk/vda - 34144990004 | fedora9-rootdisk | [default] 10.253.0.62 (pod:masq)            | Running | 1h9m  | 
|    | fedora-b    |       |     |       | cloudinitdisk              | ---              | [net1] 65.65.65.151 (multus:br-ens9f0-1665) |         |       | 
+----+-------------+-------+-----+-------+----------------------------+------------------+---------------------------------------------+---------+-------+

+----+------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+-------+
| ID | Pod                          | Ready | Status  | Annotation         | Node  | IP           | Net | Restart | Age   |
+----+------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+-------+
| 1  | tenant-a                     | 2/2   | Running | Initialized: ✓     | bm6-3 | 10.253.0.180 | 2   | 0       | 1h10m | 
|    | virt-launcher-alpine-a-659kt |       |         | PodScheduled: ✓    |       |              |     |         |       | 
|    |                              |       |         | ContainersReady: ✓ |       |              |     |         |       | 
|    |                              |       |         | Ready: ✓           |       |              |     |         |       | 
+----+------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+-------+
| 2  | tenant-a                     | 1/1   | Running | Initialized: ✓     | bm6-3 | 10.253.0.199 | 3   | 0       | 1h3m  | 
|    | virt-launcher-c8kv-a-hpwq9   |       |         | PodScheduled: ✓    |       |              |     |         |       | 
|    |                              |       |         | ContainersReady: ✓ |       |              |     |         |       | 
|    |                              |       |         | Ready: ✓           |       |              |     |         |       | 
+----+------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+-------+
| 3  | tenant-a                     | 1/1   | Running | Initialized: ✓     | bm6-3 | 10.253.0.141 | 2   | 0       | 1h9m  | 
|    | virt-launcher-fedora-a-9wslm |       |         | PodScheduled: ✓    |       |              |     |         |       | 
|    |                              |       |         | ContainersReady: ✓ |       |              |     |         |       | 
|    |                              |       |         | Ready: ✓           |       |              |     |         |       | 
+----+------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+-------+
| 4  | tenant-b                     | 2/2   | Running | Initialized: ✓     | bm6-3 | 10.253.0.19  | 2   | 0       | 1h5m  | 
|    | virt-launcher-alpine-b-zhr66 |       |         | PodScheduled: ✓    |       |              |     |         |       | 
|    |                              |       |         | ContainersReady: ✓ |       |              |     |         |       | 
|    |                              |       |         | Ready: ✓           |       |              |     |         |       | 
+----+------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+-------+
| 5  | tenant-b                     | 1/1   | Running | Initialized: ✓     | bm6-3 | 10.253.0.62  | 2   | 0       | 1h6m  | 
|    | virt-launcher-fedora-b-gwfrg |       |         | PodScheduled: ✓    |       |              |     |         |       | 
|    |                              |       |         | ContainersReady: ✓ |       |              |     |         |       | 
|    |                              |       |         | Ready: ✓           |       |              |     |         |       | 
+----+------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+-------+

===================================================================
New private network to be pnna associated with upstream ens9f0.1664
===================================================================

~~~
apiVersion: isovalent.com/v1alpha1
kind: ClusterwidePrivateNetwork
metadata:
  name: pnet1
spec:
  networkAttachmentDefinitions:
    namespaceSelector:
      matchLabels:
        kubernetes.io/metadata.name: tenant-a
  subnets:
  - cidrv4: 64.64.64.0/24
    name: subnet-0
    routes:
    - destination: 0.0.0.0/0
      gateway: 64.64.64.254
~~~

============================================================
New pnna associated with pnet pnet1 and upstream ens9f0.1664
============================================================

~~~
apiVersion: isovalent.com/v1alpha1
kind: PrivateNetworkNodeAttachment
metadata:
  name: pnet1-attach
spec:
  attachments:
  - interface: ens9f0.1664
  privateNetworkRef:
    name: pnet1
~~~

===================================================================
New private network to be pnna associated with upstream ens9f0.1665
===================================================================

~~~
apiVersion: isovalent.com/v1alpha1
kind: ClusterwidePrivateNetwork
metadata:
  name: pnet2
spec:
  networkAttachmentDefinitions:
    namespaceSelector:
      matchExpressions:
      - key: kubernetes.io/metadata.name
        operator: In
        values:
        - tenant-a
        - tenant-b
  subnets:
  - cidrv4: 65.65.65.0/24
    name: subnet-0
    routes:
    - destination: 0.0.0.0/0
      gateway: 65.65.65.254
~~~

============================================================
New pnna associated with pnet pnet2 and upstream ens9f0.1665
============================================================

~~~
apiVersion: isovalent.com/v1alpha1
kind: PrivateNetworkNodeAttachment
metadata:
  name: pnet2-attach
spec:
  attachments:
  - interface: ens9f0.1665
  privateNetworkRef:
    name: pnet2
~~~

Old nad to new nad mappings - that will drive virtual machine patching
~~~
{
    "tenant-a/br-ens9f0-1664": "tenant-a/pnet1-subnet-0",
    "tenant-a/br-ens9f0-1665": "tenant-a/pnet2-subnet-0",
    "tenant-b/br-ens9f0-1665": "tenant-b/pnet2-subnet-0"
}
~~~

===========================
Get required vm annotations
===========================

Virtual machine: tenant-a/alpine-a
- privnet.isovalent.com/secondary-network-attachments: [{"network": "pnet1", "ipv4": "64.64.64.152"}]
Virtual machine: tenant-a/c8kv-a
- privnet.isovalent.com/secondary-network-attachments: [{"network": "pnet1", "ipv4": "64.64.64.150"}, {"network": "pnet2", "ipv4": "65.65.65.150"}]
Virtual machine: tenant-a/fedora-a
- privnet.isovalent.com/secondary-network-attachments: [{"network": "pnet1", "ipv4": "64.64.64.151"}]
Virtual machine: tenant-b/alpine-b
- privnet.isovalent.com/secondary-network-attachments: [{"network": "pnet2", "ipv4": "65.65.65.152"}]
Virtual machine: tenant-b/fedora-b
- privnet.isovalent.com/secondary-network-attachments: [{"network": "pnet2", "ipv4": "65.65.65.151"}]

===============================================
Checking necessary cilium config changes if any
===============================================

~~~
cluster:
  name: default
clusterHealthPort: 9940
cni:
  binPath: /var/lib/cni/bin
  chainingMode: none
  confPath: /var/run/multus/cni/net.d
  exclusive: false
devices: bond0.800
enterprise:
  featureGate:
    approved:
    - CNIChainingMode
    - PrivateNetworks
    - PrivateNetworkLocalAccess
  privateNetworks:
    enabled: true
    mode: local-access
    networkAttachmentDefinitions:
      enabled: true
hubble:
  enabled: true
ipam:
  mode: cluster-pool
  operator:
    clusterPoolIPv4MaskSize: 24
    clusterPoolIPv4PodCIDRList:
    - 10.253.0.0/16
k8sServiceHost: api-int.bm6.domain.com
k8sServicePort: 6443
kubeProxyReplacement: 'true'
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

Checks
- spec.devices found
- Isovalent Private Networks with local-access mode configured

Preparation finished

=========================================
Step [1]: clear virtual machine launchers
=========================================


Clean virtual machine launchers pod
-----------------------------------
- tenant-a/alpine-a

Clean virtual machine launchers pod
-----------------------------------
- tenant-a/c8kv-a

Clean virtual machine launchers pod
-----------------------------------
- tenant-a/fedora-a

Clean virtual machine launchers pod
-----------------------------------
- tenant-b/alpine-b

Clean virtual machine launchers pod
-----------------------------------
- tenant-b/fedora-b

===========================
Step [2]: add cilium device
===========================


Configure cilium managed device: ens9f0.1664
~~~
spec:
  devices: bond0.800,ens9f0.1664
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
  resourceVersion: '8687559'
spec:
  cluster:
    name: default
  clusterHealthPort: 9940
  cni:
    binPath: /var/lib/cni/bin
    chainingMode: none
    confPath: /var/run/multus/cni/net.d
    exclusive: false
  devices: bond0.800,ens9f0.1664
  enterprise:
    featureGate:
      approved:
      - CNIChainingMode
      - PrivateNetworks
      - PrivateNetworkLocalAccess
    privateNetworks:
      enabled: true
      mode: local-access
      networkAttachmentDefinitions:
        enabled: true
  hubble:
    enabled: true
  ipam:
    mode: cluster-pool
    operator:
      clusterPoolIPv4MaskSize: 24
      clusterPoolIPv4PodCIDRList:
      - 10.253.0.0/16
  k8sServiceHost: api-int.bm6.domain.com
  k8sServicePort: 6443
  kubeProxyReplacement: 'true'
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
CiliumConfig CRD replaced
Cilium configuration valid
Forced agent reload
Daemon set [cilium/cilium] patch successful

Wait for Cilium resources
-------------------------
- pod: cilium-6zl2b
- pod: cilium-7htmk
- pod: cilium-envoy-2zvxk
- pod: cilium-envoy-582fb
- pod: cilium-envoy-c242m
- pod: cilium-fhprs
- pod: cilium-operator-7c8c9594d5-24xpl
- pod: cilium-operator-7c8c9594d5-2kv8d
- pod: clife-controller-manager-668bb86dfd-kw2lj
- deployment: cilium-operator
- deployment: clife-controller-manager

Configure cilium managed device: ens9f0.1665
~~~
spec:
  devices: bond0.800,ens9f0.1664,ens9f0.1665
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
  resourceVersion: '8691684'
spec:
  cluster:
    name: default
  clusterHealthPort: 9940
  cni:
    binPath: /var/lib/cni/bin
    chainingMode: none
    confPath: /var/run/multus/cni/net.d
    exclusive: false
  devices: bond0.800,ens9f0.1664,ens9f0.1665
  enterprise:
    featureGate:
      approved:
      - CNIChainingMode
      - PrivateNetworks
      - PrivateNetworkLocalAccess
    privateNetworks:
      enabled: true
      mode: local-access
      networkAttachmentDefinitions:
        enabled: true
  hubble:
    enabled: true
  ipam:
    mode: cluster-pool
    operator:
      clusterPoolIPv4MaskSize: 24
      clusterPoolIPv4PodCIDRList:
      - 10.253.0.0/16
  k8sServiceHost: api-int.bm6.domain.com
  k8sServicePort: 6443
  kubeProxyReplacement: 'true'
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
CiliumConfig CRD replaced
Cilium configuration valid
Forced agent reload
Daemon set [cilium/cilium] patch successful

Wait for Cilium resources
-------------------------
- pod: cilium-5knsd
- pod: cilium-envoy-2zvxk
- pod: cilium-envoy-582fb
- pod: cilium-envoy-c242m
- pod: cilium-operator-7c8c9594d5-24xpl
- pod: cilium-operator-7c8c9594d5-2kv8d
- pod: cilium-rvxgr
- pod: cilium-s7vwn
- pod: clife-controller-manager-668bb86dfd-kw2lj
- deployment: cilium-operator
- deployment: clife-controller-manager

============================================
Step [3]: stop virtual machines (wait:False)
============================================


Stop Virtual Machine
--------------------
- namespace: tenant-a
- name: alpine-a
- state: Running
- running: True
- vmi found <=> vm currently running

~~~
apiVersion: kubevirt.io/v1
kind: VirtualMachine
metadata:
  name: alpine-a
  namespace: tenant-a
spec:
  running: false
~~~

Virtual machine patched

Stop Virtual Machine
--------------------
- namespace: tenant-a
- name: c8kv-a
- state: Running
- runStrategy: Always
- running: True
- vmi found <=> vm currently running

~~~
apiVersion: kubevirt.io/v1
kind: VirtualMachine
metadata:
  name: c8kv-a
  namespace: tenant-a
spec:
  runStrategy: Halted
~~~

Virtual machine patched

Stop Virtual Machine
--------------------
- namespace: tenant-a
- name: fedora-a
- state: Running
- running: True
- vmi found <=> vm currently running

~~~
apiVersion: kubevirt.io/v1
kind: VirtualMachine
metadata:
  name: fedora-a
  namespace: tenant-a
spec:
  running: false
~~~

Virtual machine patched

Stop Virtual Machine
--------------------
- namespace: tenant-b
- name: alpine-b
- state: Running
- running: True
- vmi found <=> vm currently running

~~~
apiVersion: kubevirt.io/v1
kind: VirtualMachine
metadata:
  name: alpine-b
  namespace: tenant-b
spec:
  running: false
~~~

Virtual machine patched

Stop Virtual Machine
--------------------
- namespace: tenant-b
- name: fedora-b
- state: Running
- running: True
- vmi found <=> vm currently running

~~~
apiVersion: kubevirt.io/v1
kind: VirtualMachine
metadata:
  name: fedora-b
  namespace: tenant-b
spec:
  running: false
~~~

Virtual machine patched

=======================================
Step [4]: wait virtual machines stopped
=======================================

Wait for VirtualMachine tenant-a/alpine-a [timeout:60s] with {"status": "Stopped"}
Wait for VirtualMachine tenant-a/c8kv-a [timeout:60s] with {"status": "Stopped"}
Wait for VirtualMachine tenant-a/fedora-a [timeout:60s] with {"status": "Stopped"}
Wait for VirtualMachine tenant-b/alpine-b [timeout:60s] with {"status": "Stopped"}
Wait for VirtualMachine tenant-b/fedora-b [timeout:60s] with {"status": "Stopped"}

================================
Step [5]: delete bridge via nncp
================================


Delete NodeNetworkConfigurationPolicy
-------------------------------------
- name: bridge-over-ens9f0-1664
- deleted
Wait for no NodeNetworkConfigurationPolicy bridge-over-ens9f0-1664 [timeout:60s]

Delete NodeNetworkConfigurationPolicy
-------------------------------------
- name: bridge-ens9f0-1665
- deleted
Wait for no NodeNetworkConfigurationPolicy bridge-ens9f0-1665 [timeout:60s]

Create NodeNetworkConfigurationPolicy
-------------------------------------
- name: bridge-over-ens9f0-1664

~~~
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: bridge-over-ens9f0-1664
spec:
  desiredState:
    interfaces:
    - bridge:
        options:
          stp:
            enabled: false
        port:
        - name: ens9f0.1664
      name: br-ens9f0-1664
      state: absent
      type: linux-bridge
~~~
NodeNetworkConfigurationPolicy [bridge-over-ens9f0-1664] created
Wait for NodeNetworkConfigurationPolicy bridge-over-ens9f0-1664 [timeout:60s]
Wait for NodeNetworkConfigurationPolicy bridge-over-ens9f0-1664 [timeout:180s] with {"status": "Available"}

Create NodeNetworkConfigurationPolicy
-------------------------------------
- name: bridge-ens9f0-1665

~~~
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: bridge-ens9f0-1665
spec:
  desiredState:
    interfaces:
    - bridge:
        options:
          stp:
            enabled: false
        port:
        - name: ens9f0.1665
      name: br-ens9f0-1665
      state: absent
      type: linux-bridge
~~~
NodeNetworkConfigurationPolicy [bridge-ens9f0-1665] created
Wait for NodeNetworkConfigurationPolicy bridge-ens9f0-1665 [timeout:60s]
Wait for NodeNetworkConfigurationPolicy bridge-ens9f0-1665 [timeout:180s] with {"status": "Available"}

Delete NodeNetworkConfigurationPolicy
-------------------------------------
- name: bridge-over-ens9f0-1664
- deleted
Wait for no NodeNetworkConfigurationPolicy bridge-over-ens9f0-1664 [timeout:60s]

Delete NodeNetworkConfigurationPolicy
-------------------------------------
- name: bridge-ens9f0-1665
- deleted
Wait for no NodeNetworkConfigurationPolicy bridge-ens9f0-1665 [timeout:60s]

=====================
Step [6]: create pnet
=====================


Create Clusterwide Private Network
----------------------------------

~~~
apiVersion: isovalent.com/v1alpha1
kind: ClusterwidePrivateNetwork
metadata:
  name: pnet1
spec:
  networkAttachmentDefinitions:
    namespaceSelector:
      matchLabels:
        kubernetes.io/metadata.name: tenant-a
  subnets:
  - cidrv4: 64.64.64.0/24
    name: subnet-0
    routes:
    - destination: 0.0.0.0/0
      gateway: 64.64.64.254
~~~

Network created

Wait for network...

Create Clusterwide Private Network
----------------------------------

~~~
apiVersion: isovalent.com/v1alpha1
kind: ClusterwidePrivateNetwork
metadata:
  name: pnet2
spec:
  networkAttachmentDefinitions:
    namespaceSelector:
      matchExpressions:
      - key: kubernetes.io/metadata.name
        operator: In
        values:
        - tenant-a
        - tenant-b
  subnets:
  - cidrv4: 65.65.65.0/24
    name: subnet-0
    routes:
    - destination: 0.0.0.0/0
      gateway: 65.65.65.254
~~~

Network created

Wait for network...

=====================
Step [7]: create pnna
=====================


Create Private Network Node Attachment
--------------------------------------

~~~
apiVersion: isovalent.com/v1alpha1
kind: PrivateNetworkNodeAttachment
metadata:
  name: pnet1-attach
spec:
  attachments:
  - interface: ens9f0.1664
  privateNetworkRef:
    name: pnet1
~~~

pnna created

Wait for pnna...

Create Private Network Node Attachment
--------------------------------------

~~~
apiVersion: isovalent.com/v1alpha1
kind: PrivateNetworkNodeAttachment
metadata:
  name: pnet2-attach
spec:
  attachments:
  - interface: ens9f0.1665
  privateNetworkRef:
    name: pnet2
~~~

pnna created

Wait for pnna...

===========================================
Step [8]: patch virtual machines networking
===========================================


Virtual Machine Annotation Set
------------------------------
- virtual machine tenant-a/alpine-a
- privnet.isovalent.com/secondary-network-attachments: [{"network": "pnet1", "ipv4": "64.64.64.152"}]

~~~
apiVersion: kubevirt.io/v1
kind: VirtualMachine
metadata:
  name: alpine-a
  namespace: tenant-a
spec:
  template:
    metadata:
      annotations:
        kubevirt.io/pci-topology-version: v3
        privnet.isovalent.com/secondary-network-attachments: '[{"network": "pnet1",
          "ipv4": "64.64.64.152"}]'
      labels:
        kubevirt.io/domain: alpine-a
~~~

Virtual machine patched

Virtual Machine Network Change
------------------------------
- virtual machine tenant-a/alpine-a
- source tenant-a/br-ens9f0-1664
- destination: tenant-a/pnet1-subnet-0

Current network
~~~
- name: default
  pod: {}
- multus:
    networkName: br-ens9f0-1664
  name: net1
~~~

New network
~~~
- name: default
  pod: {}
- multus:
    networkName: tenant-a/pnet1-subnet-0
  name: net1
~~~

~~~
apiVersion: kubevirt.io/v1
kind: VirtualMachine
metadata:
  name: alpine-a
  namespace: tenant-a
spec:
  template:
    spec:
      networks:
      - name: default
        pod: {}
      - multus:
          networkName: tenant-a/pnet1-subnet-0
        name: net1
~~~

Virtual machine patched

Virtual Machine Annotation Set
------------------------------
- virtual machine tenant-a/c8kv-a
- privnet.isovalent.com/secondary-network-attachments: [{"network": "pnet1", "ipv4": "64.64.64.150"}, {"network": "pnet2", "ipv4": "65.65.65.150"}]

~~~
apiVersion: kubevirt.io/v1
kind: VirtualMachine
metadata:
  name: c8kv-a
  namespace: tenant-a
spec:
  template:
    metadata:
      annotations:
        kubevirt.io/pci-topology-version: v3
        privnet.isovalent.com/secondary-network-attachments: '[{"network": "pnet1",
          "ipv4": "64.64.64.150"}, {"network": "pnet2", "ipv4": "65.65.65.150"}]'
      labels:
        app: c8kv-a
        kubevirt.io/domain: c8kv-a
~~~

Virtual machine patched

Virtual Machine Network Change
------------------------------
- virtual machine tenant-a/c8kv-a
- source tenant-a/br-ens9f0-1664
- destination: tenant-a/pnet1-subnet-0

Current network
~~~
- name: default
  pod: {}
- multus:
    networkName: br-ens9f0-1664
  name: net1
- multus:
    networkName: br-ens9f0-1665
  name: net2
~~~

New network
~~~
- name: default
  pod: {}
- multus:
    networkName: tenant-a/pnet1-subnet-0
  name: net1
- multus:
    networkName: br-ens9f0-1665
  name: net2
~~~

~~~
apiVersion: kubevirt.io/v1
kind: VirtualMachine
metadata:
  name: c8kv-a
  namespace: tenant-a
spec:
  template:
    spec:
      networks:
      - name: default
        pod: {}
      - multus:
          networkName: tenant-a/pnet1-subnet-0
        name: net1
      - multus:
          networkName: br-ens9f0-1665
        name: net2
~~~

Virtual machine patched

Virtual Machine Network Change
------------------------------
- virtual machine tenant-a/c8kv-a
- source tenant-a/br-ens9f0-1665
- destination: tenant-a/pnet2-subnet-0

Current network
~~~
- name: default
  pod: {}
- multus:
    networkName: tenant-a/pnet1-subnet-0
  name: net1
- multus:
    networkName: br-ens9f0-1665
  name: net2
~~~

New network
~~~
- name: default
  pod: {}
- multus:
    networkName: tenant-a/pnet1-subnet-0
  name: net1
- multus:
    networkName: tenant-a/pnet2-subnet-0
  name: net2
~~~

~~~
apiVersion: kubevirt.io/v1
kind: VirtualMachine
metadata:
  name: c8kv-a
  namespace: tenant-a
spec:
  template:
    spec:
      networks:
      - name: default
        pod: {}
      - multus:
          networkName: tenant-a/pnet1-subnet-0
        name: net1
      - multus:
          networkName: tenant-a/pnet2-subnet-0
        name: net2
~~~

Virtual machine patched

Virtual Machine Annotation Set
------------------------------
- virtual machine tenant-a/fedora-a
- privnet.isovalent.com/secondary-network-attachments: [{"network": "pnet1", "ipv4": "64.64.64.151"}]

~~~
apiVersion: kubevirt.io/v1
kind: VirtualMachine
metadata:
  name: fedora-a
  namespace: tenant-a
spec:
  template:
    metadata:
      annotations:
        kubevirt.io/pci-topology-version: v3
        privnet.isovalent.com/secondary-network-attachments: '[{"network": "pnet1",
          "ipv4": "64.64.64.151"}]'
      labels:
        kubevirt.io/domain: fedora-a
~~~

Virtual machine patched

Virtual Machine Network Change
------------------------------
- virtual machine tenant-a/fedora-a
- source tenant-a/br-ens9f0-1664
- destination: tenant-a/pnet1-subnet-0

Current network
~~~
- name: default
  pod: {}
- multus:
    networkName: br-ens9f0-1664
  name: net1
~~~

New network
~~~
- name: default
  pod: {}
- multus:
    networkName: tenant-a/pnet1-subnet-0
  name: net1
~~~

~~~
apiVersion: kubevirt.io/v1
kind: VirtualMachine
metadata:
  name: fedora-a
  namespace: tenant-a
spec:
  template:
    spec:
      networks:
      - name: default
        pod: {}
      - multus:
          networkName: tenant-a/pnet1-subnet-0
        name: net1
~~~

Virtual machine patched

Virtual Machine Annotation Set
------------------------------
- virtual machine tenant-b/alpine-b
- privnet.isovalent.com/secondary-network-attachments: [{"network": "pnet2", "ipv4": "65.65.65.152"}]

~~~
apiVersion: kubevirt.io/v1
kind: VirtualMachine
metadata:
  name: alpine-b
  namespace: tenant-b
spec:
  template:
    metadata:
      annotations:
        kubevirt.io/pci-topology-version: v3
        privnet.isovalent.com/secondary-network-attachments: '[{"network": "pnet2",
          "ipv4": "65.65.65.152"}]'
      labels:
        kubevirt.io/domain: alpine-b
~~~

Virtual machine patched

Virtual Machine Network Change
------------------------------
- virtual machine tenant-b/alpine-b
- source tenant-b/br-ens9f0-1665
- destination: tenant-b/pnet2-subnet-0

Current network
~~~
- name: default
  pod: {}
- multus:
    networkName: br-ens9f0-1665
  name: net1
~~~

New network
~~~
- name: default
  pod: {}
- multus:
    networkName: tenant-b/pnet2-subnet-0
  name: net1
~~~

~~~
apiVersion: kubevirt.io/v1
kind: VirtualMachine
metadata:
  name: alpine-b
  namespace: tenant-b
spec:
  template:
    spec:
      networks:
      - name: default
        pod: {}
      - multus:
          networkName: tenant-b/pnet2-subnet-0
        name: net1
~~~

Virtual machine patched

Virtual Machine Annotation Set
------------------------------
- virtual machine tenant-b/fedora-b
- privnet.isovalent.com/secondary-network-attachments: [{"network": "pnet2", "ipv4": "65.65.65.151"}]

~~~
apiVersion: kubevirt.io/v1
kind: VirtualMachine
metadata:
  name: fedora-b
  namespace: tenant-b
spec:
  template:
    metadata:
      annotations:
        kubevirt.io/pci-topology-version: v3
        privnet.isovalent.com/secondary-network-attachments: '[{"network": "pnet2",
          "ipv4": "65.65.65.151"}]'
      labels:
        kubevirt.io/domain: fedora-b
~~~

Virtual machine patched

Virtual Machine Network Change
------------------------------
- virtual machine tenant-b/fedora-b
- source tenant-b/br-ens9f0-1665
- destination: tenant-b/pnet2-subnet-0

Current network
~~~
- name: default
  pod: {}
- multus:
    networkName: br-ens9f0-1665
  name: net1
~~~

New network
~~~
- name: default
  pod: {}
- multus:
    networkName: tenant-b/pnet2-subnet-0
  name: net1
~~~

~~~
apiVersion: kubevirt.io/v1
kind: VirtualMachine
metadata:
  name: fedora-b
  namespace: tenant-b
spec:
  template:
    spec:
      networks:
      - name: default
        pod: {}
      - multus:
          networkName: tenant-b/pnet2-subnet-0
        name: net1
~~~

Virtual machine patched

============================================
Step [9]: start virtual machines (wait:True)
============================================


Start Virtual Machine
---------------------
- namespace: tenant-a
- name: alpine-a
- state: Stopped
- running: False
- vmi not found <=> vm currently not running

~~~
apiVersion: kubevirt.io/v1
kind: VirtualMachine
metadata:
  name: alpine-a
  namespace: tenant-a
spec:
  running: true
~~~

Virtual machine patched

Start Virtual Machine
---------------------
- namespace: tenant-a
- name: c8kv-a
- state: Stopped
- runStrategy: Halted
- running: False
- vmi not found <=> vm currently not running

~~~
apiVersion: kubevirt.io/v1
kind: VirtualMachine
metadata:
  name: c8kv-a
  namespace: tenant-a
spec:
  runStrategy: Always
~~~

Virtual machine patched

Start Virtual Machine
---------------------
- namespace: tenant-a
- name: fedora-a
- state: Stopped
- running: False
- vmi not found <=> vm currently not running

~~~
apiVersion: kubevirt.io/v1
kind: VirtualMachine
metadata:
  name: fedora-a
  namespace: tenant-a
spec:
  running: true
~~~

Virtual machine patched

Start Virtual Machine
---------------------
- namespace: tenant-b
- name: alpine-b
- state: Stopped
- running: False
- vmi not found <=> vm currently not running

~~~
apiVersion: kubevirt.io/v1
kind: VirtualMachine
metadata:
  name: alpine-b
  namespace: tenant-b
spec:
  running: true
~~~

Virtual machine patched

Start Virtual Machine
---------------------
- namespace: tenant-b
- name: fedora-b
- state: Stopped
- running: False
- vmi not found <=> vm currently not running

~~~
apiVersion: kubevirt.io/v1
kind: VirtualMachine
metadata:
  name: fedora-b
  namespace: tenant-b
spec:
  running: true
~~~

Virtual machine patched
Wait for VirtualMachine tenant-a/alpine-a [timeout:60s] with {"status": "Running"}
Wait for VirtualMachine tenant-a/c8kv-a [timeout:60s] with {"status": "Running"}
Wait for VirtualMachine tenant-a/fedora-a [timeout:60s] with {"status": "Running"}
Wait for VirtualMachine tenant-b/alpine-b [timeout:60s] with {"status": "Running"}
Wait for VirtualMachine tenant-b/fedora-b [timeout:60s] with {"status": "Running"}

============================
Step [10]: delete bridge nad
============================


Delete Network Attachment Definition
------------------------------------
- namespace: tenant-a
- name: br-ens9f0-1664
- wait for no nad

Delete Network Attachment Definition
------------------------------------
- namespace: tenant-a
- name: br-ens9f0-1665
- wait for no nad

Delete Network Attachment Definition
------------------------------------
- namespace: tenant-b
- name: br-ens9f0-1665
- wait for no nad

=======
Summary
=======


+----+------------------------------------+----------+
| ID | Title                              | Duration |
+----+------------------------------------+----------+
| 1  | clear virtual machine launchers    | 00:01    | 
| 2  | add cilium device                  | 01:28    | 
| 3  | stop virtual machines (wait:False) | 00:02    | 
| 4  | wait virtual machines stopped      | 00:06    | 
| 5  | delete bridge via nncp             | 00:27    | 
| 6  | create pnet                        | 00:01    | 
| 7  | create pnna                        | 00:00    | 
| 8  | patch virtual machines networking  | 00:04    | 
| 9  | start virtual machines (wait:True) | 00:18    | 
| 10 | delete bridge nad                  | 00:01    | 
+----+------------------------------------+----------+

+----+---------+-----------------+---------------------+---------+---------+--------------+
| ID | Target  | Scope           | Workflow            | Changes | Success | Duration [s] |
+----+---------+-----------------+---------------------+---------+---------+--------------+
| 1  | ocp:bm6 | ocp-net-migrate | create lb-to-pnet-a | 38      | ✓       | 173          | 
+----+---------+-----------------+---------------------+---------+---------+--------------+
```