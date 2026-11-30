# Virtual Machine migration settings

[[Back]](./README.md)

## HyperConverged CR

The HyperConverged Custom Resource is the single source of truth for OpenShift Virtualization. The configurations set in the HyperConverged CR serve as the single source of truth and the entrypoint for OpenShift Virtualization, and guide the behavior of the CRs such as KubeVirt CR.

OCP | API | Path to liveMigrationConfig
--- | --- | ---
up to 4.19 | hco.kubevirt.io/v1beta1 | spec.liveMigrationConfig
4.20+ | hco.kubevirt.io/v1 | spec.virtualization.liveMigrationConfig

liveMigrationConfig parameter | default | description
--- | --- | ---
network | --- | name of the `NetworkAttachmentDefinition` (e.g., live-migration-net) used for migration traffic
completionTimeoutPerGiB | 150sec | seconds allowed per GiB of VM RAM before aborting
progressTimeout | 150sec | seconds allowed with zero memory progress before aborting
allowAutoConverge | false | throttles guest vCPU when memory dirty rate exceeds bandwidth
allowPostCopy | false | allows switching to post-copy mode if pre-copy fails to converge
bandwidthPerMigration | 0 | caps network throughput per migration (e.g., 64Mi, 0 = unlimited)
parallelMigrationsPerCluster | 5 | concurrency limit
parallelOutboundMigrationsPerNode | 2 | concurrency limits
disableTLS | false | disables mTLS encryption on migration streams

Note: When you update liveMigrationConfig in the HyperConverged Custom Resource (CR), the HyperConverged Cluster Operator (HCO) reconciles the underlying KubeVirt CR immediately. The new settings take effect dynamically for all newly initiated migrations (including automatic evacuation retries), while any migration already in progress continues using the parameters it started with

```yaml
apiVersion: hco.kubevirt.io/v1
kind: HyperConverged
metadata:
  name: kubevirt-hyperconverged
  namespace: openshift-cnv
spec:
  virtualization:
    liveMigrationConfig:
      allowAutoConverge: false
      allowPostCopy: false
      completionTimeoutPerGiB: 150
      network: live-migration-net
      parallelMigrationsPerCluster: 5
      parallelOutboundMigrationsPerNode: 2
      progressTimeout: 150
```

### HCO to Kubevirt synchronization

>[!CAUTION]
>Do not modify Kubevirt resource manually, its configuration should be driven by HyperConverged custom resource

Confirm that the HCO operator synced your changes down to the underlying KubeVirt resource, expect conditions Available: True, Progressing: False, and Degraded: False.

```yaml
status:
  conditions:
  - lastProbeTime: "2026-11-20T13:39:37Z"
    lastTransitionTime: "2026-11-20T13:39:37Z"
    message: All components are ready.
    reason: AllComponentsReady
    status: "True"
    type: Available
  - lastProbeTime: "2026-11-20T13:39:37Z"
    lastTransitionTime: "2026-11-20T13:39:37Z"
    message: All components are ready.
    reason: AllComponentsReady
    status: "False"
    type: Progressing
  - lastProbeTime: "2026-11-20T13:39:37Z"
    lastTransitionTime: "2026-11-20T13:39:37Z"
    message: All components are ready.
    reason: AllComponentsReady
    status: "False"
    type: Degraded
  - lastProbeTime: "2026-11-20T10:49:38Z"
    lastTransitionTime: null
    message: All resources were created.
    reason: AllResourcesCreated
    status: "True"
    type: Created
```

## Migration Policy

MigrationPolicy (migrations.kubevirt.io/v1alpha1) is a cluster-scoped resource that overrides cluster-wide HyperConverged live migration settings for specific namespaces or VMs using label selectors. Any field omitted in a MigrationPolicy automatically falls back to the global defaults configured in your HyperConverged CR.

### Schema

