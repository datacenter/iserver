# Grafana Operator - Create via Task

[[Back]](./README.md)

## Input

```json
[
    {
        "grafana": {
            "operator": {},
            "instance": [
                {
                    "instance": "testa",
                    "username": "usera",
                    "password": "pass",
                    "prometheus": true,
                    "datasource": "k8s",
                    "crd": [
                      "file-or-directory"
                    ],
                    "fixup": true
                },
                {
                    "instance": "testb",
                    "username": "userb",
                    "password": "pass",
                    "prometheus": true,
                    "datasource": "k8s"
                }
            ]
        }
    }
]
```

Notes:
- [operator](./create_operator.md) and [instance](./create_instance.md) trigger workflow execution with optional input parameters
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