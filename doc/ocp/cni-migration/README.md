# OVNKubernetes to Cilium migration

[[Back]](../Operations.md)

## Overview

OpenShift cluster deployed with OVNKubernetes CNI can be migrated to Cilium EE (1.19+) CNI using the automated workflow as explained below.

## Requirements

- Isovalent registry access [configured](../IEP.md)
- cluster with ssh access and management ip node defined. Refer to [cluster access](../Access.md) for details
- OVNKubernetes CNI
- all cluster operators available

## Configurable options

```
# iserver set ocp cni --mode cilium
  --cluster TEXT         Cluster Name
  --cidr TEXT            Target cidr
  --host-prefix INTEGER  Target host prefix  [default: 24]
  --manifest TEXT        Manifest directory
  --start INTEGER        Starting step  [default: 1]
  --stop INTEGER         Ending step  [default: 10]
  --approve              Approve cilium install plan
  --no-reload            Disable auto-reload in case of failed mcp-triggered restart
  --no-confirm           Confirmation mode
```

Notes:
- target network cidr must not overlap with the existing OVNKubernetes network (hint: use 'oc get network cluster -o yaml' to check current network)
- use --no-confirm otherwise you will have to accept every change in the cluster throughout the workflow
- Cilium EE Clife manifests supported only
- unpack Cilium EE Clife manifests into --manifest directory, do not modify them
- workflow is not designed to re-run, it should run to completion
- in case workflow breaks and you need to resume it, use --start option to start the workflow from desired step
- you can execute range of steps using --start and --stop options

## Expected outcome

```
$ cilium status -n cilium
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
Cluster Pods:          115/115 managed by Cilium
Helm chart version:    
Image versions         cilium             .../cilium-ubi:v1.19.5-cee.1@sha256:...: 3
                       cilium-envoy       .../cilium-envoy-ubi:v1.19.5-cee.1@sha256:...: 3
                       cilium-operator    .../operator-generic-ubi:v1.19.5-cee.1@sha256:...: 2
```

## Example

```
# iserver set ocp cni \
  --mode cilium \
  --cluster my-cluster \
  --cidr 10.253.0.0/16 \
  --host-prefix 24 \
  --manifest absolute-dir-with-cilium-ee-manifests \
  --no-confirm
```

Refer to full output: 
- [Single Node OpenShift (SNO) cluster](./output-sno.md)
- [3-node OpenShift cluster](./output-3node.md)

>[!CAUTION]
>The time-per-step was collected in a specific lab setup on 3 node cluster. Your results may be different especially for [step6](./step6.md) depending on the number of cluster nodes and [step4](./step4.md) depending on the cilium image download time

Step | Intent | Link | ETA
-- | -- | -- | --
1 | Check cluster state and input parameters | [Link](./step1.md) | 5s
2 | Disable cluster network operator | [Link](./step2.md) | 10s
3 | Change default CNI | [Link](./step3.md) | 5s
4 | Deploy Cilium | [Link](./step4.md) | 5min
5 | Re-enable OpenShift operator management | [Link](./step5.md) | 1min
6 | Machine Config Operator controlled cluster restart | [Link](./step6.md) | 35min
7 | Wait cluster ready | [Link](./step7.md) | 1min
8 | Post migration | [Link](./step8.md) | 2min
9 | Cluster restart | [Link](./step9.md) | 5min

Note: check for possibility of manual node reboot in [step6](./step6.md)

## Use cases

- [OVN Localnet to Cilium Private Network](./kb/localnet-to-privnet/README.md)

[[Back]](../Operations.md)