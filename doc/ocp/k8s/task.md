# Kubernetes Task Library

[[Back]](./README.md)

>[!CAUTION]
>The k8s dict keys may be duplicated. The keys in k8s define the task type and the examples below may show different input values for the same task type

```json
[
    {
        "k8s": {
            "namespace": {
                "name": "aaa",
                "ignore-kubemacppool": true
            },
            "nncp": {
                "policy": "eno6-dhcpv4",
                "ip": [
                    {
                        "interface": "eno6",
                        "ipv4": {
                            "enabled": true,
                            "dhcp": true
                        },
                        "ipv6": {
                            "enabled": false
                        }
                    }
                ]
            },
            "nncp": {
                "policy": "eno6-static-ipv4",
                "ip": [
                    {
                        "interface": "eno6",
                        "ipv4": {
                            "enabled": true,
                            "ip": "10.66.66.66/24"
                        },
                        "ipv6": {
                            "enabled": false
                        }
                    }
                ]
            },
            "nncp": {
                "policy": "eno6-no-address",
                "ip": [
                    {
                        "interface": "eno6",
                        "ipv4": {
                            "enabled": false
                        },
                        "ipv6": {
                            "enabled": false
                        }
                    }
                ]
            },
            "nncp": {
                "policy": "eno6-unconfigured-down",
                "ip": [
                    {
                        "interface": "eno6",
                        "up": false,
                        "ipv4": {
                            "enabled": false
                        },
                        "ipv6": {
                            "enabled": false
                        }
                    }
                ]
            },
            "nncp": {
                "policy": "vlan666",
                "vlan": [
                    {
                        "interface": "eno6",
                        "vlan": 666
                    }
                ]
            },
            "nncp": {
                "policy": "vlan666-with-ip",
                "vlan": [
                    {
                        "interface": "eno6",
                        "vlan": 666,
                        "ipv4": {
                            "enabled": true,
                            "ip": "10.66.66.66/24"
                        }
                    }
                ]
            },
            "nncp": {
                "policy": "bond666",
                "bond": [
                    {
                        "interface": "bond666",
                        "port": ["eno5", "eno6"],
                        "mode": "active-backup",
                        "miimon": 140,
                        "mtu": 1400
                    }
                ]
            },
            "nncp": {
                "policy": "br666",
                "lb": [
                    {
                        "interface": "br666",
                        "port": ["eno6"],
                        "stp": false
                    }
                ]
            },
            "nncp": {
                "policy": "route",
                "route": [
                    {
                        "destination": "100.65.0.0/24",
                        "interface": "ens11f0",
                        "gateway": "100.66.0.120",
                        "weight": 1,
                        "metric": 100,
                        "table-id": 254
                    }
                ]
            },
            "nncp": {
                "policy": "my-bridge-setup",
                "ip": [
                    {
                        "interface": "eno5",
                        "ipv4": {
                            "enabled": false
                        },
                        "ipv6": {
                            "enabled": false
                        }
                    },
                    {
                        "interface": "eno6",
                        "ipv4": {
                            "enabled": false
                        },
                        "ipv6": {
                            "enabled": false
                        }
                    }               
                ],
                "bond": [
                    {
                        "interface": "bond666",
                        "port": ["eno5", "eno6"],
                        "mode": "active-backup",
                        "miimon": 140,
                        "mtu": 1400
                    }
                ],
                "vlan": [
                    {
                        "interface": "bond666",
                        "vlan": 666,
                        "ipv4": {
                            "enabled": true,
                            "ip": "10.66.66.66/24"
                        }
                    }
                ],
                "route": [
                    {
                        "destination": "100.65.0.0/24",
                        "interface": "bond666.666",
                        "gateway": "10.66.66.254"
                    }
                ]
            }
        }
    }
]
```

[[Back]](./README.md)