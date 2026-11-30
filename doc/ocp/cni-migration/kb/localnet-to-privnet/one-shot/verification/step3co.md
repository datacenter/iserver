```
$ oc get co
NAME                                       VERSION   AVAILABLE   PROGRESSING   DEGRADED   SINCE   MESSAGE
authentication                             4.22.2    True        False         False      2d13h   
baremetal                                  4.22.2    True        False         False      2d14h   
cloud-controller-manager                   4.22.2    True        False         False      2d14h   
cloud-credential                           4.22.2    True        False         False      2d15h   
cluster-autoscaler                         4.22.2    True        False         False      2d14h   
config-operator                            4.22.2    True        False         False      2d14h   
console                                    4.22.2    True        False         False      2d14h   
control-plane-machine-set                  4.22.2    True        False         False      2d14h   
csi-snapshot-controller                    4.22.2    True        False         False      2d14h   
dns                                        4.22.2    True        False         False      2d14h   
etcd                                       4.22.2    True        False         False      2d14h   
image-registry                             4.22.2    True        False         False      2d14h   
ingress                                    4.22.2    True        False         False      2d14h   
insights                                   4.22.2    True        False         False      2d14h   
kube-apiserver                             4.22.2    True        False         True       2d14h   ConfigObservationDegraded: networks.config.openshift.io/cluster: status.clusterNetwork not found...
kube-controller-manager                    4.22.2    True        False         True       2d14h   ConfigObservationDegraded: networks.config.openshift.io/cluster: status.clusterNetwork not found...
kube-scheduler                             4.22.2    True        False         False      2d14h   
kube-storage-version-migrator              4.22.2    True        False         False      2d14h   
machine-api                                4.22.2    True        False         False      2d14h   
machine-approver                           4.22.2    True        False         False      2d14h   
machine-config                             4.22.2    True        False         True       2d14h   Failed to resync 4.22.2 because: error required MachineConfigPool master is paused and cannot sync until it is unpaused
marketplace                                4.22.2    True        False         False      2d14h   
monitoring                                 4.22.2    True        False         False      2d14h   
network                                    4.22.2    True        False         False      2d14h   
node-tuning                                4.22.2    True        False         False      2d14h   
olm                                        4.22.2    True        False         False      35h     
openshift-apiserver                        4.22.2    True        False         False      2d14h   
openshift-controller-manager               4.22.2    True        False         False      2d14h   
openshift-samples                          4.22.2    True        False         False      2d14h   
operator-lifecycle-manager                 4.22.2    True        False         False      2d14h   
operator-lifecycle-manager-catalog         4.22.2    True        False         False      2d14h   
operator-lifecycle-manager-packageserver   4.22.2    True        False         False      2d14h   
service-ca                                 4.22.2    True        False         False      2d14h   
storage                                    4.22.2    True        False         False      2d14h 
```