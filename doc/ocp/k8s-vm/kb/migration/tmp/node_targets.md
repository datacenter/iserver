Yes, you can programmatically simulate and predict the exact Kubernetes scheduler placement for a live migration without moving the VM.
Because KubeVirt creates a standard Kubernetes Pod (virt-launcher) during a live migration and hands it off to the default kube-scheduler, you have three programmatic ways to evaluate candidate nodes and see the exact scheduler outcome—ranging from a lightweight dry-run probe pod to full scheduler scoring simulation.



Option 1: Lightweight "Probe Pod" Simulation (Best for Production Clusters)

You can extract the running virt-launcher pod's scheduling constraints (nodeSelector, affinity, tolerations, resources, topologySpreadConstraints)—excluding the source node (kubernetes.io/hostname != <current-node>)—and either:
• Submit a dummy Pause pod with schedulerName: default-scheduler (and immediately delete it once .spec.nodeName is bound), or
• Run a client-side filter + score script against /api/v1/nodes and /api/v1/pods.

How to Extract the Exact Target Pod Spec via oc / Kubernetes API

When KubeVirt migrates a VMI, it builds the target virt-launcher pod using vmi.spec plus an automatic anti-affinity rule excluding vmi.status.nodeName. You can query the exact constraints programmatically:

```
NAMESPACE="tenant-a"
VMI="fedora-a"

# 1. Get the current node where the VM is running (which KubeVirt excludes during migration)
SOURCE_NODE=$(oc get vmi $VMI -n $NAMESPACE -o jsonpath='{.status.nodeName}')

# 2. Inspect the live affinity, nodeSelector, tolerations, and resource requests on the active virt-launcher pod
oc get pod -n $NAMESPACE -l vm.kubevirt.io/name=$VMI -o json | jq '{
  sourceNode: "'"$SOURCE_NODE"'",
  nodeSelector: .items[0].spec.nodeSelector,
  affinity: .items[0].spec.affinity,
  tolerations: .items[0].spec.tolerations,
  resources: .items[0].spec.containers[] | select(.name=="compute") | .resources
}'
```

If you create a temporary zero-footprint pod (image: registry.k8s.io/pause:3.9, command: ["/pause"]) copying those exact nodeSelector, affinity, tolerations, and resources—plus a NotIn rule for $SOURCE_NODE—the real kube-scheduler will evaluate every live plugin (taints, node affinity, pod anti-affinity, resource fit, image locality) and populate .spec.nodeName (or FailedScheduling events with the exact reason) in milliseconds without touching the VM.


Option 2: Kubernetes Scheduler Simulator (kube-scheduler-simulator)

