# Single step migration localnet to privnet - Verification

[[Back]](../README.md)

## Test Environment

- OpenShift version 4.22.2
- 3 node bare metal cluster
- configuration following localnet-to-lb verification [automation](../../localnet-to-lb/common/automation/README.md)
- live migration: [upstream vlan](../migration-net/vlan1666.yaml), [bridge](../migration-net/bridge.yaml), [nad](../migration-net/nad.yaml) and HyperConverged CR patch

Tenant | Application | Storage | LiveMigration Ready | CUDN | IP Address 
--- | --- | --- | --- | --- | ---
tenant-a | [alpine-a](../../localnet-to-lb/common/automation/alpine-a.yaml) | ContainerDisk | :white_check_mark: | cudn-1 | 64.64.64.152
tenant-b | [alpine-b](../../localnet-to-lb/common/automation/alpine-b.yaml) | ContainerDisk | :white_check_mark: | cudn-2 | 65.65.65.152

```
$ oc get vmi -A
NAMESPACE   NAME       AGE   PHASE     IP            NODENAME   READY
tenant-a    alpine-a   83m   Running   10.130.0.93   bm4-1      True
tenant-b    alpine-b   83m   Running   10.130.0.94   bm4-1      True
```

All virtual machines reachable via ovs localnet

![initial](./initial.png)

## Validate live migration

```
$ virtctl migrate -n tenant-b alpine-b
VM alpine-b was scheduled to migrate
```

```
$ oc get vmim -A
NAMESPACE   NAME                        PHASE       VMI
tenant-b    kubevirt-migrate-vm-z8jsf   Succeeded   alpine-b
```

```
$ oc get vmi -A
NAMESPACE   NAME       AGE   PHASE     IP             NODENAME   READY
tenant-a    alpine-a   88m   Running   10.130.0.93    bm4-1      True
tenant-b    alpine-b   88m   Running   10.128.0.172   bm4-2      True
```

## PreStep

- Add cidr 10.253.0.0/16 to no_proxy settings
- Wait until all nodes reboot

```yaml
status:
  httpProxy: http://proxy.domain.com:80
  httpsProxy: http://proxy.domain.com:80
  noProxy: .bm4.ocp.domain.com,.cluster.local,.svc,10.128.0.0/14,10.253.0.0/16,10.58.28.207,10.58.51.64/28,127.0.0.1,172.30.0.0/16
```

## Step 1 - Check

Workflow
- wait for mcp ready
- check network overlap
- check cluster operators state
- [output](./step1.md)

## Step 2 - Disable cluster network operator

Workflow
- disable network operator management
- scale down network operator
- delete config-map openshift-network-operator applied-cluster
- pause mcp
- [output](./step2.md)

### disable network operator management

```yaml
apiVersion: config.openshift.io/v1
kind: ClusterVersion
metadata:
  name: version
spec:
  overrides:
  - group: apps
    kind: Deployment
    name: network-operator
    namespace: openshift-network-operator
    unmanaged: true
```

### scake down network operator

Before

```
Network Operator
----------------

+----+----------------------------+-------+------------+-----------+-----+
| ID | Deployment                 | Ready | Up-To-Date | Available | Age |
+----+----------------------------+-------+------------+-----------+-----+
| 1  | openshift-network-operator | 1/1   | 1          | 1         | 2d  | 
|    | network-operator           |       |            |           |     | 
+----+----------------------------+-------+------------+-----------+-----+

+----+-----------------------------+------------------+---------+---------+-------+-----+
| ID | Replica Set                 | Owner            | Desired | Current | Ready | Age |
+----+-----------------------------+------------------+---------+---------+-------+-----+
| 1  | openshift-network-operator  | Deployment       | 1       | 1       | 1     | 2d  | 
|    | network-operator-85f4757994 | network-operator |         |         |       |     | 
+----+-----------------------------+------------------+---------+---------+-------+-----+

+----+-----------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| ID | Pod                               | Ready | Status  | Annotation         | Node  | IP          | Net | Restart | Age |
+----+-----------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
| 1  | openshift-network-operator        | 1/1   | Running | Initialized: ✓     | bm4-1 | 10.58.51.65 | 0   | 0       | 1d  | 
|    | network-operator-85f4757994-xkdvk |       |         | PodScheduled: ✓    |       |             |     |         |     | 
|    |                                   |       |         | ContainersReady: ✓ |       |             |     |         |     | 
|    |                                   |       |         | Ready: ✓           |       |             |     |         |     | 
+----+-----------------------------------+-------+---------+--------------------+-------+-------------+-----+---------+-----+
```

Change

```
apiVersion: apps/v1
kind: Deployment
metadata:
  name: network-operator
  namespace: openshift-network-operator
spec:
  replicas: 0
```

After