```
$ oc explain migrationpolicy.spec --recursive
GROUP:      migrations.kubevirt.io
KIND:       MigrationPolicy
VERSION:    v1alpha1

FIELD: spec <Object>


DESCRIPTION:
    <empty>
FIELDS:
  allowAutoConverge     <boolean>
  allowPostCopy <boolean>
  allowWorkloadDisruption       <boolean>
  bandwidthPerMigration <Object>
  completionTimeoutPerGiB       <integer>
  selectors     <Object> -required-
    namespaceSelector   <map[string]string>
    virtualMachineInstanceSelector      <map[string]string>
```

### Selectors

Two possible selectors
- `namespaceSelector`: map of key: value labels that must match labels on the Namespacewhere the VM lives 
- `virtualMachineInstanceSelector`: map of key: value labels that must match labels on the VirtualMachineInstance (vmi) itself

Rules
- All listed labels must match (**AND** logic). If you specify two labels in `namespaceSelector` and one label in `virtualMachineInstanceSelector`, the namespace must carry both namespace labels and the VMI must carry the VMI label for the policy to apply
- If `namespaceSelector` is omitted, the policy matches VMs in any namespace (as long as `virtualMachineInstanceSelector` matches).
• If `virtualMachineInstanceSelector` is omitted, the policy matches all VMs inside namespaces matching `namespaceSelector`.
• If selectors: {} is left completely empty, the policy acts as a catch-all global override for every VM in the cluster (with the lowest precedence, since it has 0 matching labels)

Precedence
- If a VM matches more than one MigrationPolicy, KubeVirt resolves the conflict deterministically
- Most matching labels wins: The policy with the highest total count of matching labels (summed across namespaceSelector and virtualMachineInstanceSelector) takes precedence
- Alphabetical tie-breaker: If two matching policies have the exact same number of matching labels, KubeVirt sorts the matching label keys alphabetically and picks the first one

```yaml
spec:
  selectors:
    namespaceSelector:
      environment: production
    virtualMachineInstanceSelector:
      kubevirt.io/size: large
```

You can always check `status.migrationState.migrationPolicyName` on any active or completed VMI or VMIM to confirm which policy was selected.

### Example: Namespace-Wide Policy (Target a Specific Tenant)

```yaml
apiVersion: migrations.kubevirt.io/v1alpha1
kind: MigrationPolicy
metadata:
  name: tenant-a-migration-policy
spec:
  allowAutoConverge: true
  allowPostCopy: false
  completionTimeoutPerGiB: 800
  selectors:
    namespaceSelector:
      kubernetes.io/metadata.name: tenant-a
```

### Example: High-Memory / Busy Database VMs (Enable Post-Copy & Higher Timeout)

```yaml
apiVersion: migrations.kubevirt.io/v1alpha1
kind: MigrationPolicy
metadata:
  name: heavy-memory-vms
spec:
  allowAutoConverge: true
  allowPostCopy: true
  completionTimeoutPerGiB: 1200
  selectors:
    virtualMachineInstanceSelector:
      workload-profile: memory-intensive
```

### Example: Bandwidth-Throttled Policy for Low-Priority VMs

```yaml
apiVersion: migrations.kubevirt.io/v1alpha1
kind: MigrationPolicy
metadata:
  name: throttle-dev-migrations
spec:
  bandwidthPerMigration: "64Mi"
  allowAutoConverge: true
  selectors:
    namespaceSelector:
      environment: dev
```

### Example: Combined Namespace + VM Label Selector (High Specificity)

```yaml
apiVersion: migrations.kubevirt.io/v1alpha1
kind: MigrationPolicy
metadata:
  name: prod-large-vms
spec:
  allowAutoConverge: true
  allowPostCopy: true
  bandwidthPerMigration: "500Mi"
  completionTimeoutPerGiB: 1000
  selectors:
    namespaceSelector:
      tier: production
    virtualMachineInstanceSelector:
      kubevirt.io/size: large
```

[[Back]](./README.md)