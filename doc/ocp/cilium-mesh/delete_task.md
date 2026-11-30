# Cilium Cluster Mesh - Delete via Task

## Input

```
[
  {
    "cilium-mesh": {
      "feature": {
        "mesh-id": 1,
        "mesh-name": "ocp",
        "api-server-enabled": true,
        "node-port": 32379,
        "kvstore-enabled": false,
        "replicas": 1,
        "auth-mode": "cluster",
        "issuer": "cilium",
        "cluster-issuer": null
      },
      "cluster": [
        {
          "mesh-ip": "10.10.10.100,
          "mesh-port": 32380,
          "mesh-name": "inb"
        }
      ],
      "timescape": {}
    }
  }
]
```

Notes:
- [timescape](./disable_timescape.md), [cluster](./delete_cluster.md) and [feature](./disable.md) trigger workflow execution with optional input parameters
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