# Virtual Machine migration monitoring

[[Back]](./README.md)


## monitoring

how to track memory pages progress per vm?

## How to Measure Exact Breakdown on Your VMs

You can inspect the phase timestamps on any completed vmim (oc get vmim <name> -o yaml) to separate pod startup overhead (Pending → Running) from actual memory transfer time (Running → Succeeded).
If you are planning capacity or drain windows for larger production VMs, share their RAM size, storage type (RWX PVC vs. containerDisk), and NIC speed, and I can help estimate drain times or tune parallelMigrationsPerCluster and bandwidthPerMigration

##  Available Prometheus Metrics for Live Migration Steps


A. Phase & Lifecycle Metrics (From virt-controller)

These track the exact steps (Pending → Scheduling → Scheduled → PreparingTarget → TargetReady → Running → Succeeded/Failed):
• kubevirt_vmi_migrations_in_pending_phase, kubevirt_vmi_migrations_in_scheduling_phase, kubevirt_vmi_migrations_in_running_phase: Gauges showing how many VMs are currently sitting in each migration step.
• kubevirt_vmi_migration_phase_transition_time_from_creation_seconds: Histogram (labeled by phase) measuring how many seconds elapsed from vmim creation until each phase transition (Scheduling, Scheduled, PreparingTarget, TargetReady, Running, Succeeded, Failed).
• kubevirt_vmi_migration_succeeded & kubevirt_vmi_migration_failed: Counters/gauges tracking completed vs. failed migrations.
• kubevirt_vmi_migration_start_time_seconds & kubevirt_vmi_migration_end_time_seconds: Unix timestamps for start and completion.


B. Live Transfer & Bottleneck Metrics (From virt-handler / libvirt)

These show what happens inside the Running phase (the exact metrics we checked earlier in your virt-launcher logs):
• kubevirt_vmi_migration_data_processed_bytes & kubevirt_vmi_migration_data_remaining_bytes: How much RAM/disk data has transferred vs. how much remains (labeled by name and namespace).
• kubevirt_vmi_migration_memory_transfer_rate_bytes: Active network throughput in bytes/sec.
• kubevirt_vmi_migration_dirty_memory_rate_bytes: Guest OS memory dirty rate in bytes/sec (helpful to spot VMs failing to converge).
• kubevirt_vmi_migration_last_downtime_duration_seconds: Exact guest pause duration (cut-over time) during the final switchover.

## Useful PromQL Queries for Your Grafana Panels

You can use these queries directly in Grafana (with $namespace and $vmi template variables):

Current Active Migrations by Phase (State Timeline / Stat Panel)

sum(kubevirt_vmi_migrations_in_pending_phase)
sum(kubevirt_vmi_migrations_in_scheduling_phase)
sum(kubevirt_vmi_migrations_in_running_phase)

Duration Spent Reaching Each Migration Step (Bar Gauge / Table)

histogram_quantile(0.95, sum by (phase, le) (rate(kubevirt_vmi_migration_phase_transition_time_from_creation_seconds_bucket[15m])))

Live Migration Progress % for a Specific VM (Gauge / Time Series)

(
  kubevirt_vmi_migration_data_processed_bytes{namespace="$namespace", name="$vmi"}
  /
  kubevirt_vmi_migration_data_bytes_total{namespace="$namespace", name="$vmi"}
) * 100

Transfer Bandwidth vs. Guest Dirty Rate (Time Series — detects stalls)

# Network transfer rate (MB/s)
kubevirt_vmi_migration_memory_transfer_rate_bytes{namespace="$namespace", name="$vmi"} / 1024 / 1024

# Guest dirty memory rate (MB/s)
kubevirt_vmi_migration_dirty_memory_rate_bytes{namespace="$namespace", name="$vmi"} / 1024 / 1024


Final Guest Cut-Over Downtime in Milliseconds (Stat Panel)

kubevirt_vmi_migration_last_downtime_duration_seconds{namespace="$namespace", name="$vmi"} * 1000


## Grafana

Yes, you can build a Grafana dashboard that tracks both live migration phase transitions and real-time memory transfer progress, because OpenShift Virtualization (virt-controller and virt-handler) exposes dedicated Prometheus metrics out of the box.

https://kubevirt.io/user-guide/user_workloads/component_monitoring/
http://kubevirt.io/monitoring/metrics.html

OpenShift's built-in console under Observe → Dashboards already includes a default KubeVirt / VirtualMachineInstance Migrations dashboard, and you can build a custom Grafana panel layout against the same Prometheus/Thanos Querier data source

