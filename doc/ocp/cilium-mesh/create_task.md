# Cilium Cluster Mesh - Create via Task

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
- [feature](./enable.md), [cluster](./create_cluster.md) and [timescape](./enable_timescape.md) trigger workflow execution with optional input parameters
- feature.ca-crt and feature.ca-key filenames
  - can be relative and then expected to be in the same directory as task.json file
  - can be absolute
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