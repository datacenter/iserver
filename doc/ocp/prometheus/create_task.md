# Prometheus Operator - Create via Task

[[Back]](./README.md)

## Input

```json
[
  {
    "prometheus": {
      "monitoring": {}
    }
  }
]
```

Notes:
- [monitoring](./enable_monitoring.md) trigger workflow execution with optional input parameters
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