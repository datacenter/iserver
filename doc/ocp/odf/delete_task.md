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
- [operator](./delete_operator.md) and [cluster](./delete_cluster.md) trigger workflow execution with optional input parameters
- you can reuse exactly the same input file that was used for [create task](./create_task.md), some parameters may be silently ignored
- not all workflows have to be defined however be aware of workflow execution requirements and dependencies

## Requirements

None

## Configurable options

```
# iserver delete ocp task 
  --cluster TEXT   Cluster Name
  --filename TEXT  Tasks filename
  --validate       Validate only
  --break          Break on error
  --no-confirm     Confirmation mode
```

[[Back]](./README.md)