```
$ oc get deployment -n openshift-network-operator
NAME               READY   UP-TO-DATE   AVAILABLE   AGE
network-operator   0/0     0            0           2d14h
```

### delete config-map openshift-network-operator applied-cluster

```yaml
apiVersion: v1
data:
  applied: '
    {
      "managementState":"Managed",
      "logLevel":"Normal",
      "operatorLogLevel":"Normal",
      "unsupportedConfigOverrides":null,
      "observedConfig":null,
      "clusterNetwork":[
        {
          "cidr":"10.128.0.0/14",
          "hostPrefix":23
        }
      ],
      "serviceNetwork":["172.30.0.0/16"],
      "defaultNetwork":{
        "type":"OVNKubernetes",
        "ovnKubernetesConfig":{
          "mtu":1400,
          "genevePort":6081,
          "ipsecConfig":{
            "mode":"Disabled"
          },
          "policyAuditConfig":{
            "rateLimit":20,
            "maxFileSize":50,
            "maxLogFiles":5,
            "destination":"null",
            "syslogFacility":"local0"
          },
          "gatewayConfig":{
            "ipv4":{},
            "ipv6":{}
          },
          "egressIPConfig":{}
        }
      },
      "disableMultiNetwork":false,
      "useMultiNetworkPolicy":false,
      "deployKubeProxy":false,
      "disableNetworkDiagnostics":false
    }'
kind: ConfigMap
metadata:
  name: applied-cluster
  namespace: openshift-network-operator
  ownerReferences:
  - apiVersion: operator.openshift.io/v1
    blockOwnerDeletion: true
    controller: true
    kind: Network
    name: cluster
```

### pause mcp

```yaml
apiVersion: machineconfiguration.openshift.io/v1
kind: MachineConfigPool
metadata:
  name: master
spec:
  paused: true
---
apiVersion: machineconfiguration.openshift.io/v1
kind: MachineConfigPool
metadata:
  name: worker
spec:
  paused: true
```

## Step 3 - Change default CNI

Run without any modifications
- set cluster network type (cni, cidr)
- set cluster operator network type (cni, cidr, disable kube proxy)
- [output](./step3.md)

As the result some cluster operator get degraded due to 
- networks.config.openshift.io/cluster: status.clusterNetwork not found
- mcp paused
- [output](./step3co.md)

### Set cluster network type

Before

```yaml
apiVersion: config.openshift.io/v1
kind: Network
metadata:
  creationTimestamp: "2026-11-26T17:25:40Z"
  generation: 4
  name: cluster
  resourceVersion: "481309"
  uid: 68d79298-dbae-44aa-a908-022b1fd8f767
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
status:
  clusterNetwork:
  - cidr: 10.128.0.0/14
    hostPrefix: 23
  clusterNetworkMTU: 1400
  conditions:
  - lastTransitionTime: "2026-11-27T21:09:14Z"
    message: ""
    observedGeneration: 0
    reason: AsExpected
    status: "True"
    type: NetworkDiagnosticsAvailable
  networkType: OVNKubernetes
  serviceNetwork:
  - 172.30.0.0/16
```

Change

```yaml
apiVersion: config.openshift.io/v1
kind: Network
metadata:
  name: cluster
spec:
  clusterNetwork:
  - cidr: 10.253.0.0/16
    hostPrefix: 24
  networkType: Cilium
status: null
```

After

```yaml
apiVersion: config.openshift.io/v1
kind: Network
metadata:
  name: cluster
spec:
  clusterNetwork:
  - cidr: 10.253.0.0/16
    hostPrefix: 24
  externalIP:
    policy: {}
  networkDiagnostics:
    mode: ""
    sourcePlacement: {}
    targetPlacement: {}
  networkType: Cilium
  serviceNetwork:
  - 172.30.0.0/16
```

### Set cluster operator network type

Before

```yaml
apiVersion: operator.openshift.io/v1
kind: Network
metadata:
  name: cluster
spec:
  clusterNetwork:
  - cidr: 10.128.0.0/14
    hostPrefix: 23
  defaultNetwork:
    ovnKubernetesConfig:
      egressIPConfig: {}
      gatewayConfig:
        ipv4: {}
        ipv6: {}
        routingViaHost: false
      genevePort: 6081
      ipsecConfig:
        mode: Disabled
      mtu: 1400
      policyAuditConfig:
        destination: "null"
        maxFileSize: 50
        maxLogFiles: 5
        rateLimit: 20
        syslogFacility: local0
    type: OVNKubernetes
  deployKubeProxy: false
  disableMultiNetwork: false
  disableNetworkDiagnostics: false
  logLevel: Normal
  managementState: Managed
  observedConfig: null
  operatorLogLevel: Normal
  serviceNetwork:
  - 172.30.0.0/16
  unsupportedConfigOverrides: null
  useMultiNetworkPolicy: false
status:
  conditions:
  - lastTransitionTime: "2026-11-26T17:46:41Z"
    message: ""
    reason: ""
    status: "False"
    type: Degraded
  - lastTransitionTime: "2026-11-26T17:45:57Z"
    message: ""
    reason: ""
    status: "True"
    type: Upgradeable
  - lastTransitionTime: "2026-11-26T17:45:57Z"
    message: ""
    reason: ""
    status: "False"
    type: ManagementStateDegraded
  - lastTransitionTime: "2026-11-26T18:14:19Z"
    message: ""
    reason: ""
    status: "False"
    type: Progressing
  - lastTransitionTime: "2026-11-26T17:57:48Z"
    message: ""
    reason: ""
    status: "True"
    type: Available
  version: 4.22.2
```

