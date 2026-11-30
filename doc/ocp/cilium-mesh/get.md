# Cilium Cluster Mesh - Get

## Workflow

- check cilium cni operator state
- check current cilium configuration
- get cilium mesh configuration
- get cilium cluster mesh state on every cilium agent

## Requirements

None

## Configurable options

```
# iserver get ocp cilium mesh
  --cluster TEXT     Cluster Name
```

## Example (view:state)

```
# iserver get ocp cilium mesh --cluster bm1 

OpenShift Workflow - Cilium Cluster Mesh - Get Information
==========================================================

OpenShift Cluster: bm1
Cilium cni found
Cluster mesh enabled

+----+--------------+------------+--------------+--------------+---------+--------------+------+-------------+-------+
| ID | Cluster Name | Cluster ID | Cluster IP   | Cluster Port | Summary | Cilium Agent | Node | Node IP     | Ready |
+----+--------------+------------+--------------+--------------+---------+--------------+------+-------------+-------+
| 1  | inb1         | 2          | 20.20.20.100 | 32380        | 1/1     | cilium-ghwbk | bm1  | 10.10.10.10 | ✓     | 
+----+--------------+------------+--------------+--------------+---------+--------------+------+-------------+-------+

View: state (def), config, all
```

## Example (view:config)

```
# iserver get ocp cilium mesh --cluster bm1 -v config

OpenShift Cluster: bm1
Cilium cni found
Cluster mesh enabled
Cluster mesh configuration

~~~
cluster:
  id: 1
  name: ocp
clustermesh:
  apiserver:
    kvstoremesh:
      enabled: false
    nodePort: 32379
    replicas: 1
    service: {}
    tls:
      authMode: cluster
      auto:
        certManagerIssuerRef:
          group: cert-manager.io
          kind: Issuer
          name: cilium
        certValidityDuration: 365
        enabled: true
        method: certmanager
    type: NodePort
  config:
    clusters:
    - ips:
      - 20.20.20.100
      name: inb1
      port: 32380
    enabled: true
  useAPIServer: true
~~~

View: state (def), config, all
```

[[Back]](./README.md)