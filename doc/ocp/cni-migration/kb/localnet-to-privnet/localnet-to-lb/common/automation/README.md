# Migrate from OVN Localnet to Linux bridge - Initial automation setup

[[Back]](../../README.md)

## Networking setup

- [two namespaces](./ns.yaml): tenant-a and tenant-b
- upstream: [vlan1664](./vlan1664.yaml), [vlan1665](./vlan1665.yaml)
- [localnet-over-vlan1664](./localnet-vlan1664.yaml), [localnet-over-vlan1665](./localnet-vlan1665.yaml)
- [cudn-1](./cudn-1.yaml) for vlan1664 and tenant-a
- [cudn-2](./cudn-2.yaml) for vlan1665 and tenant-b

```
$ oc get net-attach-def -A
NAMESPACE                  NAME      AGE
tenant-a                   cudn-1    4m24s
tenant-a                   cudn-2    4m19s
tenant-b                   cudn-2    4m19s
```

## Application

Tenant | Application | Storage | LiveMigration Ready | CUDN | IP Address 
--- | --- | --- | --- | --- | ---
tenant-a | [alpine-a](./alpine-a.yaml) | ContainerDisk | :white_check_mark: | cudn-1 | 64.64.64.152
tenant-a | [fedora-a](./fedora-a.yaml) | NFS | :white_check_mark: | cudn-1 | 64.64.64.151
tenant-a | [cat8kv](./cat8kv.yaml) | LVM | :x: | cudn-1 | 64.64.64.150 
 | | | | | cudn-2 | 65.65.65.150
tenant-b | [alpine-b](./alpine-b.yaml) | ContainerDisk | :white_check_mark: | cudn-2 | 65.65.65.152
tenant-b | [fedora-b](./fedora-b.yaml) | NFS | :white_check_mark: | cudn-2 | 65.65.65.151

Expected state

```
$ oc get vm -A
NAMESPACE   NAME       AGE     STATUS    READY
tenant-a    alpine-a   6m11s   Running   True
tenant-a    c8kv-a     109s    Running   True
tenant-a    fedora-a   5m22s   Running   True
tenant-b    alpine-b   5m55s   Running   True
tenant-b    fedora-b   5m3s    Running   True
```

```
$ oc get pvc
NAMESPACE   NAME                STATUS   VOLUME                                     CAPACITY      ACCESS MODES   STORAGECLASS   VOLUMEATTRIBUTESCLASS   AGE
tenant-a    c8kv-a              Bound    pvc-3af071a4-7d30-4714-b1a1-d3f6c4230a5b   10Gi          RWO            lvms-vg1       <unset>                 4m3s
tenant-a    fedora9-rootdisk    Bound    pvc-b6180e53-3850-48b6-b26b-b54e1413f33f   34144990004   RWX            nfs-csi        <unset>                 4m8s
tenant-b    fedora9-rootdisk    Bound    pvc-9121fe7b-a903-4825-a4b1-62ce191cd782   34144990004   RWX            nfs-csi        <unset>                 4m6s
```

```
# iserver get k8s vm --cluster bm6
Cluster: bm6 (type: ocp)
-
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-----+
| ID | Virtual Machine | CPU | Memory | Disk          | Interface      | Status  | Restart Reqd | Migration Reqd | Live Migration | Age |
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-----+
| 1  | tenant-a        | N/A | 256Mi  | containerdisk | default (masq) | Running | X            | X              | V              | 5m  | 
|    | alpine-a        |     |        | cloudinitdisk | net1           |         |              |                |                |     | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-----+
| 2  | tenant-a        | 1   | 4Gi    | rootdisk      | default (masq) | Running | X            | X              | X              | 5m  | 
|    | c8kv-a          |     |        | day0          | net1           |         |              |                |                |     | 
|    |                 |     |        |               | net2           |         |              |                |                |     | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-----+
| 3  | tenant-a        | N/A | 4Gi    | rootdisk      | default (masq) | Running | X            | X              | V              | 5m  | 
|    | fedora-a        |     |        | cloudinitdisk | net1           |         |              |                |                |     | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-----+
| 4  | tenant-b        | N/A | 256Mi  | containerdisk | default (masq) | Running | X            | X              | V              | 5m  | 
|    | alpine-b        |     |        | cloudinitdisk | net1           |         |              |                |                |     | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-----+
| 5  | tenant-b        | N/A | 4Gi    | rootdisk      | default (masq) | Running | X            | X              | V              | 5m  | 
|    | fedora-b        |     |        | cloudinitdisk | net1           |         |              |                |                |     | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-----+
```

```
# iserver get k8s vmi --cluster bm6
Cluster: bm6 (type: ocp)
|
+----+-------------+-------+-----+-------+----------------------------+------------------+-------------------------------------+-----+---------+-----+
| ID | VM Instance | Node  | CPU | Mem   | Disk                       | PVC              | Interface                           | Svc | State   | Age |
+----+-------------+-------+-----+-------+----------------------------+------------------+-------------------------------------+-----+---------+-----+
| 1  | tenant-a    | bm6-1 | 1   | 256Mi | containerdisk              | ---              | [default] 10.130.0.108 (pod:masq)   | --- | Running | 6m  | 
|    | alpine-a    |       |     |       | cloudinitdisk              | ---              | [net1] 64.64.64.152 (multus:cudn-1) |     |         |     | 
+----+-------------+-------+-----+-------+----------------------------+------------------+-------------------------------------+-----+---------+-----+
| 2  | tenant-a    | bm6-1 | 1   | 4Gi   | rootdisk/vda - 10Gi        | c8kv-a           | [default] 10.130.0.114 (pod:masq)   | --- | Running | 6m  | 
|    | c8kv-a      |       |     |       | day0                       | ---              | [net1] --- (multus:tenant-a/cudn-1) |     |         |     | 
|    |             |       |     |       |                            |                  | [net2] --- (multus:tenant-a/cudn-2) |     |         |     | 
+----+-------------+-------+-----+-------+----------------------------+------------------+-------------------------------------+-----+---------+-----+
| 3  | tenant-a    | bm6-3 | 2   | 4Gi   | rootdisk/vda - 34144990004 | fedora9-rootdisk | [default] 10.129.0.142 (pod:masq)   | --- | Running | 5m  | 
|    | fedora-a    |       |     |       | cloudinitdisk              | ---              | [net1] 64.64.64.151 (multus:cudn-1) |     |         |     | 
+----+-------------+-------+-----+-------+----------------------------+------------------+-------------------------------------+-----+---------+-----+
| 4  | tenant-b    | bm6-1 | 1   | 256Mi | containerdisk              | ---              | [default] 10.130.0.109 (pod:masq)   | --- | Running | 6m  | 
|    | alpine-b    |       |     |       | cloudinitdisk              | ---              | [net1] 65.65.65.152 (multus:cudn-2) |     |         |     | 
+----+-------------+-------+-----+-------+----------------------------+------------------+-------------------------------------+-----+---------+-----+
| 5  | tenant-b    | bm6-1 | 2   | 4Gi   | rootdisk/vda - 34144990004 | fedora9-rootdisk | [default] 10.130.0.115 (pod:masq)   | --- | Running | 4m  | 
|    | fedora-b    |       |     |       | cloudinitdisk              | ---              | [net1] 65.65.65.151 (multus:cudn-2) |     |         |     | 
+----+-------------+-------+-----+-------+----------------------------+------------------+-------------------------------------+-----+---------+-----+
```

![KPI](./kpi.png)

[[Back]](../../README.md)