Change

```yaml
apiVersion: operator.openshift.io/v1
kind: Network
metadata:
  name: cluster
spec:
  clusterNetwork:
  - cidr: 10.253.0.0/16
    hostPrefix: 24
  defaultNetwork:
    type: Cilium
  deployKubeProxy: false
status: null
```

After

```yaml
apiVersion: operator.openshift.io/v1
kind: Network
metadata:
  name: cluster
spec:
  clusterNetwork:
  - cidr: 10.253.0.0/16
    hostPrefix: 24
  defaultNetwork:
    ovnKubernetesConfig:
      egressIPConfig: {}
      gatewayConfig:
        ipv4: {}
        ipv6: {}
        routingViaHost: false
      genevePort: 6081
      ipsecConfig:
        mode: Disabled
      mtu: 1400
      policyAuditConfig:
        destination: "null"
        maxFileSize: 50
        maxLogFiles: 5
        rateLimit: 20
        syslogFacility: local0
    type: Cilium
  deployKubeProxy: false
  disableMultiNetwork: false
  disableNetworkDiagnostics: false
  logLevel: Normal
  managementState: Managed
  observedConfig: null
  operatorLogLevel: Normal
  serviceNetwork:
  - 172.30.0.0/16
  unsupportedConfigOverrides: null
  useMultiNetworkPolicy: false
status:
  conditions:
  - lastTransitionTime: "2026-11-26T17:46:41Z"
    message: ""
    reason: ""
    status: "False"
    type: Degraded
  - lastTransitionTime: "2026-11-26T17:45:57Z"
    message: ""
    reason: ""
    status: "True"
    type: Upgradeable
  - lastTransitionTime: "2026-11-26T17:45:57Z"
    message: ""
    reason: ""
    status: "False"
    type: ManagementStateDegraded
  - lastTransitionTime: "2026-11-26T18:14:19Z"
    message: ""
    reason: ""
    status: "False"
    type: Progressing
  - lastTransitionTime: "2026-11-26T17:57:48Z"
    message: ""
    reason: ""
    status: "True"
    type: Available
  version: 4.22.2
```

## Step 4 - Install Cilium

Run **with modifications** controlled with `--phased` parameter
- multus configuration update disabled
- cilium clife deployment modifications 
  - KUBERNETES_SERVICE_HOST and KUBERNETES_SERVICE_PORT env variables
- cilium configuration standard modifications
  - `spec.ipam.operator` cidr
  - `spec.tunnelPort` set to 4789
  - `spec.kubeProxyReplacement` enabled
  - `spec.devices` set to `br-ex` and detected upstream device
  - `spec.operator.replicas` set to 1 in case of sno
  - `spec.k8sServiceHost` and `spec.k8sServicePort` configured with cluster parameters
- cilium configuration with extra settings 

```yaml
spec:
  operator:
    unmanagedPodWatcher:
      restart: false                # Don't restart unmigrated pods
  cni:
    customConf: true                # Don't install a CNI configuration file
    uninstall: false                # Don't remove CNI configuration on shutdown
  bpf:
    hostLegacyRouting: true         # Allow for routing between Cilium and the existing overlay
  policyEnforcementMode: "never"    # Disable policy enforcement
```

At the end of this step
- cilium deployed
- no pods cilium managed
- inter-pod traffic works
- virtual machines reachable via ovs localnet
- no change in cluster operator state

