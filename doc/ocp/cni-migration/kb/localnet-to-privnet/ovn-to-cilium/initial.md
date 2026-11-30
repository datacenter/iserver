# Migrate from OVN to Cilium - Initial state

[[Back]](./README.md)

## OpenShift

Version is 4.22+ that was important for [localnet-to-lb migration flow](../localnet-to-lb/type-d/README.md), however in the context of CNI migration alone, it is not that important

```
$ oc get clusterversions.config.openshift.io 
NAME      VERSION   AVAILABLE   PROGRESSING   SINCE   STATUS
version   4.22.2    True        False         39h     Cluster version is 4.22.2
```

OVNKubernetes

```yaml
apiVersion: config.openshift.io/v1
kind: Network
metadata:
  creationTimestamp: "2026-11-18T17:51:15Z"
  generation: 3
  name: cluster
  resourceVersion: "33399"
  uid: adc848d3-da83-464c-9020-be2b9aba7a9a
spec:
  clusterNetwork:
  - cidr: 10.128.0.0/14
    hostPrefix: 23
  externalIP:
    policy: {}
  networkDiagnostics:
    mode: ""
    sourcePlacement: {}
    targetPlacement: {}
  networkType: OVNKubernetes
  serviceNetwork:
  - 172.30.0.0/16
```

Healthy mcp, cluster operator and nodes

```
$ oc get mcp
NAME     CONFIG                                             UPDATED   UPDATING   DEGRADED   MACHINECOUNT   READYMACHINECOUNT   UPDATEDMACHINECOUNT   DEGRADEDMACHINECOUNT   AGE
master   rendered-master-85a8332c306f17f11e3a8c90210bc54a   True      False      False      3              3                   3                     0                      40h
worker   rendered-worker-e48ce3af997a4d9a0ce92b00ec48c3cc   True      False      False      0              0                   0                     0                      40h
```

```
$ oc get clusteroperators.config.openshift.io
NAME                                       VERSION   AVAILABLE   PROGRESSING   DEGRADED   SINCE   MESSAGE
authentication                             4.22.2    True        False         False      39h     
baremetal                                  4.22.2    True        False         False      40h     
cloud-controller-manager                   4.22.2    True        False         False      40h     
cloud-credential                           4.22.2    True        False         False      40h     
cluster-autoscaler                         4.22.2    True        False         False      40h     
config-operator                            4.22.2    True        False         False      40h     
console                                    4.22.2    True        False         False      40h     
control-plane-machine-set                  4.22.2    True        False         False      40h     
csi-snapshot-controller                    4.22.2    True        False         False      40h     
dns                                        4.22.2    True        False         False      40h     
etcd                                       4.22.2    True        False         False      40h     
image-registry                             4.22.2    True        False         False      39h     
ingress                                    4.22.2    True        False         False      40h     
insights                                   4.22.2    True        False         False      40h     
kube-apiserver                             4.22.2    True        False         False      40h     
kube-controller-manager                    4.22.2    True        False         False      40h     
kube-scheduler                             4.22.2    True        False         False      40h     
kube-storage-version-migrator              4.22.2    True        False         False      40h     
machine-api                                4.22.2    True        False         False      40h     
machine-approver                           4.22.2    True        False         False      40h     
machine-config                             4.22.2    True        False         False      40h     
marketplace                                4.22.2    True        False         False      40h     
monitoring                                 4.22.2    True        False         False      40h     
network                                    4.22.2    True        False         False      40h     
node-tuning                                4.22.2    True        False         False      39h     
olm                                        4.22.2    True        False         False      40h     
openshift-apiserver                        4.22.2    True        False         False      40h     
openshift-controller-manager               4.22.2    True        False         False      40h     
openshift-samples                          4.22.2    True        False         False      40h     
operator-lifecycle-manager                 4.22.2    True        False         False      40h     
operator-lifecycle-manager-catalog         4.22.2    True        False         False      40h     
operator-lifecycle-manager-packageserver   4.22.2    True        False         False      40h     
service-ca                                 4.22.2    True        False         False      40h     
storage                                    4.22.2    True        False         False      40h
```

```
$ oc get node
NAME    STATUS   ROLES                         AGE   VERSION
bm6-1   Ready    control-plane,master,worker   39h   v1.35.5
bm6-2   Ready    control-plane,master,worker   40h   v1.35.5
bm6-3   Ready    control-plane,master,worker   40h   v1.35.5
```

## Applications

The applications mix is the same as in [localnet-to-lb automation](../localnet-to-lb/common/automation/README.md) however **after** migration so all apps connect to Linux Bridge, not to OVS Localnet anymore

Tenant | Application | Storage | LiveMigration Ready | Linux Bridge | IP Address 
--- | --- | --- | --- | --- | ---
tenant-a | alpine-a | ContainerDisk | :white_check_mark: | bridge-ens9f0-1664 | 64.64.64.152
tenant-a | fedora-a | NFS | :white_check_mark: | bridge-ens9f0-1664 | 64.64.64.151
tenant-a | cat8kv | LVM | :x: | bridge-ens9f0-1664 | 64.64.64.150 
 | | | | | bridge-ens9f0-1665 | 65.65.65.150
tenant-b | alpine-b | ContainerDisk | :white_check_mark: | bridge-ens9f0-1665 | 65.65.65.152
tenant-b | fedora-b | NFS | :white_check_mark: | bridge-ens9f0-1665 | 65.65.65.151

None-live-migration ready virtual machines **must be down** during CNI migration otherwise they will block mcp automated node restart.

