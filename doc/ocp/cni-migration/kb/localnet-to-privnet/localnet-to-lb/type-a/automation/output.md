```
# iserver set ocp task --cluster bm4 --filename .\tasks\net-migrate\type_a.json --no-confirm

OpenShift Workflow - Network Migration - Type A
===============================================

OpenShift Cluster: bm6

========================================================================================
Localnet ovs instances associated with user-provided upstreams: ens9f0.1664, ens9f0.1665
========================================================================================


+----+-----------------------------------+-----------+------------------------+--------------------------------------------+
| ID | Node Network Configuration Policy | Status    | Reason                 | Spec                                       |
+----+-----------------------------------+-----------+------------------------+--------------------------------------------+
| 1  | localnet-vlan1664                 | Available | SuccessfullyConfigured | {                                          | 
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
| 2  | localnet-vlan1665                 | Available | SuccessfullyConfigured | {                                          | 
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
  name: delete-localnet-vlan1664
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
  name: delete-localnet-vlan1665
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


+----+--------+---+---+----------+--------+
| ID | CUDN   | C | P | Topology | Subnet |
+----+--------+---+---+----------+--------+
| 1  | cudn-1 | ✓ |   | Localnet | ---    | 
| 2  | cudn-2 | ✓ |   | Localnet | ---    | 
+----+--------+---+---+----------+--------+

================================================================================================================
ClusterUserDefinedNetwork owned NetworkAttachmentDefinition objects - they will disappear when cudn gets deleted
================================================================================================================


+----+-------------------------------+---------------------+------------------------------------------+-------+
| ID | Network Attachment Definition | Type                | Config                                   | Age   |
+----+-------------------------------+---------------------+------------------------------------------+-------+
| 1  | tenant-a                      | ovn-k8s-cni-overlay | {                                        | 1h16m | 
|    | cudn-1                        |                     |   "cniVersion": "1.1.0",                 |       | 
|    |                               |                     |   "mtu": 1500,                           |       | 
|    |                               |                     |   "name": "cluster_udn_cudn-1",          |       | 
|    |                               |                     |   "netAttachDefName": "tenant-a/cudn-1", |       | 
|    |                               |                     |   "physicalNetworkName": "localnet-1",   |       | 
|    |                               |                     |   "role": "secondary",                   |       | 
|    |                               |                     |   "topology": "localnet",                |       | 
|    |                               |                     |   "type": "ovn-k8s-cni-overlay"          |       | 
|    |                               |                     | }                                        |       | 
+----+-------------------------------+---------------------+------------------------------------------+-------+
| 2  | tenant-a                      | ovn-k8s-cni-overlay | {                                        | 1h16m | 
|    | cudn-2                        |                     |   "cniVersion": "1.1.0",                 |       | 
|    |                               |                     |   "mtu": 1500,                           |       | 
|    |                               |                     |   "name": "cluster_udn_cudn-2",          |       | 
|    |                               |                     |   "netAttachDefName": "tenant-a/cudn-2", |       | 
|    |                               |                     |   "physicalNetworkName": "localnet-2",   |       | 
|    |                               |                     |   "role": "secondary",                   |       | 
|    |                               |                     |   "topology": "localnet",                |       | 
|    |                               |                     |   "type": "ovn-k8s-cni-overlay"          |       | 
|    |                               |                     | }                                        |       | 
+----+-------------------------------+---------------------+------------------------------------------+-------+
| 3  | tenant-b                      | ovn-k8s-cni-overlay | {                                        | 1h16m | 
|    | cudn-2                        |                     |   "cniVersion": "1.1.0",                 |       | 
|    |                               |                     |   "mtu": 1500,                           |       | 
|    |                               |                     |   "name": "cluster_udn_cudn-2",          |       | 
|    |                               |                     |   "netAttachDefName": "tenant-b/cudn-2", |       | 
|    |                               |                     |   "physicalNetworkName": "localnet-2",   |       | 
|    |                               |                     |   "role": "secondary",                   |       | 
|    |                               |                     |   "topology": "localnet",                |       | 
|    |                               |                     |   "type": "ovn-k8s-cni-overlay"          |       | 
|    |                               |                     | }                                        |       | 
+----+-------------------------------+---------------------+------------------------------------------+-------+

======================================================================================
VirtualMachines using selected NetworkAttachmentDefinition objects and will be updated
======================================================================================


+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+------+
| ID | Virtual Machine | CPU | Memory | Disk          | Interface      | Status  | Restart Reqd | Migration Reqd | Live Migration | Age  |
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+------+
| 1  | tenant-a        | N/A | 256Mi  | containerdisk | default (masq) | Running | ✗            | ✗              | ✓              | 1h6m | 
|    | alpine-a        |     |        | cloudinitdisk | net1           |         |              |                |                |      | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+------+
| 2  | tenant-a        | 1   | 4Gi    | rootdisk      | default (masq) | Running | ✗            | ✗              | ✗              | 1h2m | 
|    | c8kv-a          |     |        | day0          | net1           |         |              |                |                |      | 
|    |                 |     |        |               | net2           |         |              |                |                |      | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+------+
| 3  | tenant-a        | N/A | 4Gi    | rootdisk      | default (masq) | Running | ✗            | ✗              | ✗              | 1h5m | 
|    | fedora-a        |     |        | cloudinitdisk | net1           |         |              |                |                |      | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+------+
| 4  | tenant-b        | N/A | 256Mi  | containerdisk | default (masq) | Running | ✗            | ✗              | ✓              | 1h6m | 
|    | alpine-b        |     |        | cloudinitdisk | net1           |         |              |                |                |      | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+------+
| 5  | tenant-b        | N/A | 4Gi    | rootdisk      | default (masq) | Running | ✗            | ✗              | ✗              | 1h5m | 
|    | fedora-b        |     |        | cloudinitdisk | net1           |         |              |                |                |      | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+------+

+----+-------------+-------+-----+-------+---------------------+------------------+-------------------------------------+---------+------+
| ID | VM Instance | Node  | CPU | Mem   | Disk                | PVC              | Interface                           | State   | Age  |
+----+-------------+-------+-----+-------+---------------------+------------------+-------------------------------------+---------+------+
| 1  | tenant-a    | bm6-1 | 1   | 256Mi | containerdisk       | ---              | [default] 10.130.0.87 (pod:masq)    | Running | 1h6m | 
|    | alpine-a    |       |     |       | cloudinitdisk       | ---              | [net1] 64.64.64.152 (multus:cudn-1) |         |      | 
+----+-------------+-------+-----+-------+---------------------+------------------+-------------------------------------+---------+------+
| 2  | tenant-a    | bm6-1 | 1   | 4Gi   | rootdisk/vda - 10Gi | c8kv-a           | [default] 10.130.0.93 (pod:masq)    | Running | 1h2m | 
|    | c8kv-a      |       |     |       | day0                | ---              | [net1] --- (multus:tenant-a/cudn-1) |         |      | 
|    |             |       |     |       |                     |                  | [net2] --- (multus:tenant-a/cudn-2) |         |      | 
+----+-------------+-------+-----+-------+---------------------+------------------+-------------------------------------+---------+------+
| 3  | tenant-a    | bm6-1 | 2   | 4Gi   | rootdisk/vda - 30Gi | fedora9-rootdisk | [default] 10.130.0.90 (pod:masq)    | Running | 1h5m | 
|    | fedora-a    |       |     |       | cloudinitdisk       | ---              | [net1] 64.64.64.151 (multus:cudn-1) |         |      | 
+----+-------------+-------+-----+-------+---------------------+------------------+-------------------------------------+---------+------+
| 4  | tenant-b    | bm6-1 | 1   | 256Mi | containerdisk       | ---              | [default] 10.130.0.88 (pod:masq)    | Running | 1h6m | 
|    | alpine-b    |       |     |       | cloudinitdisk       | ---              | [net1] 65.65.65.152 (multus:cudn-2) |         |      | 
+----+-------------+-------+-----+-------+---------------------+------------------+-------------------------------------+---------+------+
| 5  | tenant-b    | bm6-3 | 2   | 4Gi   | rootdisk/vda - 30Gi | fedora9-rootdisk | [default] 10.129.0.134 (pod:masq)   | Running | 1h5m | 
|    | fedora-b    |       |     |       | cloudinitdisk       | ---              | [net1] 65.65.65.151 (multus:cudn-2) |         |      | 
+----+-------------+-------+-----+-------+---------------------+------------------+-------------------------------------+---------+------+

+----+------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+------+
| ID | Pod                          | Ready | Status  | Annotation         | Node  | IP           | Net | Restart | Age  |
+----+------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+------+
| 1  | tenant-a                     | 2/2   | Running | Initialized: ✓     | bm6-1 | 10.130.0.87  | 2   | 0       | 1h6m | 
|    | virt-launcher-alpine-a-zl7fk |       |         | PodScheduled: ✓    |       |              |     |         |      | 
|    |                              |       |         | ContainersReady: ✓ |       |              |     |         |      | 
|    |                              |       |         | Ready: ✓           |       |              |     |         |      | 
+----+------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+------+
| 2  | tenant-a                     | 1/1   | Running | Initialized: ✓     | bm6-1 | 10.130.0.93  | 3   | 0       | 1h2m | 
|    | virt-launcher-c8kv-a-tpjv6   |       |         | PodScheduled: ✓    |       |              |     |         |      | 
|    |                              |       |         | ContainersReady: ✓ |       |              |     |         |      | 
|    |                              |       |         | Ready: ✓           |       |              |     |         |      | 
+----+------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+------+
| 3  | tenant-a                     | 1/1   | Running | Initialized: ✓     | bm6-1 | 10.130.0.90  | 2   | 0       | 1h5m | 
|    | virt-launcher-fedora-a-7hk4k |       |         | PodScheduled: ✓    |       |              |     |         |      | 
|    |                              |       |         | ContainersReady: ✓ |       |              |     |         |      | 
|    |                              |       |         | Ready: ✓           |       |              |     |         |      | 
+----+------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+------+
| 4  | tenant-b                     | 2/2   | Running | Initialized: ✓     | bm6-1 | 10.130.0.88  | 2   | 0       | 1h6m | 
|    | virt-launcher-alpine-b-bvldr |       |         | PodScheduled: ✓    |       |              |     |         |      | 
|    |                              |       |         | ContainersReady: ✓ |       |              |     |         |      | 
|    |                              |       |         | Ready: ✓           |       |              |     |         |      | 
+----+------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+------+
| 5  | tenant-b                     | 1/1   | Running | Initialized: ✓     | bm6-3 | 10.129.0.134 | 2   | 0       | 1h5m | 
|    | virt-launcher-fedora-b-7snvj |       |         | PodScheduled: ✓    |       |              |     |         |      | 
|    |                              |       |         | ContainersReady: ✓ |       |              |     |         |      | 
|    |                              |       |         | Ready: ✓           |       |              |     |         |      | 
+----+------------------------------+-------+---------+--------------------+-------+--------------+-----+---------+------+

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

Old nad to new nad mappings - that will drive virtual machine patching
~~~
{
    "tenant-a/cudn-1": "tenant-a/br-ens9f0-1664",
    "tenant-a/cudn-2": "tenant-a/br-ens9f0-1665",
    "tenant-b/cudn-2": "tenant-b/br-ens9f0-1665"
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
Step [3]: wait virtual machines stopped
=======================================

Wait for VirtualMachine tenant-a/alpine-a [timeout:60s] with {"status": "Stopped"}
Wait for VirtualMachine tenant-a/c8kv-a [timeout:60s] with {"status": "Stopped"}
Wait for VirtualMachine tenant-a/fedora-a [timeout:60s] with {"status": "Stopped"}
Wait for VirtualMachine tenant-b/alpine-b [timeout:60s] with {"status": "Stopped"}
Wait for VirtualMachine tenant-b/fedora-b [timeout:60s] with {"status": "Stopped"}

=====================
Step [4]: delete cudn
=====================


Delete ClusterUserDefinedNetwork
--------------------------------
- name: cudn-1
- deleted
Wait for no ClusterUserDefinedNetwork cudn-1 [timeout:60s]

Delete ClusterUserDefinedNetwork
--------------------------------
- name: cudn-2
- deleted
Wait for no ClusterUserDefinedNetwork cudn-2 [timeout:60s]

=============================
Step [5]: delete ovs localnet
=============================


Delete NodeNetworkConfigurationPolicy
-------------------------------------
- name: localnet-vlan1664
- deleted
Wait for no NodeNetworkConfigurationPolicy localnet-vlan1664 [timeout:60s]

Delete NodeNetworkConfigurationPolicy
-------------------------------------
- name: localnet-vlan1665
- deleted
Wait for no NodeNetworkConfigurationPolicy localnet-vlan1665 [timeout:60s]

Create NodeNetworkConfigurationPolicy
-------------------------------------
- name: delete-localnet-vlan1664

~~~
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: delete-localnet-vlan1664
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
NodeNetworkConfigurationPolicy [delete-localnet-vlan1664] created
Wait for NodeNetworkConfigurationPolicy delete-localnet-vlan1664 [timeout:60s]
Wait for NodeNetworkConfigurationPolicy delete-localnet-vlan1664 [timeout:180s] with {"status": "Available"}

Create NodeNetworkConfigurationPolicy
-------------------------------------
- name: delete-localnet-vlan1665

~~~
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: delete-localnet-vlan1665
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
NodeNetworkConfigurationPolicy [delete-localnet-vlan1665] created
Wait for NodeNetworkConfigurationPolicy delete-localnet-vlan1665 [timeout:60s]
Wait for NodeNetworkConfigurationPolicy delete-localnet-vlan1665 [timeout:180s] with {"status": "Available"}

Delete NodeNetworkConfigurationPolicy
-------------------------------------
- name: delete-localnet-vlan1664
- deleted
Wait for no NodeNetworkConfigurationPolicy delete-localnet-vlan1664 [timeout:60s]

Delete NodeNetworkConfigurationPolicy
-------------------------------------
- name: delete-localnet-vlan1665
- deleted
Wait for no NodeNetworkConfigurationPolicy delete-localnet-vlan1665 [timeout:60s]

=============================
Step [6]: create linux bridge
=============================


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

==================================
Step [7]: create linux bridge nads
==================================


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

===========================================
Step [8]: patch virtual machines networking
===========================================


Virtual Machine Network Change
------------------------------
- virtual machine tenant-a/alpine-a
- source tenant-a/cudn-1
- destination: tenant-a/br-ens9f0-1664

Current network
~~~
- name: default
  pod: {}
- multus:
    networkName: cudn-1
  name: net1
~~~

New network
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

Virtual Machine Network Change
------------------------------
- virtual machine tenant-a/c8kv-a
- source tenant-a/cudn-1
- destination: tenant-a/br-ens9f0-1664

Current network
~~~
- name: default
  pod: {}
- multus:
    networkName: tenant-a/cudn-1
  name: net1
- multus:
    networkName: tenant-a/cudn-2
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
    networkName: tenant-a/cudn-2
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
          networkName: tenant-a/cudn-2
        name: net2
~~~

Virtual machine patched

Virtual Machine Network Change
------------------------------
- virtual machine tenant-a/c8kv-a
- source tenant-a/cudn-2
- destination: tenant-a/br-ens9f0-1665

Current network
~~~
- name: default
  pod: {}
- multus:
    networkName: tenant-a/br-ens9f0-1664
  name: net1
- multus:
    networkName: tenant-a/cudn-2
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

Virtual Machine Network Change
------------------------------
- virtual machine tenant-a/fedora-a
- source tenant-a/cudn-1
- destination: tenant-a/br-ens9f0-1664

Current network
~~~
- name: default
  pod: {}
- multus:
    networkName: cudn-1
  name: net1
~~~

New network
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

Virtual Machine Network Change
------------------------------
- virtual machine tenant-b/alpine-b
- source tenant-b/cudn-2
- destination: tenant-b/br-ens9f0-1665

Current network
~~~
- name: default
  pod: {}
- multus:
    networkName: cudn-2
  name: net1
~~~

New network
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

Virtual Machine Network Change
------------------------------
- virtual machine tenant-b/fedora-b
- source tenant-b/cudn-2
- destination: tenant-b/br-ens9f0-1665

Current network
~~~
- name: default
  pod: {}
- multus:
    networkName: cudn-2
  name: net1
~~~

New network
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

=============================================
Step [9]: start virtual machines (wait:False)
=============================================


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

========================================
Step [10]: wait virtual machines running
========================================

Wait for VirtualMachine tenant-a/alpine-a [timeout:60s] with {"status": "Running"}
Wait for VirtualMachine tenant-a/c8kv-a [timeout:60s] with {"status": "Running"}
Wait for VirtualMachine tenant-a/fedora-a [timeout:60s] with {"status": "Running"}
Wait for VirtualMachine tenant-b/alpine-b [timeout:60s] with {"status": "Running"}
Wait for VirtualMachine tenant-b/fedora-b [timeout:60s] with {"status": "Running"}

=======
Summary
=======


+----+-------------------------------------+----------+
| ID | Title                               | Duration |
+----+-------------------------------------+----------+
| 1  | clear virtual machine launchers     | 00:02    | 
| 2  | stop virtual machines (wait:False)  | 00:02    | 
| 3  | wait virtual machines stopped       | 00:11    | 
| 4  | delete cudn                         | 00:01    | 
| 5  | delete ovs localnet                 | 00:33    | 
| 6  | create linux bridge                 | 00:31    | 
| 7  | create linux bridge nads            | 00:01    | 
| 8  | patch virtual machines networking   | 00:04    | 
| 9  | start virtual machines (wait:False) | 00:03    | 
| 10 | wait virtual machines running       | 01:17    | 
+----+-------------------------------------+----------+

+----+---------+-----------------+---------------------+---------+---------+--------------+
| ID | Target  | Scope           | Workflow            | Changes | Success | Duration [s] |
+----+---------+-----------------+---------------------+---------+---------+--------------+
| 1  | ocp:bm6 | ocp-net-migrate | create lnet-to-lb-a | 29      | ✓       | 169          | 
+----+---------+-----------------+---------------------+---------+---------+--------------+
```