```
$ oc get pod -n cilium
NAME                                      READY   STATUS    RESTARTS   AGE
cilium-8flwd                              1/1     Running   0          6m57s
cilium-envoy-jgqqc                        1/1     Running   0          6m57s
cilium-envoy-qnqvj                        1/1     Running   0          6m57s
cilium-envoy-t8xzl                        1/1     Running   0          6m57s
cilium-h6pv8                              1/1     Running   0          6m57s
cilium-mlrqp                              1/1     Running   0          6m57s
cilium-operator-85b64b9776-r5447          1/1     Running   0          6m57s
cilium-operator-85b64b9776-rfrcs          1/1     Running   0          6m57s
clife-controller-manager-7d5fbfd4-mvwjc   1/1     Running   0          8m2s
```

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
Cluster Pods:          0/176 managed by Cilium
```

## Extra Step - Phased migration

### Prepare for node-by-node ovs localnet delete

```
$ oc label node bm4-1 io.cilium.migration/localnet=true
node/bm4-1 labeled
$ oc label node bm4-2 io.cilium.migration/localnet=true
node/bm4-2 labeled
$ oc label node bm4-3 io.cilium.migration/localnet=true
node/bm4-3 labeled
```

update nncp for localnet

```yaml
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: localnet-vlan1664
spec:
  nodeSelector:
    io.cilium.migration/localnet: "true"
  desiredState:
    interfaces:
    - name: ovs-localnet-1
      type: ovs-bridge
      state: up
      bridge:
        allow-extra-patch-ports: true
        options:
          stp: false
          mcast-snooping-enable: true
        port:
        - name: bond0.1664
    ovn:
      bridge-mappings:
      - localnet: localnet-1
        bridge: ovs-localnet-1
        state: present
```

what till you see status 

```yaml
status:
  conditions:
  - lastHeartbeatTime: "2026-11-29T08:54:37Z"
    lastTransitionTime: "2026-11-29T08:54:37Z"
    message: 3/3 nodes successfully configured
    reason: SuccessfullyConfigured
    status: "True"
    type: Available
```

Repeate for 2nd ovs localnet

```yaml
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: localnet-vlan1665
spec:
  nodeSelector:
    io.cilium.migration/localnet: "true"
  desiredState:
    interfaces:
    - name: ovs-localnet-2
      type: ovs-bridge
      state: up
      bridge:
        allow-extra-patch-ports: true
        options:
          stp: false
          mcast-snooping-enable: true
        port:
        - name: bond0.1665
    ovn:
      bridge-mappings:
      - localnet: localnet-2
        bridge: ovs-localnet-2
        state: present
```

what till you see status 

```yaml
status:
  conditions:
  - lastHeartbeatTime: "2026-11-29T08:55:27Z"
    lastTransitionTime: "2026-11-29T08:55:27Z"
    message: 3/3 nodes successfully configured
    reason: SuccessfullyConfigured
    status: "True"
    type: Available
```

Prepare nncp to remove ovs localnet

```yaml
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: no-localnet-vlan1664
spec:
  nodeSelector:
    io.cilium.migration/localnet: "false"
  desiredState:
    interfaces:
    - name: ovs-localnet-1
      type: ovs-bridge
      state: absent
      bridge:
        allow-extra-patch-ports: true
        options:
          stp: false
          mcast-snooping-enable: true
        port:
        - name: bond0.1664
    ovn:
      bridge-mappings:
      - localnet: localnet-1
        bridge: ovs-localnet-1
        state: absent
```

It is expected to be **not configured on any node** yet

```yaml
status:
  conditions:
  - lastHeartbeatTime: "2026-11-29T08:56:32Z"
    lastTransitionTime: "2026-11-29T08:56:32Z"
    message: Policy does not match any node
    reason: NoMatchingNode
    status: "True"
    type: Ignored
```

Do the same for 2nd ovs localnet

```yaml
apiVersion: nmstate.io/v1
kind: NodeNetworkConfigurationPolicy
metadata:
  name: no-localnet-vlan1665
spec:
  nodeSelector:
    io.cilium.migration/localnet: "false"
  desiredState:
    interfaces:
    - name: ovs-localnet-5
      type: ovs-bridge
      state: absent
      bridge:
        allow-extra-patch-ports: true
        options:
          stp: false
          mcast-snooping-enable: true
        port:
        - name: bond0.1665
    ovn:
      bridge-mappings:
      - localnet: localnet-5
        bridge: ovs-localnet-5
        state: absent
```

### Enable private network

Patch cilium config with

```yaml
spec:
  kubeProxyReplacement: true
  cni:
    chainingMode: none
  enterprise:
    featureGate:
      approved:
      - PrivateNetworks
      - PrivateNetworkLocalAccess
    privateNetworks:
      enabled: true
      mode: local-access
      networkAttachmentDefinitions:
        enabled: true
```

```
oc rollout restart deployment cilium-operator -n cilium
oc rollout restart daemonset cilium -n cilium
```

Expect to get new crds installed e.g.,
- ClusterwidePrivateNetwork
- PrivateNetworkEndpointSlice
- PrivateNetworkExternalEndpoint
- PrivateNetworkNodeAttachment

### Create private network

```yaml
apiVersion: isovalent.com/v1alpha1
kind: ClusterwidePrivateNetwork
metadata:
  name: pnet1
