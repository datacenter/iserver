# NFS CSI - Delete via Task

## Input

```json
[
    {
        "nfs": {
            "feature": {
                "version": "4.3.16"
            },
            "sc": {
                "name": "nfs-csi",
                "server": "10.10.10.10",
                "share": "/mnt/my_shares",
                "test": true
            }
        }
    }
]
```

Notes:
- [feature](./disable.md) and [sc](./delete_sc.md) trigger workflow execution with optional input parameters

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