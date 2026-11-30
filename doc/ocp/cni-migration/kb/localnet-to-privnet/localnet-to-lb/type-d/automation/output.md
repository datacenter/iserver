```
# iserver set ocp task --cluster bm6 --filename .\tasks\net-migrate\type_d.json --no-confirm

OpenShift Workflow - Network Migration - Type D
===============================================

OpenShift Cluster: bm6

============================
Input params and state check
============================

Checking upstream interface
- ens9f0.1664 found and up
- ens9f0.1665 found and up
Checking extra upstream interface
- ens9f1.1664 found and up
- ens9f1.1665 found and up

========================================================================================
Localnet ovs instances associated with user-provided upstreams: ens9f0.1664, ens9f0.1665
========================================================================================


+----+-----------------------------------+-----------+------------------------+--------------------------------------------+
| ID | Node Network Configuration Policy | Status    | Reason                 | Spec                                       |
+----+-----------------------------------+-----------+------------------------+--------------------------------------------+
| 1  | localnet-ens9f0-1664              | Available | SuccessfullyConfigured | {                                          | 
|    |                                   |           |                        |   "desiredState": {                        | 
|    |                                   |           |                        |     "interfaces": [                        | 
|    |                                   |           |                        |       {                                    | 
|    |                                   |           |                        |         "bridge": {                        | 
|    |                                   |           |                        |           "allow-extra-patch-ports": true, | 
|    |                                   |           |                        |           "options": {                     | 
|    |                                   |           |                        |             "mcast-snooping-enable": true, | 
|    |                                   |           |                        |             "stp": false                   | 
|    |                                   |           |                        |           },                               | 
|    |                                   |           |                        |           "port": [                        | 
|    |                                   |           |                        |             {                              | 
|    |                                   |           |                        |               "name": "ens9f0.1664"        | 
|    |                                   |           |                        |             }                              | 
|    |                                   |           |                        |           ]                                | 
|    |                                   |           |                        |         },                                 | 
|    |                                   |           |                        |         "name": "ovs-localnet-1",          | 
|    |                                   |           |                        |         "state": "up",                     | 
|    |                                   |           |                        |         "type": "ovs-bridge"               | 
|    |                                   |           |                        |       }                                    | 
|    |                                   |           |                        |     ],                                     | 
|    |                                   |           |                        |     "ovn": {                               | 
|    |                                   |           |                        |       "bridge-mappings": [                 | 
|    |                                   |           |                        |         {                                  | 
|    |                                   |           |                        |           "bridge": "ovs-localnet-1",      | 
|    |                                   |           |                        |           "localnet": "localnet-1",        | 
|    |                                   |           |                        |           "state": "present"               | 
|    |                                   |           |                        |         }                                  | 
|    |                                   |           |                        |       ]                                    | 
|    |                                   |           |                        |     }                                      | 
|    |                                   |           |                        |   }                                        | 
|    |                                   |           |                        | }                                          | 
+----+-----------------------------------+-----------+------------------------+--------------------------------------------+
| 2  | localnet-ens9f0-1665              | Available | SuccessfullyConfigured | {                                          | 
|    |                                   |           |                        |   "desiredState": {                        | 
|    |                                   |           |                        |     "interfaces": [                        | 
|    |                                   |           |                        |       {                                    | 
|    |                                   |           |                        |         "bridge": {                        | 
|    |                                   |           |                        |           "allow-extra-patch-ports": true, | 
|    |                                   |           |                        |           "options": {                     | 
|    |                                   |           |                        |             "mcast-snooping-enable": true, | 
|    |                                   |           |                        |             "stp": false                   | 
|    |                                   |           |                        |           },                               | 
|    |                                   |           |                        |           "port": [                        | 
|    |                                   |           |                        |             {                              | 
|    |                                   |           |                        |               "name": "ens9f0.1665"        | 
|    |                                   |           |                        |             }                              | 
|    |                                   |           |                        |           ]                                | 
|    |                                   |           |                        |         },                                 | 
|    |                                   |           |                        |         "name": "ovs-localnet-2",          | 
|    |                                   |           |                        |         "state": "up",                     | 
|    |                                   |           |                        |         "type": "ovs-bridge"               | 
|    |                                   |           |                        |       }                                    | 
|    |                                   |           |                        |     ],                                     | 
|    |                                   |           |                        |     "ovn": {                               | 
|    |                                   |           |                        |       "bridge-mappings": [                 | 
|    |                                   |           |                        |         {                                  | 
|    |                                   |           |                        |           "bridge": "ovs-localnet-2",      | 
|    |                                   |           |                        |           "localnet": "localnet-2",        | 
|    |                                   |           |                        |           "state": "present"               | 
|    |                                   |           |                        |         }                                  | 
|    |                                   |           |                        |       ]                                    | 
|    |                                   |           |                        |     }                                      | 
|    |                                   |           |                        |   }                                        | 
|    |                                   |           |                        | }                                          | 
+----+-----------------------------------+-----------+------------------------+--------------------------------------------+

==========================
CRD to delete localnet ovs
==========================

~~~
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: delete-localnet-ens9f0-1664
spec:
  desiredState:
    interfaces:
    - bridge:
        allow-extra-patch-ports: true
        options:
          mcast-snooping-enable: true
          stp: false
        port:
        - name: ens9f0.1664
      name: ovs-localnet-1
      state: absent
      type: ovs-bridge
    ovn:
      bridge-mappings:
      - bridge: ovs-localnet-1
        localnet: localnet-1
        state: absent
---
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: delete-localnet-ens9f0-1665
spec:
  desiredState:
    interfaces:
    - bridge:
        allow-extra-patch-ports: true
        options:
          mcast-snooping-enable: true
          stp: false
        port:
        - name: ens9f0.1665
      name: ovs-localnet-2
      state: absent
      type: ovs-bridge
    ovn:
      bridge-mappings:
      - bridge: ovs-localnet-2
        localnet: localnet-2
        state: absent
~~~

==================================================================================================
ClusterUserDefinedNetwork to be deleted - associated with selected localnet via phy bridge mapping
==================================================================================================


+----+----------------------+---+---+----------+--------+
| ID | CUDN                 | C | P | Topology | Subnet |
+----+----------------------+---+---+----------+--------+
| 1  | localnet-ens9f0-1664 | ✓ |   | Localnet | ---    | 
| 2  | localnet-ens9f0-1665 | ✓ |   | Localnet | ---    | 
+----+----------------------+---+---+----------+--------+

================================================================================================================
ClusterUserDefinedNetwork owned NetworkAttachmentDefinition objects - they will disappear when cudn gets deleted
================================================================================================================


+----+-------------------------------+---------------------+--------------------------------------------------------+-----+
| ID | Network Attachment Definition | Type                | Config                                                 | Age |
+----+-------------------------------+---------------------+--------------------------------------------------------+-----+
| 1  | tenant-a                      | ovn-k8s-cni-overlay | {                                                      | 3m  | 
|    | localnet-ens9f0-1664          |                     |   "cniVersion": "1.1.0",                               |     | 
|    |                               |                     |   "mtu": 1500,                                         |     | 
|    |                               |                     |   "name": "cluster_udn_localnet-ens9f0-1664",          |     | 
|    |                               |                     |   "netAttachDefName": "tenant-a/localnet-ens9f0-1664", |     | 
|    |                               |                     |   "physicalNetworkName": "localnet-1",                 |     | 
|    |                               |                     |   "role": "secondary",                                 |     | 
|    |                               |                     |   "topology": "localnet",                              |     | 
|    |                               |                     |   "type": "ovn-k8s-cni-overlay"                        |     | 
|    |                               |                     | }                                                      |     | 
+----+-------------------------------+---------------------+--------------------------------------------------------+-----+
| 2  | tenant-a                      | ovn-k8s-cni-overlay | {                                                      | 3m  | 
|    | localnet-ens9f0-1665          |                     |   "cniVersion": "1.1.0",                               |     | 
|    |                               |                     |   "mtu": 1500,                                         |     | 
|    |                               |                     |   "name": "cluster_udn_localnet-ens9f0-1665",          |     | 
|    |                               |                     |   "netAttachDefName": "tenant-a/localnet-ens9f0-1665", |     | 
|    |                               |                     |   "physicalNetworkName": "localnet-2",                 |     | 
|    |                               |                     |   "role": "secondary",                                 |     | 
|    |                               |                     |   "topology": "localnet",                              |     | 
|    |                               |                     |   "type": "ovn-k8s-cni-overlay"                        |     | 
|    |                               |                     | }                                                      |     | 
+----+-------------------------------+---------------------+--------------------------------------------------------+-----+
| 3  | tenant-b                      | ovn-k8s-cni-overlay | {                                                      | 3m  | 
|    | localnet-ens9f0-1665          |                     |   "cniVersion": "1.1.0",                               |     | 
|    |                               |                     |   "mtu": 1500,                                         |     | 
|    |                               |                     |   "name": "cluster_udn_localnet-ens9f0-1665",          |     | 
|    |                               |                     |   "netAttachDefName": "tenant-b/localnet-ens9f0-1665", |     | 
|    |                               |                     |   "physicalNetworkName": "localnet-2",                 |     | 
|    |                               |                     |   "role": "secondary",                                 |     | 
|    |                               |                     |   "topology": "localnet",                              |     | 
|    |                               |                     |   "type": "ovn-k8s-cni-overlay"                        |     | 
|    |                               |                     | }                                                      |     | 
+----+-------------------------------+---------------------+--------------------------------------------------------+-----+

======================================================================================
VirtualMachines using selected NetworkAttachmentDefinition objects and will be updated
======================================================================================


+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-----+
| ID | Virtual Machine | CPU | Memory | Disk          | Interface      | Status  | Restart Reqd | Migration Reqd | Live Migration | Age |
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-----+
| 1  | tenant-a        | N/A | 256Mi  | containerdisk | default (masq) | Running | ✗            | ✗              | ✓              | 42m | 
|    | alpine-a        |     |        | cloudinitdisk | net1           |         |              |                |                |     | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-----+
| 2  | tenant-a        | 1   | 4Gi    | rootdisk      | default (masq) | Running | ✗            | ✗              | ✗              | 42m | 
|    | c8kv-a          |     |        | day0          | net1           |         |              |                |                |     | 
|    |                 |     |        |               | net2           |         |              |                |                |     | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-----+
| 3  | tenant-a        | N/A | 4Gi    | rootdisk      | default (masq) | Running | ✗            | ✗              | ✓              | 42m | 
|    | fedora-a        |     |        | cloudinitdisk | net1           |         |              |                |                |     | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-----+
| 4  | tenant-b        | N/A | 256Mi  | containerdisk | default (masq) | Running | ✗            | ✗              | ✓              | 42m | 
|    | alpine-b        |     |        | cloudinitdisk | net1           |         |              |                |                |     | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-----+
| 5  | tenant-b        | N/A | 4Gi    | rootdisk      | default (masq) | Running | ✗            | ✗              | ✓              | 42m | 
|    | fedora-b        |     |        | cloudinitdisk | net1           |         |              |                |                |     | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-----+

+----+-------------+-------+-----+-------+----------------------------+------------------+------------------------------------------------------------+---------+-----+
| ID | VM Instance | Node  | CPU | Mem   | Disk                       | PVC              | Interface                                                  | State   | Age |
+----+-------------+-------+-----+-------+----------------------------+------------------+------------------------------------------------------------+---------+-----+
| 1  | tenant-a    | bm6-1 | 1   | 256Mi | containerdisk              | ---              | [default] 10.130.0.150 (pod:masq)                          | Running | 3m  | 
|    | alpine-a    |       |     |       | cloudinitdisk              | ---              | [net1] 64.64.64.152 (multus:tenant-a/localnet-ens9f0-1664) |         |     | 
+----+-------------+-------+-----+-------+----------------------------+------------------+------------------------------------------------------------+---------+-----+
| 2  | tenant-a    | bm6-1 | 1   | 4Gi   | rootdisk/vda - 10Gi        | c8kv-a           | [default] 10.130.0.152 (pod:masq)                          | Running | 3m  | 
|    | c8kv-a      |       |     |       | day0                       | ---              | [net1] --- (multus:tenant-a/localnet-ens9f0-1664)          |         |     | 
|    |             |       |     |       |                            |                  | [net2] --- (multus:tenant-a/localnet-ens9f0-1665)          |         |     | 
+----+-------------+-------+-----+-------+----------------------------+------------------+------------------------------------------------------------+---------+-----+
| 3  | tenant-a    | bm6-1 | 2   | 4Gi   | rootdisk/vda - 34144990004 | fedora9-rootdisk | [default] 10.130.0.153 (pod:masq)                          | Running | 3m  | 
|    | fedora-a    |       |     |       | cloudinitdisk              | ---              | [net1] 64.64.64.151 (multus:tenant-a/localnet-ens9f0-1664) |         |     | 
+----+-------------+-------+-----+-------+----------------------------+------------------+------------------------------------------------------------+---------+-----+
| 4  | tenant-b    | bm6-2 | 1   | 256Mi | containerdisk              | ---              | [default] 10.128.0.225 (pod:masq)                          | Running | 3m  | 
|    | alpine-b    |       |     |       | cloudinitdisk              | ---              | [net1] 65.65.65.152 (multus:tenant-b/localnet-ens9f0-1665) |         |     | 
+----+-------------+-------+-----+-------+----------------------------+------------------+------------------------------------------------------------+---------+-----+
| 5  | tenant-b    | bm6-3 | 2   | 4Gi   | rootdisk/vda - 34144990004 | fedora9-rootdisk | [default] 10.129.0.160 (pod:masq)                          | Running | 3m  | 
|    | fedora-b    |       |     |       | cloudinitdisk              | ---              | [net1] 65.65.65.151 (multus:tenant-b/localnet-ens9f0-1665) |         |     | 
+----+-------------+-------+-----+-------+----------------------------+------------------+------------------------------------------------------------+---------+-----+

+----+------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+-----+
| ID | Pod                          | Ready | Status  | Annotation         | Node  | IP           | Net | Restart | Age |
+----+------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+-----+
| 1  | tenant-a                     | 2/2   | Running | Initialized: ✓     | bm6-1 | 10.130.0.150 | 2   | 0       | 3m  | 
|    | virt-launcher-alpine-a-9t98z |       |         | PodScheduled: ✓    |       |              |     |         |     | 
|    |                              |       |         | ContainersReady: ✓ |       |              |     |         |     | 
|    |                              |       |         | Ready: ✓           |       |              |     |         |     | 
+----+------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+-----+
| 2  | tenant-a                     | 1/1   | Running | Initialized: ✓     | bm6-1 | 10.130.0.152 | 3   | 0       | 3m  | 
|    | virt-launcher-c8kv-a-2k9gc   |       |         | PodScheduled: ✓    |       |              |     |         |     | 
|    |                              |       |         | ContainersReady: ✓ |       |              |     |         |     | 
|    |                              |       |         | Ready: ✓           |       |              |     |         |     | 
+----+------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+-----+
| 3  | tenant-a                     | 1/1   | Running | Initialized: ✓     | bm6-1 | 10.130.0.153 | 2   | 0       | 3m  | 
|    | virt-launcher-fedora-a-rv6cm |       |         | PodScheduled: ✓    |       |              |     |         |     | 
|    |                              |       |         | ContainersReady: ✓ |       |              |     |         |     | 
|    |                              |       |         | Ready: ✓           |       |              |     |         |     | 
+----+------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+-----+
| 4  | tenant-b                     | 2/2   | Running | Initialized: ✓     | bm6-2 | 10.128.0.225 | 2   | 0       | 3m  | 
|    | virt-launcher-alpine-b-tvpvf |       |         | PodScheduled: ✓    |       |              |     |         |     | 
|    |                              |       |         | ContainersReady: ✓ |       |              |     |         |     | 
|    |                              |       |         | Ready: ✓           |       |              |     |         |     | 
+----+------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+-----+
| 5  | tenant-b                     | 1/1   | Running | Initialized: ✓     | bm6-3 | 10.129.0.160 | 2   | 0       | 3m  | 
|    | virt-launcher-fedora-b-npnbn |       |         | PodScheduled: ✓    |       |              |     |         |     | 
|    |                              |       |         | ContainersReady: ✓ |       |              |     |         |     | 
|    |                              |       |         | Ready: ✓           |       |              |     |         |     | 
+----+------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+-----+

=========================================
New Linux Bridge for upstream ens9f1.1664
=========================================

~~~
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: bridge-ens9f1-1664
spec:
  desiredState:
    interfaces:
    - bridge:
        options:
          stp:
            enabled: false
        port:
        - name: ens9f1.1664
      name: br-ens9f1-1664
      state: up
      type: linux-bridge
~~~

=========================================
New Linux Bridge for upstream ens9f1.1665
=========================================

~~~
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: bridge-ens9f1-1665
spec:
  desiredState:
    interfaces:
    - bridge:
        options:
          stp:
            enabled: false
        port:
        - name: ens9f1.1665
      name: br-ens9f1-1665
      state: up
      type: linux-bridge
~~~

==========================
CRD to delete linux bridge
==========================

~~~
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: bridge-ens9f1-1664
spec:
  desiredState:
    interfaces:
    - bridge:
        options:
          stp:
            enabled: false
        port:
        - name: ens9f1.1664
      name: br-ens9f1-1664
      state: absent
      type: linux-bridge
---
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: bridge-ens9f1-1665
spec:
  desiredState:
    interfaces:
    - bridge:
        options:
          stp:
            enabled: false
        port:
        - name: ens9f1.1665
      name: br-ens9f1-1665
      state: absent
      type: linux-bridge
~~~

=========================================
New Linux Bridge for upstream ens9f0.1664
=========================================

~~~
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: bridge-ens9f0-1664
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
      state: up
      type: linux-bridge
~~~

=========================================
New Linux Bridge for upstream ens9f0.1665
=========================================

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
      state: up
      type: linux-bridge
~~~

===================================================
New NetworkAttachmentDefinition connected to bridge
===================================================

~~~
apiVersion: k8s.cni.cncf.io/v1
kind: NetworkAttachmentDefinition
metadata:
  name: br-ens9f1-1664
  namespace: tenant-a
spec:
  config: |-
    {
      "cniVersion": "0.3.1",
      "type": "bridge",
      "name": "br-ens9f1-1664",
      "bridge": "br-ens9f1-1664",
      "ipam": {}
    }
---
apiVersion: k8s.cni.cncf.io/v1
kind: NetworkAttachmentDefinition
metadata:
  name: br-ens9f1-1665
  namespace: tenant-a
spec:
  config: |-
    {
      "cniVersion": "0.3.1",
      "type": "bridge",
      "name": "br-ens9f1-1665",
      "bridge": "br-ens9f1-1665",
      "ipam": {}
    }
---
apiVersion: k8s.cni.cncf.io/v1
kind: NetworkAttachmentDefinition
metadata:
  name: br-ens9f1-1665
  namespace: tenant-b
spec:
  config: |-
    {
      "cniVersion": "0.3.1",
      "type": "bridge",
      "name": "br-ens9f1-1665",
      "bridge": "br-ens9f1-1665",
      "ipam": {}
    }
~~~

Old nad to new nad mappings - that will drive virtual machine patching
~~~
{
    "tenant-a/localnet-ens9f0-1664": "tenant-a/br-ens9f1-1664",
    "tenant-a/localnet-ens9f0-1665": "tenant-a/br-ens9f1-1665",
    "tenant-b/localnet-ens9f0-1665": "tenant-b/br-ens9f1-1665"
}
~~~

=========================================================
New NetworkAttachmentDefinition connected to final bridge
=========================================================

~~~
apiVersion: k8s.cni.cncf.io/v1
kind: NetworkAttachmentDefinition
metadata:
  name: br-ens9f0-1664
  namespace: tenant-a
spec:
  config: |-
    {
      "cniVersion": "0.3.1",
      "type": "bridge",
      "name": "br-ens9f0-1664",
      "bridge": "br-ens9f0-1664",
      "ipam": {}
    }
---
apiVersion: k8s.cni.cncf.io/v1
kind: NetworkAttachmentDefinition
metadata:
  name: br-ens9f0-1665
  namespace: tenant-a
spec:
  config: |-
    {
      "cniVersion": "0.3.1",
      "type": "bridge",
      "name": "br-ens9f0-1665",
      "bridge": "br-ens9f0-1665",
      "ipam": {}
    }
---
apiVersion: k8s.cni.cncf.io/v1
kind: NetworkAttachmentDefinition
metadata:
  name: br-ens9f0-1665
  namespace: tenant-b
spec:
  config: |-
    {
      "cniVersion": "0.3.1",
      "type": "bridge",
      "name": "br-ens9f0-1665",
      "bridge": "br-ens9f0-1665",
      "ipam": {}
    }
~~~

1st bridge nad to final bridge nad mappings - that will drive final virtual machine patching
~~~
{
    "tenant-a/br-ens9f1-1664": "tenant-a/br-ens9f0-1664",
    "tenant-a/br-ens9f1-1665": "tenant-a/br-ens9f0-1665",
    "tenant-b/br-ens9f1-1665": "tenant-b/br-ens9f0-1665"
}
~~~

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

============================================
Step [2]: stop virtual machines (wait:False)
============================================

Condition: live migration not supported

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

=======================================
Step [3]: wait virtual machines stopped
=======================================

Condition: live migration not supported
Wait for VirtualMachine tenant-a/c8kv-a [timeout:60s] with {"status": "Stopped"}

=============================
Step [4]: create linux bridge
=============================


Create NodeNetworkConfigurationPolicy
-------------------------------------
- name: bridge-ens9f1-1664

~~~
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: bridge-ens9f1-1664
spec:
  desiredState:
    interfaces:
    - bridge:
        options:
          stp:
            enabled: false
        port:
        - name: ens9f1.1664
      name: br-ens9f1-1664
      state: up
      type: linux-bridge
~~~
NodeNetworkConfigurationPolicy [bridge-ens9f1-1664] created
Wait for NodeNetworkConfigurationPolicy bridge-ens9f1-1664 [timeout:60s]
Wait for NodeNetworkConfigurationPolicy bridge-ens9f1-1664 [timeout:180s] with {"status": "Available"}

Create NodeNetworkConfigurationPolicy
-------------------------------------
- name: bridge-ens9f1-1665

~~~
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: bridge-ens9f1-1665
spec:
  desiredState:
    interfaces:
    - bridge:
        options:
          stp:
            enabled: false
        port:
        - name: ens9f1.1665
      name: br-ens9f1-1665
      state: up
      type: linux-bridge
~~~
NodeNetworkConfigurationPolicy [bridge-ens9f1-1665] created
Wait for NodeNetworkConfigurationPolicy bridge-ens9f1-1665 [timeout:60s]
Wait for NodeNetworkConfigurationPolicy bridge-ens9f1-1665 [timeout:180s] with {"status": "Available"}

==================================
Step [5]: create linux bridge nads
==================================


~~~
apiVersion: k8s.cni.cncf.io/v1
kind: NetworkAttachmentDefinition
metadata:
  name: br-ens9f1-1664
  namespace: tenant-a
spec:
  config: |-
    {
      "cniVersion": "0.3.1",
      "type": "bridge",
      "name": "br-ens9f1-1664",
      "bridge": "br-ens9f1-1664",
      "ipam": {}
    }
~~~

Network attachment definition created

Wait for nad...

~~~
apiVersion: k8s.cni.cncf.io/v1
kind: NetworkAttachmentDefinition
metadata:
  name: br-ens9f1-1665
  namespace: tenant-a
spec:
  config: |-
    {
      "cniVersion": "0.3.1",
      "type": "bridge",
      "name": "br-ens9f1-1665",
      "bridge": "br-ens9f1-1665",
      "ipam": {}
    }
~~~

Network attachment definition created

Wait for nad...

~~~
apiVersion: k8s.cni.cncf.io/v1
kind: NetworkAttachmentDefinition
metadata:
  name: br-ens9f1-1665
  namespace: tenant-b
spec:
  config: |-
    {
      "cniVersion": "0.3.1",
      "type": "bridge",
      "name": "br-ens9f1-1665",
      "bridge": "br-ens9f1-1665",
      "ipam": {}
    }
~~~

Network attachment definition created

Wait for nad...

================================================
Step [6]: live patch virtual machines networking
================================================


Virtual Machines Network LivePlug Change
----------------------------------------
- virtual machine tenant-a/alpine-a
	running: True
	live migration supported: True
	restart required: False
	migration required: False
	tenant-a/localnet-ens9f0-1664 => tenant-a/br-ens9f1-1664
- virtual machine tenant-a/fedora-a
	running: True
	live migration supported: True
	restart required: False
	migration required: False
	tenant-a/localnet-ens9f0-1664 => tenant-a/br-ens9f1-1664
- virtual machine tenant-b/alpine-b
	running: True
	live migration supported: True
	restart required: False
	migration required: False
	tenant-b/localnet-ens9f0-1665 => tenant-b/br-ens9f1-1665
- virtual machine tenant-b/fedora-b
	running: True
	live migration supported: True
	restart required: False
	migration required: False
	tenant-b/localnet-ens9f0-1665 => tenant-b/br-ens9f1-1665

Current network for vm tenant-a/alpine-a
~~~
- name: default
  pod: {}
- multus:
    networkName: tenant-a/localnet-ens9f0-1664
  name: net1
~~~

New network for virtual machine tenant-a/alpine-a
~~~
- name: default
  pod: {}
- multus:
    networkName: tenant-a/br-ens9f1-1664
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
          networkName: tenant-a/br-ens9f1-1664
        name: net1
~~~

Virtual machine patched

Current network for vm tenant-a/fedora-a
~~~
- name: default
  pod: {}
- multus:
    networkName: tenant-a/localnet-ens9f0-1664
  name: net1
~~~

New network for virtual machine tenant-a/fedora-a
~~~
- name: default
  pod: {}
- multus:
    networkName: tenant-a/br-ens9f1-1664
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
          networkName: tenant-a/br-ens9f1-1664
        name: net1
~~~

Virtual machine patched

Current network for vm tenant-b/alpine-b
~~~
- name: default
  pod: {}
- multus:
    networkName: tenant-b/localnet-ens9f0-1665
  name: net1
~~~

New network for virtual machine tenant-b/alpine-b
~~~
- name: default
  pod: {}
- multus:
    networkName: tenant-b/br-ens9f1-1665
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
          networkName: tenant-b/br-ens9f1-1665
        name: net1
~~~

Virtual machine patched

Current network for vm tenant-b/fedora-b
~~~
- name: default
  pod: {}
- multus:
    networkName: tenant-b/localnet-ens9f0-1665
  name: net1
~~~

New network for virtual machine tenant-b/fedora-b
~~~
- name: default
  pod: {}
- multus:
    networkName: tenant-b/br-ens9f1-1665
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
          networkName: tenant-b/br-ens9f1-1665
        name: net1
~~~

Virtual machine patched
Getting vm launchers...
~~~
{
    "tenant-a/alpine-a": 0,
    "tenant-a/fedora-a": 0,
    "tenant-b/alpine-b": 0,
    "tenant-b/fedora-b": 0
}
~~~
Getting vm launchers...
~~~
{
    "tenant-a/alpine-a": 0,
    "tenant-a/fedora-a": 0,
    "tenant-b/alpine-b": 0,
    "tenant-b/fedora-b": 0
}
~~~
Getting vm launchers...
~~~
{
    "tenant-a/alpine-a": 0,
    "tenant-a/fedora-a": 0,
    "tenant-b/alpine-b": 0,
    "tenant-b/fedora-b": 0
}
~~~
Getting vm launchers...
~~~
{
    "tenant-a/alpine-a": 0,
    "tenant-a/fedora-a": 0,
    "tenant-b/alpine-b": 0,
    "tenant-b/fedora-b": 0
}
~~~
Getting vm launchers...
~~~
{
    "tenant-a/alpine-a": 0,
    "tenant-a/fedora-a": 1,
    "tenant-b/alpine-b": 0,
    "tenant-b/fedora-b": 1
}
~~~
tenant-a/fedora-a network migrated
tenant-b/fedora-b network migrated
Getting vm launchers...
~~~
{
    "tenant-a/alpine-a": 1,
    "tenant-a/fedora-a": 1,
    "tenant-b/alpine-b": 1,
    "tenant-b/fedora-b": 1
}
~~~
tenant-a/alpine-a network migrated
tenant-b/alpine-b network migrated
All virtual machines migrated

=========================================
Step [7]: clear virtual machine launchers
=========================================


Clean virtual machine launchers pod
-----------------------------------
- tenant-a/alpine-a

Delete Pod
----------
- namespace: tenant-a
- name: virt-launcher-alpine-a-9t98z
- deleted
Wait for no Pod tenant-a/virt-launcher-alpine-a-9t98z [timeout:60s]

Clean virtual machine launchers pod
-----------------------------------
- tenant-a/c8kv-a
[WARNING] no virtual machine launchers p

Clean virtual machine launchers pod
-----------------------------------
- tenant-a/fedora-a

Delete Pod
----------
- namespace: tenant-a
- name: virt-launcher-fedora-a-rv6cm
- deleted
Wait for no Pod tenant-a/virt-launcher-fedora-a-rv6cm [timeout:60s]

Clean virtual machine launchers pod
-----------------------------------
- tenant-b/alpine-b

Delete Pod
----------
- namespace: tenant-b
- name: virt-launcher-alpine-b-tvpvf
- deleted
Wait for no Pod tenant-b/virt-launcher-alpine-b-tvpvf [timeout:60s]

Clean virtual machine launchers pod
-----------------------------------
- tenant-b/fedora-b

Delete Pod
----------
- namespace: tenant-b
- name: virt-launcher-fedora-b-npnbn
- deleted
Wait for no Pod tenant-b/virt-launcher-fedora-b-npnbn [timeout:60s]

=====================
Step [8]: delete cudn
=====================


Delete ClusterUserDefinedNetwork
--------------------------------
- name: localnet-ens9f0-1664
- deleted
Wait for no ClusterUserDefinedNetwork localnet-ens9f0-1664 [timeout:60s]

Delete ClusterUserDefinedNetwork
--------------------------------
- name: localnet-ens9f0-1665
- deleted
Wait for no ClusterUserDefinedNetwork localnet-ens9f0-1665 [timeout:60s]

=============================
Step [9]: delete ovs localnet
=============================


Delete NodeNetworkConfigurationPolicy
-------------------------------------
- name: localnet-ens9f0-1664
- deleted
Wait for no NodeNetworkConfigurationPolicy localnet-ens9f0-1664 [timeout:60s]

Delete NodeNetworkConfigurationPolicy
-------------------------------------
- name: localnet-ens9f0-1665
- deleted
Wait for no NodeNetworkConfigurationPolicy localnet-ens9f0-1665 [timeout:60s]

Create NodeNetworkConfigurationPolicy
-------------------------------------
- name: delete-localnet-ens9f0-1664

~~~
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: delete-localnet-ens9f0-1664
spec:
  desiredState:
    interfaces:
    - bridge:
        allow-extra-patch-ports: true
        options:
          mcast-snooping-enable: true
          stp: false
        port:
        - name: ens9f0.1664
      name: ovs-localnet-1
      state: absent
      type: ovs-bridge
    ovn:
      bridge-mappings:
      - bridge: ovs-localnet-1
        localnet: localnet-1
        state: absent
~~~
NodeNetworkConfigurationPolicy [delete-localnet-ens9f0-1664] created
Wait for NodeNetworkConfigurationPolicy delete-localnet-ens9f0-1664 [timeout:60s]
Wait for NodeNetworkConfigurationPolicy delete-localnet-ens9f0-1664 [timeout:180s] with {"status": "Available"}

Create NodeNetworkConfigurationPolicy
-------------------------------------
- name: delete-localnet-ens9f0-1665

~~~
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: delete-localnet-ens9f0-1665
spec:
  desiredState:
    interfaces:
    - bridge:
        allow-extra-patch-ports: true
        options:
          mcast-snooping-enable: true
          stp: false
        port:
        - name: ens9f0.1665
      name: ovs-localnet-2
      state: absent
      type: ovs-bridge
    ovn:
      bridge-mappings:
      - bridge: ovs-localnet-2
        localnet: localnet-2
        state: absent
~~~
NodeNetworkConfigurationPolicy [delete-localnet-ens9f0-1665] created
Wait for NodeNetworkConfigurationPolicy delete-localnet-ens9f0-1665 [timeout:60s]
Wait for NodeNetworkConfigurationPolicy delete-localnet-ens9f0-1665 [timeout:180s] with {"status": "Available"}

Delete NodeNetworkConfigurationPolicy
-------------------------------------
- name: delete-localnet-ens9f0-1664
- deleted
Wait for no NodeNetworkConfigurationPolicy delete-localnet-ens9f0-1664 [timeout:60s]

Delete NodeNetworkConfigurationPolicy
-------------------------------------
- name: delete-localnet-ens9f0-1665
- deleted
Wait for no NodeNetworkConfigurationPolicy delete-localnet-ens9f0-1665 [timeout:60s]

==============================
Step [10]: create linux bridge
==============================


Create NodeNetworkConfigurationPolicy
-------------------------------------
- name: bridge-ens9f0-1664

~~~
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: bridge-ens9f0-1664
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
      state: up
      type: linux-bridge
~~~
NodeNetworkConfigurationPolicy [bridge-ens9f0-1664] created
Wait for NodeNetworkConfigurationPolicy bridge-ens9f0-1664 [timeout:60s]
Wait for NodeNetworkConfigurationPolicy bridge-ens9f0-1664 [timeout:180s] with {"status": "Available"}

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
      state: up
      type: linux-bridge
~~~
NodeNetworkConfigurationPolicy [bridge-ens9f0-1665] created
Wait for NodeNetworkConfigurationPolicy bridge-ens9f0-1665 [timeout:60s]
Wait for NodeNetworkConfigurationPolicy bridge-ens9f0-1665 [timeout:180s] with {"status": "Available"}

===================================
Step [11]: create linux bridge nads
===================================


~~~
apiVersion: k8s.cni.cncf.io/v1
kind: NetworkAttachmentDefinition
metadata:
  name: br-ens9f0-1664
  namespace: tenant-a
spec:
  config: |-
    {
      "cniVersion": "0.3.1",
      "type": "bridge",
      "name": "br-ens9f0-1664",
      "bridge": "br-ens9f0-1664",
      "ipam": {}
    }
~~~

Network attachment definition created

Wait for nad...

~~~
apiVersion: k8s.cni.cncf.io/v1
kind: NetworkAttachmentDefinition
metadata:
  name: br-ens9f0-1665
  namespace: tenant-a
spec:
  config: |-
    {
      "cniVersion": "0.3.1",
      "type": "bridge",
      "name": "br-ens9f0-1665",
      "bridge": "br-ens9f0-1665",
      "ipam": {}
    }
~~~

Network attachment definition created

Wait for nad...

~~~
apiVersion: k8s.cni.cncf.io/v1
kind: NetworkAttachmentDefinition
metadata:
  name: br-ens9f0-1665
  namespace: tenant-b
spec:
  config: |-
    {
      "cniVersion": "0.3.1",
      "type": "bridge",
      "name": "br-ens9f0-1665",
      "bridge": "br-ens9f0-1665",
      "ipam": {}
    }
~~~

Network attachment definition created

Wait for nad...

=================================================
Step [12]: live patch virtual machines networking
=================================================


Virtual Machines Network LivePlug Change
----------------------------------------
- virtual machine tenant-a/alpine-a
	running: True
	live migration supported: True
	restart required: False
	migration required: False
	tenant-a/localnet-ens9f0-1664 => tenant-a/br-ens9f0-1664
- virtual machine tenant-a/fedora-a
	running: True
	live migration supported: True
	restart required: False
	migration required: False
	tenant-a/localnet-ens9f0-1664 => tenant-a/br-ens9f0-1664
- virtual machine tenant-b/alpine-b
	running: True
	live migration supported: True
	restart required: False
	migration required: False
	tenant-b/localnet-ens9f0-1665 => tenant-b/br-ens9f0-1665
- virtual machine tenant-b/fedora-b
	running: True
	live migration supported: True
	restart required: False
	migration required: False
	tenant-b/localnet-ens9f0-1665 => tenant-b/br-ens9f0-1665

Current network for vm tenant-a/alpine-a
~~~
- name: default
  pod: {}
- multus:
    networkName: tenant-a/localnet-ens9f0-1664
  name: net1
~~~

New network for virtual machine tenant-a/alpine-a
~~~
- name: default
  pod: {}
- multus:
    networkName: tenant-a/br-ens9f0-1664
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
          networkName: tenant-a/br-ens9f0-1664
        name: net1
~~~

Virtual machine patched

Current network for vm tenant-a/fedora-a
~~~
- name: default
  pod: {}
- multus:
    networkName: tenant-a/localnet-ens9f0-1664
  name: net1
~~~

New network for virtual machine tenant-a/fedora-a
~~~
- name: default
  pod: {}
- multus:
    networkName: tenant-a/br-ens9f0-1664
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
          networkName: tenant-a/br-ens9f0-1664
        name: net1
~~~

Virtual machine patched

Current network for vm tenant-b/alpine-b
~~~
- name: default
  pod: {}
- multus:
    networkName: tenant-b/localnet-ens9f0-1665
  name: net1
~~~

New network for virtual machine tenant-b/alpine-b
~~~
- name: default
  pod: {}
- multus:
    networkName: tenant-b/br-ens9f0-1665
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
          networkName: tenant-b/br-ens9f0-1665
        name: net1
~~~

Virtual machine patched

Current network for vm tenant-b/fedora-b
~~~
- name: default
  pod: {}
- multus:
    networkName: tenant-b/localnet-ens9f0-1665
  name: net1
~~~

New network for virtual machine tenant-b/fedora-b
~~~
- name: default
  pod: {}
- multus:
    networkName: tenant-b/br-ens9f0-1665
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
          networkName: tenant-b/br-ens9f0-1665
        name: net1
~~~

Virtual machine patched
Getting vm launchers...
~~~
{
    "tenant-a/alpine-a": 0,
    "tenant-a/fedora-a": 0,
    "tenant-b/alpine-b": 0,
    "tenant-b/fedora-b": 0
}
~~~
Getting vm launchers...
~~~
{
    "tenant-a/alpine-a": 0,
    "tenant-a/fedora-a": 0,
    "tenant-b/alpine-b": 0,
    "tenant-b/fedora-b": 0
}
~~~
Getting vm launchers...
~~~
{
    "tenant-a/alpine-a": 0,
    "tenant-a/fedora-a": 0,
    "tenant-b/alpine-b": 0,
    "tenant-b/fedora-b": 0
}
~~~
Getting vm launchers...
~~~
{
    "tenant-a/alpine-a": 0,
    "tenant-a/fedora-a": 0,
    "tenant-b/alpine-b": 0,
    "tenant-b/fedora-b": 0
}
~~~
Getting vm launchers...
~~~
{
    "tenant-a/alpine-a": 0,
    "tenant-a/fedora-a": 0,
    "tenant-b/alpine-b": 0,
    "tenant-b/fedora-b": 0
}
~~~
Getting vm launchers...
~~~
{
    "tenant-a/alpine-a": 0,
    "tenant-a/fedora-a": 0,
    "tenant-b/alpine-b": 0,
    "tenant-b/fedora-b": 0
}
~~~
Getting vm launchers...
~~~
{
    "tenant-a/alpine-a": 0,
    "tenant-a/fedora-a": 1,
    "tenant-b/alpine-b": 0,
    "tenant-b/fedora-b": 0
}
~~~
tenant-a/fedora-a network migrated
Getting vm launchers...
~~~
{
    "tenant-a/alpine-a": 1,
    "tenant-a/fedora-a": 1,
    "tenant-b/alpine-b": 1,
    "tenant-b/fedora-b": 0
}
~~~
tenant-a/alpine-a network migrated
tenant-b/alpine-b network migrated
Getting vm launchers...
~~~
{
    "tenant-a/alpine-a": 1,
    "tenant-a/fedora-a": 1,
    "tenant-b/alpine-b": 1,
    "tenant-b/fedora-b": 0
}
~~~
Getting vm launchers...
~~~
{
    "tenant-a/alpine-a": 1,
    "tenant-a/fedora-a": 1,
    "tenant-b/alpine-b": 1,
    "tenant-b/fedora-b": 1
}
~~~
tenant-b/fedora-b network migrated
All virtual machines migrated

==========================================
Step [13]: clear virtual machine launchers
==========================================


Clean virtual machine launchers pod
-----------------------------------
- tenant-a/alpine-a

Delete Pod
----------
- namespace: tenant-a
- name: virt-launcher-alpine-a-g7sqx
- deleted
Wait for no Pod tenant-a/virt-launcher-alpine-a-g7sqx [timeout:60s]

Clean virtual machine launchers pod
-----------------------------------
- tenant-a/c8kv-a
[WARNING] no virtual machine launchers p

Clean virtual machine launchers pod
-----------------------------------
- tenant-a/fedora-a

Delete Pod
----------
- namespace: tenant-a
- name: virt-launcher-fedora-a-l57q8
- deleted
Wait for no Pod tenant-a/virt-launcher-fedora-a-l57q8 [timeout:60s]

Clean virtual machine launchers pod
-----------------------------------
- tenant-b/alpine-b

Delete Pod
----------
- namespace: tenant-b
- name: virt-launcher-alpine-b-qd9jv
- deleted
Wait for no Pod tenant-b/virt-launcher-alpine-b-qd9jv [timeout:60s]

Clean virtual machine launchers pod
-----------------------------------
- tenant-b/fedora-b

Delete Pod
----------
- namespace: tenant-b
- name: virt-launcher-fedora-b-nxzz6
- deleted
Wait for no Pod tenant-b/virt-launcher-fedora-b-nxzz6 [timeout:60s]

============================================
Step [14]: patch virtual machines networking
============================================


Virtual Machine Network Change
------------------------------
- virtual machine tenant-a/c8kv-a
- source tenant-a/localnet-ens9f0-1664
- destination: tenant-a/br-ens9f0-1664

Current network
~~~
- name: default
  pod: {}
- multus:
    networkName: tenant-a/localnet-ens9f0-1664
  name: net1
- multus:
    networkName: tenant-a/localnet-ens9f0-1665
  name: net2
~~~

New network
~~~
- name: default
  pod: {}
- multus:
    networkName: tenant-a/br-ens9f0-1664
  name: net1
- multus:
    networkName: tenant-a/localnet-ens9f0-1665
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
          networkName: tenant-a/br-ens9f0-1664
        name: net1
      - multus:
          networkName: tenant-a/localnet-ens9f0-1665
        name: net2
~~~

Virtual machine patched

Virtual Machine Network Change
------------------------------
- virtual machine tenant-a/c8kv-a
- source tenant-a/localnet-ens9f0-1665
- destination: tenant-a/br-ens9f0-1665

Current network
~~~
- name: default
  pod: {}
- multus:
    networkName: tenant-a/br-ens9f0-1664
  name: net1
- multus:
    networkName: tenant-a/localnet-ens9f0-1665
  name: net2
~~~

New network
~~~
- name: default
  pod: {}
- multus:
    networkName: tenant-a/br-ens9f0-1664
  name: net1
- multus:
    networkName: tenant-a/br-ens9f0-1665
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
          networkName: tenant-a/br-ens9f0-1664
        name: net1
      - multus:
          networkName: tenant-a/br-ens9f0-1665
        name: net2
~~~

Virtual machine patched

==============================================
Step [15]: start virtual machines (wait:False)
==============================================

Condition: live migration not supported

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

========================================
Step [16]: wait virtual machines running
========================================

Condition: live migration not supported
Wait for VirtualMachine tenant-a/c8kv-a [timeout:60s] with {"status": "Running"}

=================================
Step [17]: delete bridge via nncp
=================================


Delete NodeNetworkConfigurationPolicy
-------------------------------------
- name: bridge-ens9f1-1664
- deleted
Wait for no NodeNetworkConfigurationPolicy bridge-ens9f1-1664 [timeout:60s]

Delete NodeNetworkConfigurationPolicy
-------------------------------------
- name: bridge-ens9f1-1665
- deleted
Wait for no NodeNetworkConfigurationPolicy bridge-ens9f1-1665 [timeout:60s]

Create NodeNetworkConfigurationPolicy
-------------------------------------
- name: bridge-ens9f1-1664

~~~
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: bridge-ens9f1-1664
spec:
  desiredState:
    interfaces:
    - bridge:
        options:
          stp:
            enabled: false
        port:
        - name: ens9f1.1664
      name: br-ens9f1-1664
      state: absent
      type: linux-bridge
~~~
NodeNetworkConfigurationPolicy [bridge-ens9f1-1664] created
Wait for NodeNetworkConfigurationPolicy bridge-ens9f1-1664 [timeout:60s]
Wait for NodeNetworkConfigurationPolicy bridge-ens9f1-1664 [timeout:180s] with {"status": "Available"}

Create NodeNetworkConfigurationPolicy
-------------------------------------
- name: bridge-ens9f1-1665

~~~
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: bridge-ens9f1-1665
spec:
  desiredState:
    interfaces:
    - bridge:
        options:
          stp:
            enabled: false
        port:
        - name: ens9f1.1665
      name: br-ens9f1-1665
      state: absent
      type: linux-bridge
~~~
NodeNetworkConfigurationPolicy [bridge-ens9f1-1665] created
Wait for NodeNetworkConfigurationPolicy bridge-ens9f1-1665 [timeout:60s]
Wait for NodeNetworkConfigurationPolicy bridge-ens9f1-1665 [timeout:180s] with {"status": "Available"}

Delete NodeNetworkConfigurationPolicy
-------------------------------------
- name: bridge-ens9f1-1664
- deleted
Wait for no NodeNetworkConfigurationPolicy bridge-ens9f1-1664 [timeout:60s]

Delete NodeNetworkConfigurationPolicy
-------------------------------------
- name: bridge-ens9f1-1665
- deleted
Wait for no NodeNetworkConfigurationPolicy bridge-ens9f1-1665 [timeout:60s]

============================
Step [18]: delete bridge nad
============================


Delete Network Attachment Definition
------------------------------------
- namespace: tenant-a
- name: localnet-ens9f0-1664
- already deleted

Delete Network Attachment Definition
------------------------------------
- namespace: tenant-a
- name: localnet-ens9f0-1665
- already deleted

Delete Network Attachment Definition
------------------------------------
- namespace: tenant-b
- name: localnet-ens9f0-1665
- already deleted

=======
Summary
=======


+----+----------------------------------------+----------+
| ID | Title                                  | Duration |
+----+----------------------------------------+----------+
| 1  | clear virtual machine launchers        | 00:01    | 
| 2  | stop virtual machines (wait:False)     | 00:00    | 
| 3  | wait virtual machines stopped          | 00:11    | 
| 4  | create linux bridge                    | 00:31    | 
| 5  | create linux bridge nads               | 00:01    | 
| 6  | live patch virtual machines networking | 00:27    | 
| 7  | clear virtual machine launchers        | 00:02    | 
| 8  | delete cudn                            | 00:00    | 
| 9  | delete ovs localnet                    | 00:33    | 
| 10 | create linux bridge                    | 00:32    | 
| 11 | create linux bridge nads               | 00:00    | 
| 12 | live patch virtual machines networking | 00:38    | 
| 13 | clear virtual machine launchers        | 00:03    | 
| 14 | patch virtual machines networking      | 00:00    | 
| 15 | start virtual machines (wait:False)    | 00:01    | 
| 16 | wait virtual machines running          | 00:05    | 
| 17 | delete bridge via nncp                 | 00:33    | 
| 18 | delete bridge nad                      | 00:00    | 
+----+----------------------------------------+----------+

+----+---------+-----------------+---------------------+---------+---------+--------------+
| ID | Target  | Scope           | Workflow            | Changes | Success | Duration [s] |
+----+---------+-----------------+---------------------+---------+---------+--------------+
| 1  | ocp:bm6 | ocp-net-migrate | create lnet-to-lb-d | 44      | ✓       | 222          | 
+----+---------+-----------------+---------------------+---------+---------+--------------+
```