spec:
  subnets:
  - name: subnet-0
    cidrv4: 64.64.64.0/24
  networkAttachmentDefinitions:
    namespaceSelector:
      matchLabels:
        kubernetes.io/metadata.name: tenant-a
```

```yaml
apiVersion: isovalent.com/v1alpha1
kind: ClusterwidePrivateNetwork
metadata:
  name: pnet2
spec:
  subnets:
  - name: subnet-0
    cidrv4: 65.65.65.0/24
  networkAttachmentDefinitions:
    namespaceSelector:
      matchLabels:
        kubernetes.io/metadata.name: tenant-b
```

NAD is expected to be auto-created as per definition

```
$ oc get net-attach-def -A
NAMESPACE                  NAME                 AGE
openshift-cnv              live-migration-net   44h
openshift-ovn-kubernetes   default              2d20h
tenant-a                   cudn-1               43h
tenant-a                   pnet1-subnet-0       23s
tenant-b                   cudn-2               43h
tenant-b                   pnet2-subnet-0       19s
```

### Cilium devices

Edit cilium config to add upstream interface that will be used by local access. 

>[!CAUTION]
>Keep your default interface and br-ex interfaces

```yaml
spec:
  devices: br-ex,bond0.800,bond0.1664,bond0.1665
```

```
oc rollout restart deployment cilium-operator -n cilium
oc rollout restart daemonset cilium -n cilium
```

Verify

```
$ kubectl exec -ti ds/cilium -n cilium -c cilium-agent -- bpftool net list -j | python -mjson.tool | grep 166
                "devname": "bond0.1665",
                "devname": "bond0.1665",
                "devname": "bond0.1664",
                "devname": "bond0.1664",
```

```
$ oc exec -n cilium ds/cilium -- cilium status --verbose | grep -i -E "Devices|Host Routing"
  Devices:              bond0.1665 , bond0.1664 , bond0.800 , br-ex   10.58.51.65 169.254.0.2 (Direct Routing)
  │   │   ├── timer-job-pressure-metric-privnet_devices           [OK] OK (9.015µs) (8s, x1)
```

### Prepare for node-by-node pnna

```
$ oc label node bm4-1 io.cilium.migration/no-localnet=false
node/bm4-1 labeled
$ oc label node bm4-2 io.cilium.migration/no-localnet=false
node/bm4-2 labeled
$ oc label node bm4-3 io.cilium.migration/no-localnet=false
node/bm4-3 labeled
```

```yaml
apiVersion: isovalent.com/v1alpha1
kind: PrivateNetworkNodeAttachment
metadata:
  name: pnet1-attach
spec:
  nodeSelector:
    matchLabels:
      io.cilium.migration/no-localnet: "true"
  privateNetworkRef:
    name: pnet1
  attachments:
  - interface: bond0.1664
```

```yaml
apiVersion: isovalent.com/v1alpha1
kind: PrivateNetworkNodeAttachment
metadata:
  name: pnet2-attach
spec:
  nodeSelector:
    matchLabels:
      io.cilium.migration/no-localnet: "true"
  privateNetworkRef:
    name: pnet2
  attachments:
  - interface: bond0.1665
```

pnna is expected to be **not active on any node**

```
$ oc exec -it -n cilium ds/cilium -c cilium-agent -- cilium-dbg shell
bm4-1> db/show privnet-node-attachments
Origin                                      Interface         ParentInterface   Type           Config   NodeSelected   Network   Subnets         Conflict   Status
PrivateNetworkNodeAttachment/pnet1-attach   bond0.1664 (25)   N/A               user-managed   N/A      false          pnet1     <all-subnets>   none       Done (1.1m ago)
PrivateNetworkNodeAttachment/pnet2-attach   bond0.1665 (23)   N/A               user-managed   N/A      false          pnet2     <all-subnets>   none       Done (58.0s ago)
```

Note: you may want to chack that on every cilium agent per-node

### CiliumNodeConfig

```yaml
apiVersion: cilium.io/v2alpha1
kind: CiliumNodeConfig
metadata:
  name: cilium-default
  namespace: cilium
spec:
  nodeSelector:
    matchLabels:
      io.cilium.migration/cilium-default: "true"
  defaults:
    write-cni-conf-when-ready: /host/etc/cni/net.d/05-cilium.conflist
    custom-cni-conf: "false"
    cni-chaining-mode: none
    cni-exclusive: "false"
