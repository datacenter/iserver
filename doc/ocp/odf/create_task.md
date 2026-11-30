# OpenShift Data Foundation (ODF) - Create via Task

[[Back]](./README.md)

## Input

```json
[
    {
        "odf": {
            "operator": {},
            "cluster": {
                "replica": 3,
                "count": 2,
                "nfs": true,
                "default_sc": true,
                "flexible": true
            }
        }
    }
] 
```

Notes:
- [operator](./create_operator.md) and [cluster](./create_cluster.md) trigger workflow execution with optional input parameters
- not all workflows have to be defined however be aware of workflow execution requirements and dependencies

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