```
$ oc get vm -A
NAMESPACE   NAME       AGE   STATUS    READY
tenant-a    alpine-a   74m   Running   True
tenant-a    c8kv-a     73m   Stopped   False
tenant-a    fedora-a   73m   Running   True
tenant-b    alpine-b   73m   Running   True
tenant-b    fedora-b   73m   Running   True
```

```
# iserver get k8s vm --cluster bm6
Cluster: bm6 (type: ocp)

+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-------+
| ID | Virtual Machine | CPU | Memory | Disk          | Interface      | Status  | Restart Reqd | Migration Reqd | Live Migration | Age   |
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-------+
| 1  | tenant-a        | N/A | 256Mi  | containerdisk | default (masq) | Running | X            | X              | V              | 1h20m | 
|    | alpine-a        |     |        | cloudinitdisk | net1           |         |              |                |                |       | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-------+
| 2  | tenant-a        | 1   | 4Gi    | rootdisk      | default (masq) | Stopped | X            | X              | X              | 1h19m | 
|    | c8kv-a          |     |        | day0          | net1           |         |              |                |                |       | 
|    |                 |     |        |               | net2           |         |              |                |                |       | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-------+
| 3  | tenant-a        | N/A | 4Gi    | rootdisk      | default (masq) | Running | X            | X              | V              | 1h19m | 
|    | fedora-a        |     |        | cloudinitdisk | net1           |         |              |                |                |       | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-------+
| 4  | tenant-b        | N/A | 256Mi  | containerdisk | default (masq) | Running | X            | X              | V              | 1h20m | 
|    | alpine-b        |     |        | cloudinitdisk | net1           |         |              |                |                |       | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-------+
| 5  | tenant-b        | N/A | 4Gi    | rootdisk      | default (masq) | Running | X            | X              | V              | 1h19m | 
|    | fedora-b        |     |        | cloudinitdisk | net1           |         |              |                |                |       | 
+----+-----------------+-----+--------+---------------+----------------+---------+--------------+----------------+----------------+-------+
```

![KPI](./kpi-initial.png)

## Networking

Example `NodeNetworkConfigurationPolicy` objects with vlan upstreams and linux bridges

```
$ oc get nncp
NAME                        STATUS      REASON
bridge-ens9f0-1664          Available   SuccessfullyConfigured
bridge-ens9f0-1665          Available   SuccessfullyConfigured
vlan1664                    Available   SuccessfullyConfigured
vlan1665                    Available   SuccessfullyConfigured
```

Applications connect to Linux Bridges via `NetworkAttachmentDefinition`

```
$ oc get net-attach-def -A
NAMESPACE                  NAME             AGE
tenant-a                   br-ens9f0-1664   28m
tenant-a                   br-ens9f0-1665   28m
tenant-a                   br-ens9f1-1664   29m
tenant-a                   br-ens9f1-1665   29m
tenant-b                   br-ens9f0-1665   28m
tenant-b                   br-ens9f1-1665   29m
```

## Migration interface

Create dedicated interface for migration, reuse existing Linux Bridge

```yaml
apiVersion: k8s.cni.cncf.io/v1
kind: NetworkAttachmentDefinition
metadata:
  name: live-migration-net
  namespace: openshift-cnv
spec:
  config: |-
    {
      "cniVersion": "0.3.1",
      "name": "live-migration-net",
      "type": "bridge",
      "bridge": "br-ens9f0-1664",
      "mtu": 1500,
      "ipam": {
        "type": "whereabouts",
        "range": "172.31.164.0/24"
      }
    }
```

Configure OpenShift CNV to use it during migration

>[!CAUTION]
>The configuration may be OpenShift version dependant

```
$ oc patch hyperconverged kubevirt-hyperconverged -n openshift-cnv --type='merge' -p '{
  "spec": {
    "virtualization": {
        "liveMigrationConfig": {
            "network": "live-migration-net"
        }
    }
  }
}'
hyperconverged.hco.kubevirt.io/kubevirt-hyperconverged patched
```

The specification after change

```
spec:
  deployment:
    applicationAwareConfig:
      enable: false
      vmiCalcConfigName: DedicatedVirtualResources
    deployVmConsoleProxy: false
    uninstallStrategy: BlockUninstallIfWorkloadsExist
  security:
    certConfig:
      ca:
        duration: 48h0m0s
        renewBefore: 24h0m0s
      server:
        duration: 24h0m0s
        renewBefore: 12h0m0s
  virtualization:
    evictionStrategy: LiveMigrate
    higherWorkloadDensity:
      memoryOvercommitPercentage: 100
    ksmConfiguration: {}
    liveMigrationConfig:
      allowAutoConverge: false
      allowPostCopy: false
      completionTimeoutPerGiB: 150
      network: live-migration-net
      parallelMigrationsPerCluster: 5
      parallelOutboundMigrationsPerNode: 2
      progressTimeout: 150
    virtualMachineOptions:
      disableFreePageReporting: false
      disableSerialConsoleLog: false
    vmiCPUAllocationRatio: 10
    workloadUpdateStrategy:
      batchEvictionInterval: 1m0s
      batchEvictionSize: 10
      workloadUpdateMethods:
      - LiveMigrate
  workloadSources:
    enableCommonBootImageImport: true
```

You **must** wait until status shows healthy

```
$ oc get hyperconvergeds.hco.kubevirt.io -n openshift-cnv kubevirt-hyperconverged -o json | jq '.status.systemHealthStatus'
"healthy"
```

[[Back]](./README.md)