```

write-cni-conf-when-ready: /host/etc/cni/net.d/05-cilium.conflist
- Naming the file 05-cilium.conflist ensures it sorts alphabetically before 10-ovn-kubernetes.conf, so Multus delegates primary CNI execution to Cilium on labeled nodes.

cni-chaining-mode: none & custom-cni-conf: "false"
- tells cilium-agent to generate a standalone primary CNI conflist rather than chaining onto another CNI or waiting for a user-supplied template

cni-exclusive: "false"
- if cni-exclusive is "true", cilium-agent deletes or renames all other .conf/.conflist files in /var/run/multus/cni/net.d/ including 10-ovn-kubernetes.conf and 00-multus.conf which immediately breaks Multus's readinessindicatorfile check and secondary NADs
- keeping cni-exclusive: "false" leaves 10-ovn-kubernetes.conf intact during the phased rollout.

this is the config map data used by multus daemon set

```yaml
data:
  daemon-config.json: |
    {
        "cniVersion": "0.3.1",
        "chrootDir": "/hostroot",
        "logToStderr": true,
        "logLevel": "verbose",
        "binDir": "/var/lib/cni/bin",

        "perNodeCertificate": {
          "enabled": true,
          "bootstrapKubeconfig": "/var/lib/kubelet/kubeconfig",
          "certDir": "/etc/cni/multus/certs",
          "certDuration": "24h"
        },

        "cniConfigDir": "/host/etc/cni/net.d",
        "multusConfigFile": "auto",
        "multusAutoconfigDir": "/host/run/multus/cni/net.d",
        "namespaceIsolation": true,
        "globalNamespaces": "default,openshift-multus,openshift-sriov-network-operator,openshift-cnv",
        "readinessindicatorfile": "/host/run/multus/cni/net.d/10-ovn-kubernetes.conf",
        "daemonSocketDir": "/run/multus/socket",
        "socketDir": "/host/run/multus/socket",
        "auxiliaryCNIChainName": "vendor-cni-chain"
    }
```

and this is where readinessindicatorfile is defined, if that file is deleted, then if multus pod restarts it will not come up healthy without this file

Once `CiliumNodeConfig` is applied, nothing really happens as no node is labeled to take any action.

### Node migration procedure

#### Step 1: live migrate virtual machines

If there is no virtual machine on the node, do nothing

If this is the first node, the virtual machine will land on other node with ovs localnet and will be migrated back in step 8

If other node is already Cilium migrated then
- use affinity to select the cilium migrated node(s)
- annotate both vm and vmi with privnet
- patch the vm with new nad to trigger live migration

#### Step 2: cordon and evacuate the node

```
$ export TOCILIUM=bm4-3
$ oc adm cordon $TOCILIUM
$ oc adm drain $TOCILIUM --ignore-daemonsets --delete-emptydir-data --force
```

#### Step 3: migrate node to cilium

```
$ oc label node $TOCILIUM io.cilium.migration/cilium-default=true
```

No reboot & no MCP activity: Machine Config Operator ignores the label; the node stays Ready (and SchedulingDisabled since you drained/cordoned it first)

Reload cilium agent **on this node**

The expected outcome

```
[core@bm4-3 ~]$ ls /var/run/multus/cni/net.d/
05-cilium.conflist  10-ovn-kubernetes.conf
```

```
[core@bm4-3 ~]$ sudo cat /var/run/multus/cni/net.d/05-cilium.conflist
{
  "cniVersion": "0.3.1",
  "name": "cilium",
  "plugins": [
    {
       "type": "cilium-cni",
       "enable-debug": false,
       "log-file": "/var/run/cilium/cilium-cni.log"
    }
  ]
}
```

#### Step 4: Restart daemonset-owned pods

Delete multus pod in openshift-multus namespace running on the migrated node **first**, wait until it is running

There will be several daemonset-owned pods running on the migrated node that are still on 10.128.0.0/14 subnet
- delete all these pods
- all should restart with 10.253.0.0/16 subnet and reach `Running` state
- the should be all managed by Cilium (confirm with `cilium status -n cilium`)

```
$ oc get pod -A -o wide --field-selector spec.nodeName=$TOCILIUM | awk '$7 ~ /^10\.1/ {print $1, $2}' | xargs -n 2 sh -c 'oc delete pod -n "$0" "$1"'
```

#### Step 5: uncordon the node

```
$ oc adm uncordon $TOCILIUM
```

#### Step 6: Delete ovs localnet on that node

```
$ oc label node $TOCILIUM io.cilium.migration/localnet=false --overwrite
node/bm4-3 labeled
```

That should trigger the change to remove ovs localnet from node 

Expected outcome

```
[core@bm4-3 ~]$ sudo ovs-vsctl list-br
br-ex
br-int
```

#### Step 7: Enable pnna

```
$ oc label node $TOCILIUM io.cilium.migration/no-localnet=true --overwrite
node/bm4-3 labeled
```

Check pnna is activated on that node

```
$ oc exec -it -n cilium cilium-wvhfk -c cilium-agent -- cilium-dbg shell
bm4-3> db/show privnet-node-attachments
Origin                                      Interface          ParentInterface   Type           Config   NodeSelected   Network   Subnets         Conflict   Status
PrivateNetworkNodeAttachment/pnet1-attach   bond0.1664 (176)   N/A               user-managed   N/A      true           pnet1     <all-subnets>   none       Done (37.1s ago)
PrivateNetworkNodeAttachment/pnet2-attach   bond0.1665 (178)   N/A               user-managed   N/A      true           pnet2     <all-subnets>   none       Done (37.1s ago)
```

#### Step 8: migrate virtual machines back

(optional)

Update the affinity

```yaml
apiVersion: kubevirt.io/v1
kind: VirtualMachine
metadata:
  name: fedora-b
  namespace: tenant-b
