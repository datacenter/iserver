# Container Virtualization Operator - Create via Task

[[Back]](./README.md)

## Input

```
[
    {
        "cnv": {
            "operator": {
                "channel": "xyz"
            },
            "instance": {
                "filename": "xyz"
            }
        }
    }
]
```

Notes:
- [operator](./create_operator.md) and [instance](./create_instance.md) trigger workflow execution with optional input parameters
- not all workflows have to be defined however be aware of workflow execution requirements and dependencies
- instance.filename is optional must contain HyperConverged CRD in YAML format
  - the path defined in instance.filename can be relative and then expected to be in the same directory as task.json file
  - the path defined in instance.filename can be absolute
- operator.channel and instance.filename are optional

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