# CUDN w/Localnet Topology - Step 5: Virtual Machine

[[Back]](./README.md) [[Prev](./pod.md)] [[Next]](./task.md)

`VirtualMachine` networking options
- **may** connect to Kubernetes POD CIDR as primary interface. If it does, the default route is via this interface
- **may** connect to `ClusterUserDefinedNetwork` as primary interface
- **may** connect to localnet `ClusterUserDefinedNetwork` via secondary interface

In case of localnet `ClusterUserDefinedNetwork` secondary connection
- no `Namespace` label required
- [ClusterUserDefinedNetwork](./cudn.md) must be configured with `role:Secondary`
- `VirtualMachine` selects `NetworkAttachmentDefinition` created by `ClusterUserDefinedNetwork`

```yaml
  template:
    spec:
      domain:
        devices:
          interfaces:
          - bridge: {}
            name: net1
      networks:
      - multus:
          networkName: tenant-a/lnet-y
        name: net1
```

## Example

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: c8kv1-day0
  namespace: tenant-a
data:
  iosxe_config.txt: |-
    hostname c8kv1
    ip domain name domain.com
    aaa new-model
    aaa authentication login default local
    aaa authorization exec default local
    username admin privilege 15 secret password
    no ip http secure-server
    crypto key generate rsa modulus 2048
    ip ssh version 2
    interface GigabitEthernet1
      ip address dhcp
      no shutdown
    interface GigabitEthernet2
      ip address dhcp
      no shutdown
    ip http secure-server
    line con 0
      length 0
    line vty 0 4
      length 0
---
apiVersion: kubevirt.io/v1
kind: VirtualMachine
metadata:
  name: c8kv1
  namespace: tenant-a
spec:
  dataVolumeTemplates:
  - apiVersion: cdi.kubevirt.io/v1beta1
    kind: DataVolume
    metadata:
      name: c8kv1
      namespace: tenant-a
    spec:
      pvc:
        accessModes:
        - ReadWriteOnce
        resources:
          requests:
            storage: 10Gi
        storageClassName: lvms-vg1
        volumeMode: Block
      source:
        http:
          url: http://my-image-server.domain.com/c8000v-universalk9_8G_serial.17.06.05.qcow2
  runStrategy: Always
  template:
    metadata:
      labels:
        app: c8kv1
        kubevirt.io/domain: c8kv1
    spec:
      domain:
        cpu:
          cores: 1
          sockets: 1
          threads: 1
        devices:
          disks:
          - disk:
              bus: virtio
            name: rootdisk
          - cdrom:
              bus: sata
              readyOnly: true
            name: day0
          interfaces:
          - binding:
              name: l2bridge
            name: default
          - bridge: {}
            name: net1
          rng: {}
        resources:
          requests:
            memory: 4Gi
      evictionStrategy: LiveMigrate
      hostname: c8kv1
      networks:
      - name: default
        pod: {}
      - multus:
          networkName: tenant-a/lnet-y
        name: net1
      nodeSelector:
        kubernetes.io/hostname: bm1-1
      volumes:
      - dataVolume:
          name: c8kv1
          namespace: tenant-a
        name: rootdisk
      - configMap:
          name: c8kv1-day0
          namespace: tenant-a
        name: day0
```

[[Back]](./README.md) [[Prev](./pod.md)] [[Next]](./task.md)