spec:
  template:
    spec:
      affinity:
        nodeAffinity:
          requiredDuringSchedulingIgnoredDuringExecution:
            nodeSelectorTerms:
            - matchExpressions:
              - key: kubernetes.io/hostname
                operator: In
                values:
                - bm4-3
```

Edit does not do anything yet, it will be checked upon live migration that is going to be triggered by live nad change along with extra annotation

Annotate **both vm and vmi** with privnet 

```yaml
apiVersion: kubevirt.io/v1
kind: VirtualMachine
metadata:
  name: fedora-b
  namespace: tenant-b
spec:
    template:
        metadata:
            annotations:
                privnet.isovalent.com/secondary-network-attachments: '[{"network": "pnet2", "ipv4": "65.65.65.151"}]'
        spec:
            networks:
            - multus:
                networkName: pnet2-subnet-0
              name: net1
```

**need example for vmi**

That should also not trigger migration yet

Patch virtual machine with new nad

#### Notes

Evicetion: It may be required to kill kube-apiserver-guard pod e.g.

```
error when evicting pods/"kube-apiserver-guard-bm4-2" -n "openshift-kube-apiserver" (will retry after 5s): Cannot evict pod as it would violate the pod's disruption budget.
evicting pod openshift-kube-apiserver/kube-apiserver-guard-bm4-2
```

```
$ oc delete pod kube-apiserver-guard-bm4-2 -n openshift-kube-apiserver
pod "kube-apiserver-guard-bm4-2" deleted from openshift-kube-apiserver namespace
```

```
node/bm4-2 drained
```

Daemonset pods delete: authentication cluster operator may degrade like below however after just waiting a bit it goes back to available state... however later on it again degrades so not sure...

```
$ oc get co
NAME                                       VERSION   AVAILABLE   PROGRESSING   DEGRADED   SINCE   MESSAGE
authentication                             4.22.2    False       False         False      14s     OAuthServerRouteEndpointAccessibleControllerAvailable: Get "https://oauth-openshift.apps.bm4.domain.com/healthz": context deadline exceeded (Client.Timeout exceeded while awaiting headers)
```

#### After last node

NNCP should be ignored for ovs localnet

```
localnet-vlan1664           Ignored     NoMatchingNode
localnet-vlan1665           Ignored     NoMatchingNode
no-localnet-vlan1664        Available   SuccessfullyConfigured
no-localnet-vlan1665        Available   SuccessfullyConfigured
```

no localnet ovs should be deployed on every node i.e. no ovs localnet

```yaml
status:
  conditions:
  - lastHeartbeatTime: "2026-11-29T17:08:42Z"
    lastTransitionTime: "2026-11-29T17:08:42Z"
    message: 3/3 nodes successfully configured
    reason: SuccessfullyConfigured
    status: "True"
    type: Available
```

all pods should be cilium managed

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
Cluster Pods:          175/173 managed by Cilium
```

no pod should be with 10.128.0.0/14 ip address

```
$ oc get pod -o wide -A | grep 10.1 | wc -l
0
```

### Delete ovs localnet and cudn

Delete nncp for localnet (both create and absent)

```
[core@bm4-1 ~]$ oc delete nncp localnet-vlan1664 
nodenetworkconfigurationpolicy.nmstate.io "localnet-vlan1664" deleted
[core@bm4-1 ~]$ oc delete nncp localnet-vlan1665 
nodenetworkconfigurationpolicy.nmstate.io "localnet-vlan1665" deleted
[core@bm4-1 ~]$ oc delete nncp no-localnet-vlan1664
nodenetworkconfigurationpolicy.nmstate.io "no-localnet-vlan1664" deleted
[core@bm4-1 ~]$ oc delete nncp no-localnet-vlan1665 
nodenetworkconfigurationpolicy.nmstate.io "no-localnet-vlan1665" deleted
```

Delete labels

```
$ oc label node bm4-1 io.cilium.migration/localnet-
node/bm4-1 unlabeled
$ oc label node bm4-2 io.cilium.migration/localnet-
node/bm4-2 unlabeled
$ oc label node bm4-3 io.cilium.migration/localnet-
node/bm4-3 unlabeled
```

Delete cudn