### Connecting Grafana on OpenShift

1. Data Source: Point Grafana's Prometheus data source to OpenShift's in-cluster thanos-querier route (https://openshift-monitoring.svc) using a ServiceAccount token with the cluster-monitoring-view ClusterRole.
2. Per-VM Historical Phase Timeline: Note that Prometheus phase metrics are aggregated histograms (kubevirt_vmi_migration_phase_transition_time_from_creation_seconds) rather than per-VM time series. If you want a per-VM Gantt chart showing the exact timestamps of Pending → Scheduling → PreparingTarget → Running → Succeeded for individual vmim objects, pair Prometheus with Loki / OpenShift Logging (parsing the virt-controller / virt-launcher JSON logs) or scrape VirtualMachineInstanceMigration objects via kube-state-metrics custom resource state configuration.

### per-vmim phast timestamps

to get per-vmim phase timestamps alongside KubeVirt's built-in live transfer metrics, configure kube-state-metrics to scrape VirtualMachineInstanceMigration custom resources and import the Grafana dashboard below.

Part 1: Expose Per-vmim Phase Metrics via kube-state-metrics

OpenShift Monitoring allows you to extend kube-state-metrics (or deploy a dedicated kube-state-metrics instance via User Workload Monitoring) to turn VirtualMachineInstanceMigration fields (status.phase, status.migrationState.sourceNode, status.migrationState.targetNode, and status.phaseTransitionTimestamps) into per-VM Prometheus metrics.

1. Enable User Workload Monitoring (if not already enabled)

apiVersion: v1
kind: ConfigMap
metadata:
  name: cluster-monitoring-config
  namespace: openshift-monitoring
data:
  config.yaml: |
    enableUserWorkload: true

2. Create the kube-state-metrics Custom Resource State ConfigMap

Create a ConfigMap in openshift-cnv (or a dedicated vmim-monitoring namespace) defining the vmim metrics:

apiVersion: v1
kind: ConfigMap
metadata:
  name: vmim-ksm-config
  namespace: openshift-cnv
data:
  config.yaml: |
    spec:
      resources:
        - groupVersionKind:
            group: kubevirt.io
            version: v1
            kind: VirtualMachineInstanceMigration
          labelsFromPath:
            namespace: [metadata, namespace]
            vmim_name: [metadata, name]
            vmi_name: [spec, vmiName]
            source_node: [status, migrationState, sourceNode]
            target_node: [status, migrationState, targetNode]
          metrics:
            - name: phase
              help: "Current phase of the VirtualMachineInstanceMigration"
              each:
                type: StateSet
                stateSet:
                  labelName: phase
                  path: [status, phase]
                  list:
                    - Pending
                    - Scheduling
                    - Scheduled
                    - PreparingTarget
                    - TargetReady
                    - Running
                    - Succeeded
                    - Failed
            - name: phase_transition_timestamp_seconds
              help: "Unix timestamp when the vmim entered each phase"
              each:
                type: Gauge
                gauge:
                  path: [status, phaseTransitionTimestamps]
                  labelFromKey: phase
                  valueFrom: [phaseTransitionTimestamp]

3. Deploy the Custom kube-state-metrics Instance & ServiceMonitor

Because OpenShift's core kube-state-metrics is managed by the Cluster Monitoring Operator (which overwrites manual edits), run a lightweight kube-state-metrics deployment in openshift-cnv with --custom-resource-state-config-file=/etc/ksm/config.yaml and scrape it with a ServiceMonitor

apiVersion: v1
kind: ServiceAccount
metadata:
  name: vmim-ksm
  namespace: openshift-cnv
---
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: vmim-ksm-reader
rules:
  - apiGroups: ["kubevirt.io"]
    resources: ["virtualmachineinstancemigrations"]
    verbs: ["list", "watch"]
  - apiGroups: ["apiextensions.k8s.io"]
    resources: ["customresourcedefinitions"]
    verbs: ["list", "watch"]
---
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRoleBinding
metadata:
  name: vmim-ksm-reader
roleRef:
  apiGroup: rbac.authorization.k8s.io
  kind: ClusterRole
  name: vmim-ksm-reader
subjects:
  - kind: ServiceAccount
    name: vmim-ksm
    namespace: openshift-cnv
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: vmim-kube-state-metrics
  namespace: openshift-cnv
spec:
  replicas: 1
  selector:
    matchLabels:
      app: vmim-kube-state-metrics
  template:
    metadata:
      labels:
        app: vmim-kube-state-metrics
    spec:
      serviceAccountName: vmim-ksm
      containers:
        - name: kube-state-metrics
          image: registry.k8s.io/kube-state-metrics/kube-state-metrics:v2.13.0
          args:
            - --port=8080
            - --custom-resource-state-only=true
            - --custom-resource-state-config-file=/etc/ksm/config.yaml
          ports:
            - name: http-metrics
              containerPort: 8080
          volumeMounts:
            - name: config
              mountPath: /etc/ksm
      volumes:
        - name: config
          configMap:
            name: vmim-ksm-config
---
apiVersion: v1
kind: Service
metadata:
  name: vmim-kube-state-metrics
  namespace: openshift-cnv
  labels:
    app: vmim-kube-state-metrics
spec:
  ports:
    - name: http-metrics
      port: 8080
      targetPort: http-metrics
  selector:
    app: vmim-kube-state-metrics
---
apiVersion: ://coreos.com
kind: ServiceMonitor
metadata:
  name: vmim-kube-state-metrics
  namespace: openshift-cnv
spec:
  selector:
    matchLabels:
      app: vmim-kube-state-metrics
  endpoints:
    - port: http-metrics
      interval: 5s

### Ready-to-Import Grafana Dashboard JSON

Save the JSON below as kubevirt-live-migration-dashboard.json and import it in Grafana (Dashboards → New → Import → Upload JSON file), selecting your OpenShift Prometheus / Thanos Querier data source.
It includes:
1. Active Migrations by Phase (Stat panels for Pending, Scheduling, Running, Succeeded, Failed)
2. Per-vmim Phase State Timeline (Visualizing Pending → Scheduling → PreparingTarget → Running → Succeeded for individual VMs using the custom kube-state-metrics series)
3. Live Data Transfer Progress (%) (Time series per VM)
4. Memory Transfer Bandwidth vs. Guest Dirty Rate (MB/s) (Time series to spot non-converging VMs)
5. Phase Transition Latency (p95 seconds) (Bar gauge from kubevirt_vmi_migration_phase_transition_time_from_creation_seconds_bucket)

```
{
  "annotations": {
    "list": []
  },
  "editable": true,
  "fiscalYearStartMonth": 0,
  "graphTooltip": 1,
  "id": null,
  "links": [],
  "liveNow": true,
  "panels": [
    {
      "datasource": { "type": "prometheus", "uid": "${DS_PROMETHEUS}" },
      "fieldConfig": {
        "defaults": {
          "mappings": [],
          "thresholds": {
            "mode": "absolute",
            "steps": [
              { "color": "blue", "value": null },
              { "color": "orange", "value": 1 }
            ]
          }
        }
      },
      "gridPos": { "h": 4, "w": 6, "x": 0, "y": 0 },
      "id": 1,
      "options": { "colorMode": "background", "graphMode": "none", "reduceOptions": { "calcs": ["lastNotNull"] } },
      "targets": [
        {
          "expr": "sum(kubevirt_vmi_migrations_in_pending_phase) or vector(0)",
          "legendFormat": "Pending",
          "refId": "A"
        }
      ],
      "title": "Pending (Backoff / Queue)",
      "type": "stat"
    },
    {
      "datasource": { "type": "prometheus", "uid": "${DS_PROMETHEUS}" },
      "fieldConfig": {
        "defaults": {
          "thresholds": {
            "mode": "absolute",
            "steps": [
              { "color": "blue", "value": null },
              { "color": "yellow", "value": 1 }
            ]
          }
        }
      },
      "gridPos": { "h": 4, "w": 6, "x": 6, "y": 0 },
      "id": 2,
      "options": { "colorMode": "background", "graphMode": "none", "reduceOptions": { "calcs": ["lastNotNull"] } },
      "targets": [
        {
          "expr": "sum(kubevirt_vmi_migrations_in_scheduling_phase) or vector(0)",
          "legendFormat": "Scheduling",
          "refId": "A"
        }
      ],
      "title": "Scheduling / Preparing Target",
      "type": "stat"
    },
    {
      "datasource": { "type": "prometheus", "uid": "${DS_PROMETHEUS}" },
      "fieldConfig": {
        "defaults": {
          "thresholds": {
            "mode": "absolute",
            "steps": [
              { "color": "green", "value": null }
            ]
          }
        }
      },
      "gridPos": { "h": 4, "w": 6, "x": 12, "y": 0 },
      "id": 3,
      "options": { "colorMode": "background", "graphMode": "none", "reduceOptions": { "calcs": ["lastNotNull"] } },
      "targets": [
        {
          "expr": "sum(kubevirt_vmi_migrations_in_running_phase) or vector(0)",
          "legendFormat": "Running",
          "refId": "A"
        }
      ],
      "title": "Active Running Migrations",
      "type": "stat"
    },
    {
      "datasource": { "type": "prometheus", "uid": "${DS_PROMETHEUS}" },
      "fieldConfig": {
        "defaults": {
          "thresholds": {
            "mode": "absolute",
            "steps": [
              { "color": "green", "value": null },
              { "color": "red", "value": 1 }
            ]
          }
        }
      },
      "gridPos": { "h": 4, "w": 6, "x": 18, "y": 0 },
      "id": 4,
      "options": { "colorMode": "background", "graphMode": "none", "reduceOptions": { "calcs": ["lastNotNull"] } },
      "targets": [
        {
          "expr": "sum(kubevirt_customresource_phase{phase=\"Failed\"}) or vector(0)",
          "legendFormat": "Failed",
          "refId": "A"
        }
      ],
      "title": "Failed VMIM Objects",
      "type": "stat"
    },
    {
      "datasource": { "type": "prometheus", "uid": "${DS_PROMETHEUS}" },
      "fieldConfig": {
        "defaults": {
          "mappings": [
            { "options": { "1": { "color": "orange", "text": "Pending" } }, "type": "value" },
            { "options": { "2": { "color": "yellow", "text": "Scheduling" } }, "type": "value" },
            { "options": { "3": { "color": "light-yellow", "text": "Scheduled" } }, "type": "value" },
            { "options": { "4": { "color": "blue", "text": "PreparingTarget" } }, "type": "value" },
            { "options": { "5": { "color": "light-blue", "text": "TargetReady" } }, "type": "value" },
            { "options": { "6": { "color": "purple", "text": "Running" } }, "type": "value" },
            { "options": { "7": { "color": "green", "text": "Succeeded" } }, "type": "value" },
            { "options": { "8": { "color": "red", "text": "Failed" } }, "type": "value" }
          ]
        }
      },
      "gridPos": { "h": 8, "w": 24, "x": 0, "y": 4 },
      "id": 5,
      "options": {
        "mergeValues": true,
        "rowHeight": 0.8,
        "showValue": "always"
      },
      "targets": [
        {
          "expr": "max by (namespace, vmi_name, vmim_name, source_node, target_node) (\n  (kubevirt_customresource_phase{namespace=~\"$namespace\", vmi_name=~\"$vmi\", phase=\"Pending\"} == 1) * 1\n  or (kubevirt_customresource_phase{namespace=~\"$namespace\", vmi_name=~\"$vmi\", phase=\"Scheduling\"} == 1) * 2\n  or (kubevirt_customresource_phase{namespace=~\"$namespace\", vmi_name=~\"$vmi\", phase=\"Scheduled\"} == 1) * 3\n  or (kubevirt_customresource_phase{namespace=~\"$namespace\", vmi_name=~\"$vmi\", phase=\"PreparingTarget\"} == 1) * 4\n  or (kubevirt_customresource_phase{namespace=~\"$namespace\", vmi_name=~\"$vmi\", phase=\"TargetReady\"} == 1) * 5\n  or (kubevirt_customresource_phase{namespace=~\"$namespace\", vmi_name=~\"$vmi\", phase=\"Running\"} == 1) * 6\n  or (kubevirt_customresource_phase{namespace=~\"$namespace\", vmi_name=~\"$vmi\", phase=\"Succeeded\"} == 1) * 7\n  or (kubevirt_customresource_phase{namespace=~\"$namespace\", vmi_name=~\"$vmi\", phase=\"Failed\"} == 1) * 8\n)",
          "legendFormat": "{{namespace}}/{{vmi_name}} ({{vmim_name}}: {{source_node}} -> {{target_node}})",
          "refId": "A"
        }
      ],
      "title": "Per-VM Live Migration Phase Timeline",
      "type": "state-timeline"
    },
    {
      "datasource": { "type": "prometheus", "uid": "${DS_PROMETHEUS}" },
      "fieldConfig": {
        "defaults": {
          "max": 100,
          "min": 0,
          "unit": "percent"
        }
      },
      "gridPos": { "h": 8, "w": 12, "x": 0, "y": 12 },
      "id": 6,
      "targets": [
        {
          "expr": "(kubevirt_vmi_migration_data_processed_bytes{namespace=~\"$namespace\", name=~\"$vmi\"} / kubevirt_vmi_migration_data_bytes_total{namespace=~\"$namespace\", name=~\"$vmi\"}) * 100",
          "legendFormat": "{{namespace}}/{{name}} Progress",
          "refId": "A"
        }
      ],
      "title": "Live Migration Data Transfer Progress (%)",
      "type": "timeseries"
    },
    {
      "datasource": { "type": "prometheus", "uid": "${DS_PROMETHEUS}" },
      "fieldConfig": {
        "defaults": {
          "unit": "MByps"
        }
      },
      "gridPos": { "h": 8, "w": 12, "x": 12, "y": 12 },
      "id": 7,
      "targets": [
        {
          "expr": "kubevirt_vmi_migration_memory_transfer_rate_bytes{namespace=~\"$namespace\", name=~\"$vmi\"} / 1024 / 1024",
          "legendFormat": "{{name}} Transfer Rate (MB/s)",
          "refId": "A"
        },
        {
          "expr": "kubevirt_vmi_migration_dirty_memory_rate_bytes{namespace=~\"$namespace\", name=~\"$vmi\"} / 1024 / 1024",
          "legendFormat": "{{name}} Dirty Rate (MB/s)",
          "refId": "B"
        }
      ],
      "title": "Memory Transfer Rate vs. Guest Dirty Rate (MB/s)",
      "type": "timeseries"
    },
    {
      "datasource": { "type": "prometheus", "uid": "${DS_PROMETHEUS}" },
      "fieldConfig": {
        "defaults": {
          "unit": "s"
        }
      },
      "gridPos": { "h": 7, "w": 24, "x": 0, "y": 20 },
      "id": 8,
      "options": {
        "displayMode": "gradient",
        "orientation": "horizontal",
        "reduceOptions": { "calcs": ["lastNotNull"] }
      },
      "targets": [
        {
          "expr": "histogram_quantile(0.95, sum by (phase, le) (rate(kubevirt_vmi_migration_phase_transition_time_from_creation_seconds_bucket[30m])))",
          "legendFormat": "{{phase}}",
          "refId": "A"
        }
      ],
      "title": "p95 Time from VMIM Creation to Each Migration Phase (Seconds)",
      "type": "bargauge"
    }
  ],
  "refresh": "5s",
  "schemaVersion": 39,
  "tags": ["kubevirt", "openshift-virtualization", "live-migration"],
  "templating": {
    "list": [
      {
        "current": {},
        "hide": 0,
        "includeAll": false,
        "label": "Prometheus",
        "name": "DS_PROMETHEUS",
        "options": [],
        "query": "prometheus",
        "refresh": 1,
        "type": "datasource"
      },
      {
        "current": { "text": "All", "value": "$__all" },
        "datasource": { "type": "prometheus", "uid": "${DS_PROMETHEUS}" },
        "definition": "label_values(kubevirt_vmi_info, namespace)",
        "includeAll": true,
        "multi": true,
        "name": "namespace",
        "query": { "query": "label_values(kubevirt_vmi_info, namespace)", "refId": "StandardVariableQuery" },
        "refresh": 2,
        "type": "query"
      },
      {
        "current": { "text": "All", "value": "$__all" },
        "datasource": { "type": "prometheus", "uid": "${DS_PROMETHEUS}" },
        "definition": "label_values(kubevirt_vmi_info{namespace=~\"$namespace\"}, name)",
        "includeAll": true,
        "multi": true,
        "name": "vmi",
        "query": { "query": "label_values(kubevirt_vmi_info{namespace=~\"$namespace\"}, name)", "refId": "StandardVariableQuery" },
        "refresh": 2,
        "type": "query"
      }
    ]
  },
  "time": { "from": "now-1h", "to": "now" },
  "title": "OpenShift Virtualization - VM Live Migration Tracker",
  "uid": "kubevirt-live-migration-tracker",
  "version": 1
}

```

(Note: Depending on your kube-state-metrics version, the custom metric prefix defaults to kubevirt_customresource_ or kube_customresource_—if Panel 4 or Panel 5 shows "No data" after importing, check the exact metric name in OpenShift Console under Observe → Metrics by searching for phase_transition_timestamp_seconds and update the prefix accordingly.)