# Virtual Machine Placement using Affinity

[[Back]](../../README.md)

## Preferred target (preferredDuringSchedulingIgnoredDuringExecution)

`VirtualMachine` can be configured to prefer a specific node or group of nodes during normal scheduling and evacuations. It is preference as such in case when node is full or down, the target node can be different.

```yaml
apiVersion: kubevirt.io/v1
kind: VirtualMachine
metadata:
  name: fedora-a
  namespace: tenant-a
spec:
  template:
    spec:
      affinity:
        nodeAffinity:
          preferredDuringSchedulingIgnoredDuringExecution:
          - weight: 100
            preference:
              matchExpressions:
              - key: kubernetes.io/hostname
                operator: In
                values:
                - bm4-3
```

The items in `preferredDuringSchedulingIgnoredDuringExecution` are `PreferredSchedulingTerm` objects containing two top-level fields: `weight` (1-100) and `preference`
- the sum of `weight` does not need to be 100, or any other value. Each item's weight is simply an independent integer between 1 and 100 (inclusive).
- `preference` can have only one object that is either `matchExpressions` or `matchFields`
- `matchExpressions` matches node labels using operators such as `In`, `NotIn`, `Exists`, `DoesNotExist`, `Gt`, `Lt`
- `matchFields` node metadata/spec fields directly using `In` and `NotIn`

NodeAffinity scoring plugin
- filter phase: scheduler eliminates the nodes that cannot run pod e.g., cordoned, not enough cpu/ram, fail tains/tolerations
- score phase: sum `weight` for every node matched by `PreferredSchedulingTerm` object
- normalization phase: candidate nodes' score must be normalized onto a 0–100 plugin scale using  `((nodeScore / maxPossibleScore) * 100)` formula. Then it will be combined with other scheduler plugins like e.g. `NodeResourcesFit`

## Strict target (requiredDuringSchedulingIgnoredDuringExecution)

VirtualMachine` can be configured to strictly prefer node or group of nodes.

```yaml
apiVersion: kubevirt.io/v1
kind: VirtualMachine
metadata:
  name: fedora-a
  namespace: tenant-a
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
                - bm4-1
                - bm4-3
```

`nodeSelectorTerms` is the only choice under `requiredDuringSchedulingIgnoredDuringExecution`. Inside you can use `matchExpressions`, `matchFields` or both (**OR** logic)
- `matchExpressions` matches node labels using operators such as `In`, `NotIn`, `Exists`, `DoesNotExist`, `Gt`, `Lt`
- `matchFields` node metadata/spec fields directly using `In` and `NotIn`
- items inside `matchEpressions` and `matchFields` follow **AND** logic

Example

```yaml
affinity:
  nodeAffinity:
    requiredDuringSchedulingIgnoredDuringExecution:
      nodeSelectorTerms:
      # Term 1: Node is in zone-a AND has high-speed NICs
      - matchExpressions:
        - key: topology.kubernetes.io/zone
          operator: In
          values:
          - zone-a
        - key: network.kubevirt.io/speed
          operator: In
          values:
          - 25g
      # OR Term 2: Node is specifically named bm4-3 (using matchFields)
      - matchFields:
        - key: metadata.name
          operator: In
          values:
          - bm4-3
```

## Two stage: strict and preferred

- Step 1: Hard filter defined with `requiredDuringSchedulingIgnoredDuringExecution` selects the candidate nodes
- Step 2: Soft ranking defined with `preferredDuringSchedulingIgnoredDuringExecution` will calcuate score per node that satisfies both Step 1 and 2

```yaml
apiVersion: kubevirt.io/v1
kind: VirtualMachine
metadata:
  name: fedora-a
  namespace: tenant-a
spec:
  template:
    spec:
      affinity:
        nodeAffinity:
          # 1. Hard filter: node MUST have the bridge label
          requiredDuringSchedulingIgnoredDuringExecution:
            nodeSelectorTerms:
            - matchExpressions:
              - key: network.kubevirt.io/br-bond0-1665
                operator: In
                values:
                - "true"
          # 2. Soft ranking: among nodes with the bridge, prefer bm4-3
          preferredDuringSchedulingIgnoredDuringExecution:
          - weight: 100
            preference:
              matchFields:
              - key: metadata.name
                operator: In
                values:
                - bm4-3
```

## Affinity change

Affinity is inside `spec.template.spec` as such patching it on a running VM updates the VirtualMachine template without immediate action. It will take effect durin ext migration, evacuation or reboot of the virtual machine.

When affinity is patched
1. The VirtualMachine template is updated immediately, and KubeVirt marks status.printableStatus / spec as needing a restart (RestartRequired condition) for the template change to apply to the active vmi.
2. The currently running vmi and its virt-launcher pod stay untouched on their current node with zero disruption.
3. The new affinity rules take effect on the next lifecycle event—either when the VM is restarted/recreated, or when a node drain / manual live migration (vmim) creates a new target virt-launcher pod (which inherits the updated spec.template affinity rules).

Example

```
oc patch vm fedora-a -n tenant-a --type='merge' -p '{
  "spec": {
    "template": {
      "spec": {
        "affinity": {
          "nodeAffinity": {
            "preferredDuringSchedulingIgnoredDuringExecution": [
              {
                "weight": 100,
                "preference": {
                  "matchExpressions": [
                    {
                      "key": "kubernetes.io/hostname",
                      "operator": "In",
                      "values": ["bm4-3"]
                    }
                  ]
                }
              }
            ]
          }
        }
      }
    }
  }
}'
```

[[Back]](../../README.md)