# Migrate from OVN Localnet to Linux bridge - Initial automation setup

[[Back]](../../README.md)

## Networking setup

- [two namespaces](./ns.yaml): tenant-a and tenant-b
- upstream: [vlan1664](./vlan1664.yaml), [vlan1665](./vlan1665.yaml)
- [bridge-over-vlan1664](./bridge-vlan1664.yaml), [bridge-over-vlan1665](./bridge-vlan1665.yaml) and [nads](./nad.yaml)

```
$ oc get net-attach-def -A
NAMESPACE   NAME             AGE
tenant-a    br-ens9f0-1664   7s
tenant-a    br-ens9f0-1665   7s
tenant-b    br-ens9f0-1665   7s
```

## Application

Tenant | Application | Storage | LiveMigration Ready | NAD | IP Address 
--- | --- | --- | --- | --- | ---
tenant-a | [alpine-a](./alpine-a.yaml) | ContainerDisk | :white_check_mark: | tenant-a/br-ens9f0-1664 | 64.64.64.152
tenant-a | [fedora-a](./fedora-a.yaml) | NFS | :white_check_mark: | tenant-a/br-ens9f0-1664 | 64.64.64.151
tenant-a | [cat8kv](./cat8kv.yaml) | LVM | :x: | tenant-a/br-ens9f0-1664 | 64.64.64.150 
 | | | | | tenant-a/br-ens9f0-1665 | 65.65.65.150
tenant-b | [alpine-b](./alpine-b.yaml) | ContainerDisk | :white_check_mark: | tenant-b/br-ens9f0-1665 | 65.65.65.152
tenant-b | [fedora-b](./fedora-b.yaml) | NFS | :white_check_mark: | tenant-b/br-ens9f0-1665 | 65.65.65.151

Expected state

```
$ oc get vm -A
NAMESPACE   NAME       AGE     STATUS    READY
tenant-a    alpine-a   11m     Running   True
tenant-a    c8kv-a     4m53s   Running   True
tenant-a    fedora-a   11m     Running   True
tenant-b    alpine-b   6m38s   Running   True
tenant-b    fedora-b   11m     Running   True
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
| 1  | tenant-a        | N/A | 256Mi  | containerdisk | default (masq) | Running | ✗            | ✗              | ✓              | 12m | 
|    | alpine-a        |     |        | cloudinitdisk | net1           |         |              |                |                |     | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-----+
| 2  | tenant-a        | 1   | 4Gi    | rootdisk      | default (masq) | Running | ✗            | ✗              | ✗              | 5m  | 
|    | c8kv-a          |     |        | day0          | net1           |         |              |                |                |     | 
|    |                 |     |        |               | net2           |         |              |                |                |     | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-----+
| 3  | tenant-a        | N/A | 4Gi    | rootdisk      | default (masq) | Running | ✗            | ✗              | ✓              | 12m | 
|    | fedora-a        |     |        | cloudinitdisk | net1           |         |              |                |                |     | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-----+
| 4  | tenant-b        | N/A | 256Mi  | containerdisk | default (masq) | Running | ✗            | ✗              | ✓              | 7m  | 
|    | alpine-b        |     |        | cloudinitdisk | net1           |         |              |                |                |     | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-----+
| 5  | tenant-b        | N/A | 4Gi    | rootdisk      | default (masq) | Running | ✗            | ✗              | ✓              | 12m | 
|    | fedora-b        |     |        | cloudinitdisk | net1           |         |              |                |                |     | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-----+
```

```
# iserver get k8s vmi --cluster bm6
Cluster: bm6 (type: ocp)
|
+----+-------------+-------+-----+-------+----------------------------+------------------+---------------------------------------------+-----+---------+-----+
| ID | VM Instance | Node  | CPU | Mem   | Disk                       | PVC              | Interface                                   | Svc | State   | Age |
+----+-------------+-------+-----+-------+----------------------------+------------------+---------------------------------------------+-----+---------+-----+
| 1  | tenant-a    | bm6-3 | 1   | 256Mi | containerdisk              | ---              | [default] 10.253.0.180 (pod:masq)           | --- | Running | 13m | 
|    | alpine-a    |       |     |       | cloudinitdisk              | ---              | [net1] 64.64.64.152 (multus:br-ens9f0-1664) |     |         |     | 
+----+-------------+-------+-----+-------+----------------------------+------------------+---------------------------------------------+-----+---------+-----+
| 2  | tenant-a    | bm6-3 | 1   | 4Gi   | rootdisk/vda - 10Gi        | c8kv-a           | [default] 10.253.0.199 (pod:masq)           | --- | Running | 6m  | 
|    | c8kv-a      |       |     |       | day0                       | ---              | [net1] --- (multus:br-ens9f0-1664)          |     |         |     | 
|    |             |       |     |       |                            |                  | [net2] --- (multus:br-ens9f0-1665)          |     |         |     | 
+----+-------------+-------+-----+-------+----------------------------+------------------+---------------------------------------------+-----+---------+-----+
| 3  | tenant-a    | bm6-3 | 2   | 4Gi   | rootdisk/vda - 34144990004 | fedora9-rootdisk | [default] 10.253.0.141 (pod:masq)           | --- | Running | 11m | 
|    | fedora-a    |       |     |       | cloudinitdisk              | ---              | [net1] 64.64.64.151 (multus:br-ens9f0-1664) |     |         |     | 
+----+-------------+-------+-----+-------+----------------------------+------------------+---------------------------------------------+-----+---------+-----+
| 4  | tenant-b    | bm6-3 | 1   | 256Mi | containerdisk              | ---              | [default] 10.253.0.19 (pod:masq)            | --- | Running | 8m  | 
|    | alpine-b    |       |     |       | cloudinitdisk              | ---              | [net1] 65.65.65.152 (multus:br-ens9f0-1665) |     |         |     | 
+----+-------------+-------+-----+-------+----------------------------+------------------+---------------------------------------------+-----+---------+-----+
| 5  | tenant-b    | bm6-3 | 2   | 4Gi   | rootdisk/vda - 34144990004 | fedora9-rootdisk | [default] 10.253.0.62 (pod:masq)            | --- | Running | 11m | 
|    | fedora-b    |       |     |       | cloudinitdisk              | ---              | [net1] 65.65.65.151 (multus:br-ens9f0-1665) |     |         |     | 
+----+-------------+-------+-----+-------+----------------------------+------------------+---------------------------------------------+-----+---------+-----+
```

![KPI](./kpi.png)

[[Back]](../../README.md)