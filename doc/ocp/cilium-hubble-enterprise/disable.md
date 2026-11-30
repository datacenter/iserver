# Cilium Hubble Enterprise - Disable feature

## Workflow

tbd

## Requirements

None

## Expected outcome

tbd

## Configurable options

tbd

## Example

```
# iserver delete ocp cilium hubble-ent --cluster bm1 

OpenShift Workflow - Cilium Hubble Enterprise - Disable
=======================================================

OpenShift Cluster: bm1
Cilium cni found

+----+-----------+-------------------+----------+-----------------------------------------+----------+--------------------------+-------------+
| ID | Namespace | Name              | Revision | Updated                                 | Status   | Chart                    | App Version |
+----+-----------+-------------------+----------+-----------------------------------------+----------+--------------------------+-------------+
| 1  | cilium    | hubble-enterprise | 4        | 2026-10-14 19:51:25.272556752 +0000 UTC | deployed | hubble-enterprise-1.13.6 | 1.13.6      | 
+----+-----------+-------------------+----------+-----------------------------------------+----------+--------------------------+-------------+
Helm release will be uninstalled...
Helm release uninstalled
Wait for no Pod cilium/hubble-enterprise-cnnnc [timeout:60s]

Completed tasks
- Hubble enterprise feature disabled

+----+---------+--------------------------+----------------+---------+---------+--------------+
| ID | Target  | Scope                    | Workflow       | Changes | Success | Duration [s] |
+----+---------+--------------------------+----------------+---------+---------+--------------+
| 1  | ocp:bm1 | cilium-hubble-enterprise | delete feature | 8       | ✓       | 19           | 
+----+---------+--------------------------+----------------+---------+---------+--------------+
```

[[Back]](./README.md)