# NVIDIA GPU Operator - Create via Task

[[Back]](./README.md)

## Input

```json
[
    {
        "gpu": {
            "operator": {
                "channel": "abc"
            },
            "policy": {
                "filename": "xyz"
            },
            "dashboard": {}
        }
    }
]
```

Notes:
- [operator](./create_operator.md), [policy](./create_policy.md) and [dashboard](./create_dashboard.md) trigger workflow execution with optional input parameters
- not all workflows have to be defined however be aware of workflow execution requirements and dependencies
- policy.filename is optional must contain ClusterPolicy CRD in YAML format, keep name to 'gpu-cluster-policy' value
  - the path defined in policy.filename can be relative and then expected to be in the same directory as task.json file
  - the path defined in policy.filename can be absolute

## Requirements

None

## Configurable options

```
# iserver set ocp task 
  --cluster TEXT   Cluster Name
  --filename TEXT  Tasks filename
  --validate       Validate only
  --break          Break on error
  --no-confirm     Confirmation mode
```

[[Back]](./README.md)