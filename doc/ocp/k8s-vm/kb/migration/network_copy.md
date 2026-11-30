# Virtual Machine migration data transfer

[[Back]](./README.md)

The virtual machine data that needs to be transferred to target node is Guest RAM + non-shared disks (containerDisk, emptyDisk, cloudInit).

The actual transfer can be shared with main kubernetes interface or use dedicated live-migration-network. By default there is no upper limit for migration traffic but it can be throttled using `bandwidthPerMigration` parameter in HyperConverged CR or MigrationPolicy.

## Live migration network

To use a dedicated migration network in OpenShift Virtualization (spec.liveMigrationConfig.network), KubeVirt requires two things on that NetworkAttachmentDefinition:
1. It must exist in the openshift-cnv namespace (or be referenced as <namespace>/<name>).
2. It must have IPAM configured (such as whereabouts) so KubeVirt's migration interface (net1) automatically receives an IP address on each virt-launcher pod.

```yaml
apiVersion: k8s.cni.cncf.io/v1
kind: NetworkAttachmentDefinition
metadata:
  name: live-migration-net
  namespace: openshift-cnv
spec:
  config: |-
    {
      "cniVersion": "0.3.1",
      "name": "live-migration-net",
      "type": "bridge",
      "bridge": "br-bond0-1664",
      "mtu": 1500,
      "ipam": {
        "type": "whereabouts",
        "range": "172.31.164.0/24"
      }
    }
```

```
$ oc patch hyperconverged kubevirt-hyperconverged -n openshift-cnv --type='merge' -p '{
  "spec": {
    "liveMigrationConfig": {
      "network": "live-migration-net"
    }
  }
}'
```

Note: it will work for newly scheduled migrations, not change existing migration

## Packet flow

In KubeVirt, live migration traffic flows from virt-handler (host network on bm4-1) directly to the target virt-launcher pod IP via virt-handler's direct migration proxy on ports 49152–49153 (mapped to targetDirectMigrationNodePorts).

## Encryption

Because live migration copies raw guest memory pages (which can contain passwords, encryption keys, and sensitive application data) across the network, OpenShift Virtualization encrypts libvirt/QEMU migration streams with mTLS (mutual TLS) out of the box using short-lived certificates rotated automatically by virt-handler

Check your HyperConverged CR in openshift-cnv to ensure disableTLS is not set to true

```
oc get hyperconverged kubevirt-hyperconverged -n openshift-cnv -o jsonpath='{.spec.liveMigrationConfig}' | jq .
```

If disableTLS is omitted or false, all live migration traffic is encrypted via TLS 1.3—even when routed over your dedicated secondary live-migration-net (br-bond0-1664).

## Where is network attached?

No, the live migration network is not attached to the Virtual Machine's guest NICs, and the guest OS is completely unaware of it.

When you define liveMigrationConfig.network (such as your live-migration-net NAD), KubeVirt attaches that interface strictly to the virt-launcher pod's network namespace (for example, as net1 or net2 inside the container) for exclusive use by QEMU/libvirt and virt-handler during memory transfers.

1. Pod-Level Attachment Only:

KubeVirt injects the k8s.v1.cni.cncf.io/networks annotation onto the virt-launcher pod so Multus CNI creates the secondary interface inside the pod. However, KubeVirt does not create a matching interface device in the QEMU/libvirt domain XML for that migration network.

2. Guest OS Visibility:

Inside your Alpine or Fedora guest OS (ip link / ip addr), you will only see the virtual NICs explicitly declared under spec.template.spec.domain.devices.interfaces in your VirtualMachine manifest. The guest OS cannot see, sniff, or send packets over the 172.31.164.0/24 migration network—ensuring tenant VMs cannot eavesdrop on or interfere with hypervisor-level memory transfers.

[[Back]](./README.md)