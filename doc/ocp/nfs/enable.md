# NFS CSI - Enable feature

[[Back]](./README.md)

## Workflow

- check nfs repo and helm chart
- add repo 
- install helm with default version 4.13.6

>[!NOTE]
>Unconfigurable defaults below

```
  self.nfs_namespace = 'kube-system'
  self.nfs_chart = 'csi-driver-nfs'
  self.nfs_repo_name = 'csi-driver-nfs'
  self.nfs_repo_url = 'https://raw.githubusercontent.com/kubernetes-csi/csi-driver-nfs/master/charts'
```

## Requirements

None

## Expected outcome

```
$ oc get all -n kube-system
NAME                                      READY   STATUS    RESTARTS       AGE
pod/csi-nfs-controller-674dbcff8d-j9nvb   5/5     Running   2 (105s ago)   3m20s
pod/csi-nfs-node-bgmp6                    3/3     Running   0              3m20s
pod/csi-nfs-node-j4kjn                    3/3     Running   0              3m20s
pod/csi-nfs-node-mpbz8                    3/3     Running   0              3m20s

NAME              TYPE        CLUSTER-IP   EXTERNAL-IP   PORT(S)                        AGE
service/kubelet   ClusterIP   None         <none>        10250/TCP,10255/TCP,4194/TCP   8d

NAME                          DESIRED   CURRENT   READY   UP-TO-DATE   AVAILABLE   NODE SELECTOR            AGE
daemonset.apps/csi-nfs-node   3         3         3       3            3           kubernetes.io/os=linux   3m20s

NAME                                 READY   UP-TO-DATE   AVAILABLE   AGE
deployment.apps/csi-nfs-controller   1/1     1            1           3m20s

NAME                                            DESIRED   CURRENT   READY   AGE
replicaset.apps/csi-nfs-controller-674dbcff8d   1         1         1       3m20s
```

## Configurable options

```
# iserver set ocp nfs --mode feature
  --cluster TEXT  Cluster name
  --version TEXT  Helm chart version
```

## Example

```
# iserver set ocp ocp nfs --cluster bm1 --mode feature

OpenShift Workflow - CSI NFS Driver - Install
=============================================

OpenShift Cluster: bm1

Run: helm repo add csi-driver-nfs https://raw.githubusercontent.com/kubernetes-csi/csi-driver-nfs/master/charts
~~~
"csi-driver-nfs" has been added to your repositories
~~~

Run: helm upgrade --install csi-driver-nfs csi-driver-nfs/csi-driver-nfs --namespace kube-system --version 4.13.6
~~~
Release "csi-driver-nfs" does not exist. Installing it now.
NAME: csi-driver-nfs
LAST DEPLOYED: Sat Nov 14 17:22:17 2026
NAMESPACE: kube-system
STATUS: deployed
REVISION: 1
DESCRIPTION: Install complete
TEST SUITE: None
NOTES:
The CSI NFS Driver is getting deployed to your cluster.

To check CSI NFS Driver pods status, please run:

  kubectl --namespace=kube-system get pods --selector="app.kubernetes.io/instance=csi-driver-nfs" --watch
~~~
Wait for deployment kube-system/csi-nfs-controller ready (optional: False, allow zero replicas: False, timeout: 600s)...
Wait for daemonset kube-system/csi-nfs-node ready (optional: False, timeout: 600s)...
csi nfs ready

+----+-------------+----------------+----------+-----------------------------------------+----------+-----------------------+-------------+
| ID | Namespace   | Name           | Revision | Updated                                 | Status   | Chart                 | App Version |
+----+-------------+----------------+----------+-----------------------------------------+----------+-----------------------+-------------+
| 1  | kube-system | csi-driver-nfs | 1        | 2026-11-14 17:22:17.046820207 +0000 UTC | deployed | csi-driver-nfs-4.13.6 | 4.13.6      | 
+----+-------------+----------------+----------+-----------------------------------------+----------+-----------------------+-------------+


Kubernetes resource (ready/created/expected)
--------------------------------------------
- Deployment : 1/1/1
- DaemonSet  : 1/1/1
- ReplicaSet : 1/1/1
- Pod        : 1/1/1


+----+--------------------+-------+------------+-----------+-----+
| ID | Deployment         | Ready | Up-To-Date | Available | Age |
+----+--------------------+-------+------------+-----------+-----+
| 1  | kube-system        | 1/1   | 1          | 1         | 1m  | 
|    | csi-nfs-controller |       |            |           |     | 
+----+--------------------+-------+------------+-----------+-----+

+----+--------------+-------+-----------+-----------+-------------------------+-----+
| ID | Daemon Set   | Owner | Scheduled | Available | Node Selector           | Age |
+----+--------------+-------+-----------+-----------+-------------------------+-----+
| 1  | kube-system  | ---   | 3/3       | 3/3       | kubernetes.io/os: linux | 1m  | 
|    | csi-nfs-node |       |           |           |                         |     | 
+----+--------------+-------+-----------+-----------+-------------------------+-----+

+----+-------------------------------+--------------------+---------+---------+-------+-----+
| ID | Replica Set                   | Owner              | Desired | Current | Ready | Age |
+----+-------------------------------+--------------------+---------+---------+-------+-----+
| 1  | kube-system                   | Deployment         | 1       | 1       | 1     | 1m  | 
|    | csi-nfs-controller-674dbcff8d | csi-nfs-controller |         |         |       |     | 
+----+-------------------------------+--------------------+---------+---------+-------+-----+

+----+-------------------------------------+-------+---------+--------------------+-------+-------------+-----+------------+-----+
| ID | Pod                                 | Ready | Status  | Annotation         | Node  | IP          | Net | Restart    | Age |
+----+-------------------------------------+-------+---------+--------------------+-------+-------------+-----+------------+-----+
| 1  | kube-system                         | 5/5   | Running | Initialized: ✓     | bm1-3 | 10.58.51.67 | 0   | 2 (7s ago) | 1m  | 
|    | csi-nfs-controller-674dbcff8d-j9nvb |       |         | PodScheduled: ✓    |       |             |     |            |     | 
|    |                                     |       |         | ContainersReady: ✓ |       |             |     |            |     | 
|    |                                     |       |         | Ready: ✓           |       |             |     |            |     | 
+----+-------------------------------------+-------+---------+--------------------+-------+-------------+-----+------------+-----+

Completed tasks
- csi nfs installed

+----+---------+-------+----------------+---------+---------+--------------+
| ID | Target  | Scope | Workflow       | Changes | Success | Duration [s] |
+----+---------+-------+----------------+---------+---------+--------------+
| 1  | ocp:bm1 | nfs   | create feature | 10      | ✓       | 143          | 
+----+---------+-------+----------------+---------+---------+--------------+
```

[[Back]](./README.md)