```
[core@bm4-1 ~]$ oc delete -f cudn.yaml 
clusteruserdefinednetwork.k8s.ovn.org "cudn-1" deleted
[core@bm4-1 ~]$ oc delete -f cudn2.yaml 
clusteruserdefinednetwork.k8s.ovn.org "cudn-2" deleted
[core@bm4-1 ~]$ 
```

### Modify pnna

PrivateNetworkNodeAttachment does not need label anymore i.e. remove 

```yaml
spec:
  nodeSelector:
    matchLabels:
      io.cilium.migration/no-localnet: "true"
```

Delete labels

```
$ oc label node bm4-1 io.cilium.migration/no-localnet-
node/bm4-1 unlabeled
$ oc label node bm4-2 io.cilium.migration/no-localnet-
node/bm4-2 unlabeled
$ oc label node bm4-3 io.cilium.migration/no-localnet-
node/bm4-3 unlabeled
```

### Change Cilium

Delete CiliumNodeConfig and unapply labels

```
[core@bm4-1 ~]$ oc delete ciliumnodeconfigs.cilium.io -n cilium cilium-default 
ciliumnodeconfig.cilium.io "cilium-default" deleted from cilium namespace
[core@bm4-1 ~]$ oc label node bm4-1 io.cilium.migration/cilium-default-
node/bm4-1 unlabeled
[core@bm4-1 ~]$ oc label node bm4-2 io.cilium.migration/cilium-default-
node/bm4-2 unlabeled
[core@bm4-1 ~]$ oc label node bm4-3 io.cilium.migration/cilium-default-
node/bm4-3 unlabeled
```

Remove all the extra ciliumconfig specs that were done for migration

```yaml
spec:
  operator:
    unmanagedPodWatcher:
      restart: false                # Don't restart unmigrated pods
  cni:
    customConf: true                # Don't install a CNI configuration file
    uninstall: false                # Don't remove CNI configuration on shutdown
  bpf:
    hostLegacyRouting: true         # Allow for routing between Cilium and the existing overlay
  policyEnforcementMode: "never"    # Disable policy enforcement
```

Restart cilium

```
oc rollout restart deployment cilium-operator -n cilium
oc rollout restart daemonset cilium -n cilium
```

### Multus configuration change

Current

```
apiVersion: v1
data:
  daemon-config.json: |
    {
        "cniVersion": "0.3.1",
        "chrootDir": "/hostroot",
        "logToStderr": true,
        "logLevel": "verbose",
        "binDir": "/var/lib/cni/bin",

        "perNodeCertificate": {
          "enabled": true,
          "bootstrapKubeconfig": "/var/lib/kubelet/kubeconfig",
          "certDir": "/etc/cni/multus/certs",
          "certDuration": "24h"
        },

        "cniConfigDir": "/host/etc/cni/net.d",
        "multusConfigFile": "auto",
        "multusAutoconfigDir": "/host/run/multus/cni/net.d",
        "namespaceIsolation": true,
        "globalNamespaces": "default,openshift-multus,openshift-sriov-network-operator,openshift-cnv",
        "readinessindicatorfile": "/host/run/multus/cni/net.d/10-ovn-kubernetes.conf",
        "daemonSocketDir": "/run/multus/socket",
        "socketDir": "/host/run/multus/socket",
        "auxiliaryCNIChainName": "vendor-cni-chain"
    }
kind: ConfigMap
metadata:
  creationTimestamp: "2026-11-26T17:46:14Z"
  labels:
    app: multus
    tier: node
  name: multus-daemon-config
  namespace: openshift-multus
  ownerReferences:
  - apiVersion: operator.openshift.io/v1
    blockOwnerDeletion: true
    controller: true
    kind: Network
    name: cluster
    uid: b938e933-2b1e-409c-850e-2e42919f85dc
  resourceVersion: "5300"
  uid: 57bc5d69-0b50-4568-bc70-50efcdae6744
```

Change readinessindicatorfile to /host/run/multus/cni/net.d/05-cilium.conflist

Not sure if it is really needed...

## Step 5: Re-enable OpenShift operator management

Run without any modifications
- set cluster network type (cni, cidr)
- set cluster operator network type (cni, cidr, disable kube proxy)
- [output](./step5.md)

## Step 6: Machine Config Operator controlled cluster restart

Run without any modifications
- set cluster network type (cni, cidr)
- set cluster operator network type (cni, cidr, disable kube proxy)
- [output](./step6.md)

## Step 7: Wait cluster ready

Run without any modifications

## Step 8: Post migration

Run without any modifications
- remove br-ex from cilium managed devices and restart cilium agent and operator
- (optional) approve install plan
- remove namespace `openshift-ovn-kubernetes`

## Success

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
Cluster Pods:          178/176 managed by Cilium
```

![kpi](./kpi.png)

[[Back]](../README.md)