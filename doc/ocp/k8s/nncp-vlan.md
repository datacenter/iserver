# NodeNetworkConfiguratioPolicy - Inteface VLAN

[[Back]](./README.md)

## Task

```json
[
    {
        "k8s": {
            "nncp-vlan": {
                "policy": "vlan-666",
                "interface": "eno6",
                "vlan": 666
            }
        }
    }
]
```

## Outcome

```yaml
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: vlan-666
spec:
  desiredState:
    interfaces:
    - name: eno6.666
      state: up
      type: vlan
      vlan:
        base-iface: eno6
        id: 666
```

```
$ ip a l eno6.666
10083: eno6.666@eno6: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    link/ether aa:aa:aa:aa:aa:aa brd ff:ff:ff:ff:ff:ff
```

## Create workflow

```
Kubernetes Workflow - Node Network Configuration Policy (NNCP) - Create
=======================================================================

OpenShift Cluster: bm2

Create NodeNetworkConfigurationPolicy
-------------------------------------
- name: vlan-666

~~~
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: vlan-666
spec:
  desiredState:
    interfaces:
    - name: eno6.666
      state: up
      type: vlan
      vlan:
        base-iface: eno6
        id: 666
~~~
NodeNetworkConfigurationPolicy [vlan-666] created
Wait for NodeNetworkConfigurationPolicy vlan-666 [timeout:60s]
Wait for NodeNetworkConfigurationPolicy vlan-666 [timeout:60s] with {"status": "Available"}

Completed tasks
- vlan nncp created

+----+---------+-------+------------------+---------+---------+--------------+
| ID | Target  | Scope | Workflow         | Changes | Success | Duration [s] |
+----+---------+-------+------------------+---------+---------+--------------+
| 1  | ocp:bm2 | k8s   | create nncp-vlan | 1       | ✓       | 15           | 
+----+---------+-------+------------------+---------+---------+--------------+
```

## Delete workflow

```
Kubernetes Workflow - Node Network Configuration Policy (NNCP) - Delete
=======================================================================

OpenShift Cluster: bm2

Delete NodeNetworkConfigurationPolicy
-------------------------------------
- name: vlan-666
- deleted
Wait for no NodeNetworkConfigurationPolicy vlan-666 [timeout:60s]

Create NodeNetworkConfigurationPolicy
-------------------------------------
- name: vlan-666

~~~
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: vlan-666
spec:
  desiredState:
    interfaces:
    - name: eno6.666
      state: absent
      type: vlan
      vlan:
        base-iface: eno6
        id: 666
~~~
NodeNetworkConfigurationPolicy [vlan-666] created
Wait for NodeNetworkConfigurationPolicy vlan-666 [timeout:60s]
Wait for NodeNetworkConfigurationPolicy vlan-666 [timeout:60s] with {"status": "Available"}

Delete NodeNetworkConfigurationPolicy
-------------------------------------
- name: vlan-666
- deleted
Wait for no NodeNetworkConfigurationPolicy vlan-666 [timeout:60s]

Completed tasks
- vlan nncp deleted

+----+---------+-------+------------------+---------+---------+--------------+
| ID | Target  | Scope | Workflow         | Changes | Success | Duration [s] |
+----+---------+-------+------------------+---------+---------+--------------+
| 1  | ocp:bm2 | k8s   | delete nncp-vlan | 3       | ✓       | 14           | 
+----+---------+-------+------------------+---------+---------+--------------+
```

[[Back]](./README.md)