If you want to inspect the exact plugin-by-plugin score breakdown (seeing every candidate node's score from 0–100 for NodeAffinity, NodeResourcesFit, InterPodAffinity, etc.) via REST API without creating any pods in your live cluster:
1. Run kubernetes-sigs/kube-scheduler-simulator (available as a lightweight container) pointed at a snapshot of your cluster's Nodes, Pods, PersistentVolumes, and StorageClasses.
2. Send a POST request to its simulator API with the target virt-launcher Pod JSON (with spec.nodeName cleared and SOURCE_NODE excluded).
3. The simulator returns the exact Filter pass/fail result per node and the exact weighted Score table for every candidate node.




Option 3: Pure Client-Side Python Evaluator (No Cluster Writes Needed)

If you want a read-only script that parses vm.spec.template.spec.affinity (or the live virt-launcher pod) against GET /api/v1/nodes and GET /api/v1/pods to rank candidate nodes locally:
1. Filter Stage (Hard Constraints):
	• Exclude node.spec.unschedulable == true (cordoned nodes) and node.metadata.name == vmi.status.nodeName.
	• Check node.spec.taints against pod.spec.tolerations (NoSchedule / NoExecute).
	• Evaluate nodeSelector and requiredDuringSchedulingIgnoredDuringExecution.nodeSelectorTerms (In, NotIn, Exists, DoesNotExist, Gt, Lt, and metadata.name).
	• Subtract active pod resource requests on each node from node.status.allocatable (cpu, memory, devices.kubevirt.io/kvm, devices.kubevirt.io/tun) to verify the VM's compute container fits.
2. Score Stage (Soft Preferences):
	• For each surviving candidate node, sum weight for every matching term in preferredDuringSchedulingIgnoredDuringExecution.
	• Normalize (raw_score / max_possible_weight) * 100 and sort candidate nodes highest-to-lowest.
(Note: KubeVirt's own virt-controller also runs a lightweight pre-check before creating a migration job—if vmi.status.conditions has LiveMigratable=False, the migration will be rejected immediately before reaching the scheduler.)


Tool 1: Read-Only Python Candidate & Affinity Evaluator (predict_migration.py)

This script makes zero writes to your cluster. It checks LiveMigratable, filters out cordoned/unschedulable nodes, evaluates taints/tolerations, parses nodeSelector and requiredDuringSchedulingIgnoredDuringExecution (matchExpressions and matchFields), checks allocatable CPU/RAM/KVM devices, and ranks all eligible target nodes by preferredDuringSchedulingIgnoredDuringExecution weights.

```
#!/usr/bin/env python3
import sys
from kubernetes import client, config
from kubernetes.utils import parse_quantity

def match_requirement(node, req, is_field=False):
    key = req["key"]
    op = req["operator"]
    values = req.get("values", [])

    if is_field:
        target_val = node.metadata.name if key == "metadata.name" else None
        exists = target_val is not None
    else:
        labels = node.metadata.labels or {}
        exists = key in labels
        target_val = labels.get(key)

    if op == "In":
        return exists and target_val in values
    elif op == "NotIn":
        return not exists or target_val not in values
    elif op == "Exists":
        return exists
    elif op == "DoesNotExist":
        return not exists
    elif op in ("Gt", "Lt"):
        if not exists:
            return False
        try:
            node_num = int(target_val)
            req_num = int(values[0])
            return node_num > req_num if op == "Gt" else node_num < req_num
        except (ValueError, IndexError):
            return False
    return False

def match_node_selector_term(node, term):
    for expr in term.get("matchExpressions", []):
        if not match_requirement(node, expr, is_field=False):
            return False
    for field in term.get("matchFields", []):
        if not match_requirement(node, field, is_field=True):
            return False
    return True

def tolerates_taints(node, tolerations):
    taints = node.spec.taints or []
    for taint in taints:
        if taint.effect not in ("NoSchedule", "NoExecute"):
            continue
        tolerated = False
        for tol in tolerations:
            op = tol.operator or "Equal"
            if tol.key == taint.key or (not tol.key and op == "Exists"):
                if not tol.effect or tol.effect == taint.effect:
                    if op == "Exists" or tol.value == taint.value:
                        tolerated = True
                        break
        if not tolerated:
            return False, f"Untolerated taint {taint.key}={taint.value}:{taint.effect}"
    return True, ""

def get_pod_requests(pod):
    cpu, mem, kvm = 0, 0, 0
    for c in (pod.spec.containers or []):
        req = (c.resources.requests or {}) if c.resources else {}
        cpu += parse_quantity(req.get("cpu", "0"))
        mem += parse_quantity(req.get("memory", "0"))
        kvm += parse_quantity(req.get("devices.kubevirt.io/kvm", "0"))
    return cpu, mem, kvm

def predict_migration(namespace, vmi_name):
    config.load_kube_config()
    core_v1 = client.CoreV1Api()
    custom_api = client.CustomObjectsApi()

    # 1. Fetch VMI & verify LiveMigratable
    vmi = custom_api.get_namespaced_custom_object(
        group="kubevirt.io", version="v1", namespace=namespace,
        plural="virtualmachineinstances", name=vmi_name
    )
    source_node = vmi.get("status", {}).get("nodeName")
    conditions = vmi.get("status", {}).get("conditions", [])
    migratable = next((c for c in conditions if c["type"] == "LiveMigratable"), None)
    if migratable and migratable.get("status") != "True":
        print(f"[BLOCKED] VMI {namespace}/{vmi_name} is not LiveMigratable: {migratable.get('message')}")
        return

    # 2. Find active virt-launcher pod to extract exact scheduling rules & requests
    pods = core_v1.list_namespaced_pod(
        namespace=namespace, label_selector=f"vm.kubevirt.io/name={vmi_name}"
    ).items
    active_pod = next((p for p in pods if p.status.phase == "Running" and p.spec.node_name == source_node), None)
    if not active_pod:
        print(f"[ERROR] Could not find running virt-launcher pod for {vmi_name}")
        return

    req_cpu, req_mem, req_kvm = get_pod_requests(active_pod)
    node_selector = active_pod.spec.node_selector or {}
    tolerations = active_pod.spec.tolerations or []

    # Read affinity from the VM template (captures any newly patched affinity rules!)
    try:
        vm = custom_api.get_namespaced_custom_object(
            group="kubevirt.io", version="v1", namespace=namespace,
            plural="virtualmachines", name=vmi_name
        )
        affinity = vm.get("spec", {}).get("template", {}).get("spec", {}).get("affinity", {})
        node_selector = vm.get("spec", {}).get("template", {}).get("spec", {}).get("nodeSelector", node_selector)
    except Exception:
        affinity = active_pod.spec.affinity.to_dict() if active_pod.spec.affinity else {}

    node_affinity = affinity.get("nodeAffinity") or {}
    req_terms = (node_affinity.get("requiredDuringSchedulingIgnoredDuringExecution") or {}).get("nodeSelectorTerms", [])
    pref_terms = node_affinity.get("preferredDuringSchedulingIgnoredDuringExecution") or []

    # 3. Calculate currently allocated resources per node
    all_pods = core_v1.list_pod_for_all_namespaces().items
    allocated = {}
    for p in all_pods:
        if p.spec.node_name and p.status.phase in ("Running", "Pending"):
            c, m, k = get_pod_requests(p)
            cur = allocated.setdefault(p.spec.node_name, [0, 0, 0])
            cur[0] += c
            cur[1] += m
            cur[2] += k

    # 4. Filter and Score every node
    nodes = core_v1.list_node().items
    candidates = []
    rejected = []

    print(f"=== Migration Placement Simulation for {namespace}/{vmi_name} (Current Node: {source_node}) ===\n")

    for node in nodes:
        name = node.metadata.name
        labels = node.metadata.labels or {}

        if name == source_node:
            rejected.append((name, "Current source node (excluded during migration)"))
            continue
        if node.spec.unschedulable:
            rejected.append((name, "Node is cordoned (SchedulingDisabled)"))
            continue

        # Check Ready condition
        ready = next((c for c in (node.status.conditions or []) if c.type == "Ready"), None)
        if not ready or ready.status != "True":
            rejected.append((name, "Node is NotReady"))
            continue

        # Check Taints
        ok, reason = tolerates_taints(node, tolerations)
        if not ok:
            rejected.append((name, reason))
            continue

        # Check nodeSelector
        if any(labels.get(k) != v for k, v in node_selector.items()):
            rejected.append((name, f"Does not match nodeSelector {node_selector}"))
            continue

        # Check requiredDuringSchedulingIgnoredDuringExecution (OR across terms)
        if req_terms and not any(match_node_selector_term(node, t) for t in req_terms):
            rejected.append((name, "Failed requiredDuringSchedulingIgnoredDuringExecution nodeAffinity"))
            continue

        # Check Allocatable Resources
        alloc = node.status.allocatable or {}
        used_cpu, used_mem, used_kvm = allocated.get(name, [0, 0, 0])
        free_cpu = parse_quantity(alloc.get("cpu", "0")) - used_cpu
        free_mem = parse_quantity(alloc.get("memory", "0")) - used_mem
        free_kvm = parse_quantity(alloc.get("devices.kubevirt.io/kvm", "0")) - used_kvm

        if free_cpu < req_cpu or free_mem < req_mem or free_kvm < req_kvm:
            rejected.append((name, f"Insufficient resources (need CPU={req_cpu}, Mem={req_mem}; free CPU={free_cpu}, Mem={free_mem})"))
            continue

        # Score Stage: preferredDuringSchedulingIgnoredDuringExecution
        raw_score = 0
        max_possible = sum(t.get("weight", 0) for t in pref_terms)
        matched_rules = []
        for idx, term in enumerate(pref_terms):
            if match_node_selector_term(node, term.get("preference", {})):
                w = term.get("weight", 0)
                raw_score += w
                matched_rules.append(f"rule#{idx+1}(+{w})")

        norm_score = round((raw_score / max_possible) * 100, 1) if max_possible > 0 else 0.0
        candidates.append((norm_score, raw_score, float(free_mem), name, matched_rules))

    # Sort highest affinity score first, then most free memory as tie-breaker
    candidates.sort(key=lambda x: (x[0], x[2]), reverse=True)

    print("ELIGIBLE CANDIDATE NODES (Ranked):")
    if not candidates:
        print("  None! Migration would remain stuck in Pending/Unschedulable.")
    for rank, (norm, raw, free_mem, name, rules) in enumerate(candidates, 1):
        rule_str = ", ".join(rules) if rules else "no soft affinity matched"
        print(f"  {rank}. {name:<15} | Affinity Score: {norm:>5}/100 (raw={raw}) | Free RAM: {free_mem/(1024**3):.1f} GiB | {rule_str}")

    print("\nEXCLUDED / REJECTED NODES:")
    for name, reason in rejected:
        print(f"  - {name:<15} | {reason}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(f"Usage: {sys.argv[0]} <namespace> <vmi-name>")
        sys.exit(1)
    predict_migration(sys.argv[1], sys.argv[2])
```


Tool 2: Real kube-scheduler Probe Pod Script (simulate-scheduler.sh)

If you also use podAntiAffinity, topologySpreadConstraints, or custom scheduler profiles and want the real OpenShift kube-scheduler to decide the exact winning node without moving your VM, this script creates a tiny pause probe pod with your VM's exact constraints (excluding the current source node), reads .spec.nodeName (or the FailedScheduling message), and deletes the probe pod immediately.

```
#!/usr/bin/env bash
set -euo pipefail

NAMESPACE="${1:?Usage: $0 <namespace> <vmi-name>}"
VMI="${2:?Usage: $0 <namespace> <vmi-name>}"
PROBE_POD="mig-sim-${VMI}-$(date +%s)"

SOURCE_NODE=$(oc get vmi "$VMI" -n "$NAMESPACE" -o jsonpath='{.status.nodeName}')
ACTIVE_POD=$(oc get pod -n "$NAMESPACE" -l "vm.kubevirt.io/name=${VMI}" --field-selector="spec.nodeName=${SOURCE_NODE}" -o jsonpath='{.items[0].metadata.name}')

echo "Simulating migration placement for ${NAMESPACE}/${VMI} (currently on ${SOURCE_NODE})..."

# Build probe pod JSON using the VM's latest template affinity/nodeSelector + active pod's tolerations & compute requests
oc get pod "$ACTIVE_POD" -n "$NAMESPACE" -o json | jq --arg probe "$PROBE_POD" --arg src "$SOURCE_NODE" '
{
  apiVersion: "v1",
  kind: "Pod",
  metadata: { name: $probe, namespace: .metadata.namespace },
  spec: {
    restartPolicy: "Never",
    nodeSelector: .spec.nodeSelector,
    tolerations: .spec.tolerations,
    affinity: (
      (.spec.affinity // {}) * {
        nodeAffinity: {
          requiredDuringSchedulingIgnoredDuringExecution: {
            nodeSelectorTerms: (
              ((.spec.affinity.nodeAffinity.requiredDuringSchedulingIgnoredDuringExecution.nodeSelectorTerms // [{}])
              | map(.matchFields = ((.matchFields // []) + [{key: "metadata.name", operator: "NotIn", values: [$src]}])))
            )
          }
        }
      }
    ),
    containers: [
      {
        name: "probe",
        image: "registry.k8s.io/pause:3.9",
        resources: (.spec.containers[] | select(.name=="compute") | .resources)
      }
    ]
  }
}' | oc create -f - >/dev/null

# Ensure cleanup on exit
trap 'oc delete pod "$PROBE_POD" -n "$NAMESPACE" --ignore-not-found --wait=false >/dev/null 2>&1' EXIT

sleep 2
ASSIGNED_NODE=$(oc get pod "$PROBE_POD" -n "$NAMESPACE" -o jsonpath='{.spec.nodeName}')

if [[ -n "$ASSIGNED_NODE" ]]; then
  echo "RESULT: Scheduler selected target node -> ${ASSIGNED_NODE}"
else
  echo "RESULT: Migration would fail scheduling:"
  oc get events -n "$NAMESPACE" --field-selector="involvedObject.name=${PROBE_POD}" -o jsonpath='{.items[-1].message}'
  echo ""
fi
```

(Note: In simulate-scheduler.sh, if you just patched spec.template.spec.affinity on the VirtualMachine object and haven't migrated yet, swap oc get pod "$ACTIVE_POD"'s .spec.affinity for oc get vm "$VMI" -o jsonpath='{.spec.template.spec.affinity}' so the probe tests your newly patched affinity rules rather than the old pod's rules.)
