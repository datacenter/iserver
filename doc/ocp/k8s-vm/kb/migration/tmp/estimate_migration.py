#!/usr/bin/env python3
import argparse
import math
import re
import time
from kubernetes import client, config
from kubernetes.stream import stream
from kubernetes.utils import parse_quantity


# --- 1. Node Affinity & Taint Evaluation Helpers ---

# def match_requirement(node, req, is_field=False):
#     key = req["key"]
#     op = req["operator"]
#     values = req.get("values", [])

#     if is_field:
#         target_val = node.metadata.name if key == "metadata.name" else None
#         exists = target_val is not None
#     else:
#         labels = node.metadata.labels or {}
#         exists = key in labels
#         target_val = labels.get(key)

#     if op == "In":
#         return exists and target_val in values
#     elif op == "NotIn":
#         return not exists or target_val not in values
#     elif op == "Exists":
#         return exists
#     elif op == "DoesNotExist":
#         return not exists
#     elif op in ("Gt", "Lt"):
#         if not exists or not values:
#             return False
#         try:
#             node_num = int(target_val)
#             req_num = int(values[0])
#             return node_num > req_num if op == "Gt" else node_num < req_num
#         except ValueError:
#             return False
#     return False


# def match_node_selector_term(node, term):
#     for expr in term.get("matchExpressions", []):
#         if not match_requirement(node, expr, is_field=False):
#             return False
#     for field in term.get("matchFields", []):
#         if not match_requirement(node, field, is_field=True):
#             return False
#     return True


# def tolerates_taints(node, tolerations):
#     for taint in (node.spec.taints or []):
#         if taint.effect not in ("NoSchedule", "NoExecute"):
#             continue
#         tolerated = False
#         for tol in tolerations:
#             op = tol.operator or "Equal"
#             if tol.key == taint.key or (not tol.key and op == "Exists"):
#                 if not tol.effect or tol.effect == taint.effect:
#                     if op == "Exists" or tol.value == taint.value:
#                         tolerated = True
#                         break
#         if not tolerated:
#             return False, f"Untolerated taint {taint.key}={taint.value}:{taint.effect}"
#     return True, ""


# def get_pod_requests(pod):
#     cpu, mem, kvm = 0, 0, 0
#     for c in (pod.spec.containers or []):
#         req = (c.resources.requests or {}) if c.resources else {}
#         cpu += parse_quantity(req.get("cpu", "0"))
#         mem += parse_quantity(req.get("memory", "0"))
#         kvm += parse_quantity(req.get("devices.kubevirt.io/kvm", "0"))
#     return cpu, mem, kvm


# # --- 2. MigrationPolicy & HCO Precedence Matching ---

# def resolve_migration_config(custom_api, ns_labels, vmi_labels):
#     """
#     Replicates KubeVirt MigrationPolicy matching rules:
#     1. All specified namespaceSelector and virtualMachineInstanceSelector labels must match.
#     2. Policy with highest total matching labels wins.
#     3. Tie-breaker: lexicographically first sorted matching label key list.
#     """
#     kv = custom_api.get_namespaced_custom_object(
#         group="kubevirt.io", version="v1", namespace="openshift-cnv",
#         plural="kubevirts", name="kubevirt-kubevirt-hyperconverged"
#     )
#     base_mig = kv.get("spec", {}).get("configuration", {}).get("migrations", {})
#     effective = {
#         "policyName": "<cluster-default (HyperConverged)>",
#         "allowAutoConverge": base_mig.get("allowAutoConverge", False),
#         "allowPostCopy": base_mig.get("allowPostCopy", False),
#         "bandwidthPerMigration": str(base_mig.get("bandwidthPerMigration", "0")),
#         "completionTimeoutPerGiB": int(base_mig.get("completionTimeoutPerGiB", 150)),
#         "progressTimeout": int(base_mig.get("progressTimeout", 150)),
#         "parallelOutboundMigrationsPerNode": int(base_mig.get("parallelOutboundMigrationsPerNode", 2)),
#         "disableTLS": base_mig.get("disableTLS", False),
#         "network": base_mig.get("network", "<default-pod-network>"),
#     }

#     try:
#         policies = custom_api.list_cluster_custom_object(
#             group="migrations.kubevirt.io", version="v1alpha1", plural="migrationpolicies"
#         ).get("items", [])
#     except Exception:
#         policies = []

#     matching = []
#     for pol in policies:
#         selectors = pol.get("spec", {}).get("selectors", {})
#         ns_sel = selectors.get("namespaceSelector") or {}
#         vmi_sel = selectors.get("virtualMachineInstanceSelector") or {}

#         if all(ns_labels.get(k) == v for k, v in ns_sel.items()) and \
#            all(vmi_labels.get(k) == v for k, v in vmi_sel.items()):
#             total_labels = len(ns_sel) + len(vmi_sel)
#             sorted_keys = sorted(list(ns_sel.keys()) + list(vmi_sel.keys()))
#             matching.append((total_labels, sorted_keys, pol))

#     if matching:
#         matching.sort(key=lambda x: (-x[0], x[1]))
#         winner = matching[0][2]
#         spec = winner.get("spec", {})
#         effective["policyName"] = winner["metadata"]["name"]
#         for field in ("allowAutoConverge", "allowPostCopy", "completionTimeoutPerGiB"):
#             if field in spec:
#                 effective[field] = spec[field]
#         if "bandwidthPerMigration" in spec:
#             effective["bandwidthPerMigration"] = str(spec["bandwidthPerMigration"])

#     return effective


# # --- 3. Live Guest Dirty Rate Measurement via virsh ---

# def measure_dirty_rate_mbps(core_v1, namespace, pod_name, domain_name, sample_sec=1):
#     """
#     Executes 'virsh domdirtyrate-calc' inside the source virt-launcher compute container
#     to measure real-time guest memory write churn in MB/s.
#     """
#     try:
#         stream(
#             core_v1.connect_get_namespaced_pod_exec,
#             pod_name, namespace, container="compute",
#             command=["virsh", "domdirtyrate-calc", domain_name, str(sample_sec)],
#             stderr=True, stdin=False, stdout=True, tty=False
#         )
#         time.sleep(sample_sec + 0.5)
#         out = stream(
#             core_v1.connect_get_namespaced_pod_exec,
#             pod_name, namespace, container="compute",
#             command=["virsh", "domstats", domain_name, "--dirtyrate"],
#             stderr=True, stdin=False, stdout=True, tty=False
#         )
#         match = re.search(r"dirtyrate\.megabytes_per_second=(\d+)", out)
#         if match:
#             return float(match.group(1)), "measured live via virsh"
#     except Exception as e:
#         return 0.0, f"fallback 0 MB/s (virsh exec unavailable: {e})"
#     return 0.0, "measured 0 MB/s"


# # --- 4. Main Candidate & Duration Estimator ---

# def estimate_migration(namespace, vmi_name, nic_gbps, concurrent_migrations, dirty_sample_sec):
#     config.load_kube_config()
#     core_v1 = client.CoreV1Api()
#     custom_api = client.CustomObjectsApi()

#     # Fetch Namespace, VMI, and VM
#     ns_obj = core_v1.read_namespace(namespace)
#     ns_labels = ns_obj.metadata.labels or {}

#     vmi = custom_api.get_namespaced_custom_object(
#         group="kubevirt.io", version="v1", namespace=namespace,
#         plural="virtualmachineinstances", name=vmi_name
#     )
#     vmi_labels = vmi.get("metadata", {}).get("labels", {})
#     source_node = vmi.get("status", {}).get("nodeName")

#     conditions = vmi.get("status", {}).get("conditions", [])
#     migratable = next((c for c in conditions if c["type"] == "LiveMigratable"), None)
#     if migratable and migratable.get("status") != "True":
#         print(f"[BLOCKED] VMI {namespace}/{vmi_name} is NOT LiveMigratable: {migratable.get('message')}")
#         return

#     # Find running virt-launcher pod
#     pods = core_v1.list_namespaced_pod(
#         namespace=namespace, label_selector=f"vm.kubevirt.io/name={vmi_name}"
#     ).items
#     active_pod = next((p for p in pods if p.status.phase == "Running" and p.spec.node_name == source_node), None)
#     if not active_pod:
#         print(f"[ERROR] Running virt-launcher pod not found for {namespace}/{vmi_name}")
#         return

#     # Extract affinity/nodeSelector from VM template (includes any newly patched rules)
#     req_cpu, req_mem, req_kvm = get_pod_requests(active_pod)
#     node_selector = active_pod.spec.node_selector or {}
#     tolerations = active_pod.spec.tolerations or []
#     try:
#         vm = custom_api.get_namespaced_custom_object(
#             group="kubevirt.io", version="v1", namespace=namespace,
#             plural="virtualmachines", name=vmi_name
#         )
#         tpl_spec = vm.get("spec", {}).get("template", {}).get("spec", {})
#         affinity = tpl_spec.get("affinity", {})
#         node_selector = tpl_spec.get("nodeSelector", node_selector)
#     except Exception:
#         affinity = active_pod.spec.affinity.to_dict() if active_pod.spec.affinity else {}

#     node_affinity = affinity.get("nodeAffinity") or {}
#     req_terms = (node_affinity.get("requiredDuringSchedulingIgnoredDuringExecution") or {}).get("nodeSelectorTerms", [])
#     pref_terms = node_affinity.get("preferredDuringSchedulingIgnoredDuringExecution") or []

#     # Calculate node resource usage
#     all_pods = core_v1.list_pod_for_all_namespaces().items
#     allocated = {}
#     for p in all_pods:
#         if p.spec.node_name and p.status.phase in ("Running", "Pending"):
#             c, m, k = get_pod_requests(p)
#             cur = allocated.setdefault(p.spec.node_name, [0, 0, 0])
#             cur[0] += c
#             cur[1] += m
#             cur[2] += k

#     # Filter & Score Nodes
#     candidates, rejected = [], []
#     for node in core_v1.list_node().items:
#         name = node.metadata.name
#         labels = node.metadata.labels or {}
#         if name == source_node:
#             rejected.append((name, "Current source node"))
#             continue
#         if node.spec.unschedulable:
#             rejected.append((name, "Cordoned (SchedulingDisabled)"))
#             continue
#         ready = next((c for c in (node.status.conditions or []) if c.type == "Ready"), None)
#         if not ready or ready.status != "True":
#             rejected.append((name, "Node NotReady"))
#             continue

# ok, reason = tolerates_taints(node, tolerations)
# if not ok:
# rejected.append((name, reason))
# continue
# if any(labels.get(k) != v for k, v in node_selector.items()):
# rejected.append((name, f"NodeSelector mismatch {node_selector}"))
# continue
# if req_terms and not any(match_node_selector_term(node, t) for t in req_terms):
# rejected.append((name, "Failed required nodeAffinity"))
# continue
# alloc = node.status.allocatable or {}
# used_cpu, used_mem, used_kvm = allocated.get(name, [0, 0, 0])
# free_cpu = parse_quantity(alloc.get("cpu", "0")) - used_cpu
# free_mem = parse_quantity(alloc.get("memory", "0")) - used_mem
# free_kvm = parse_quantity(alloc.get("devices.kubevirt.io/kvm", "0")) - used_kvm
# if free_cpu < req_cpu or free_mem < req_mem or free_kvm < req_kvm:
# rejected.append((name, "Insufficient CPU/Memory/KVM"))
# continue
# raw_score = 0
# max_possible = sum(t.get("weight", 0) for t in pref_terms)
# for term in pref_terms:
# if match_node_selector_term(node, term.get("preference", {})):
# raw_score += term.get("weight", 0)
# norm_score = round((raw_score / max_possible) * 100, 1) if max_possible > 0 else 0.0
# candidates.append((norm_score, float(free_mem), name))
# candidates.sort(key=lambda x: (x[0], x[1]), reverse=True)
# # Resolve MigrationPolicy & Data Volume
# mig_cfg = resolve_migration_config(custom_api, ns_labels, vmi_labels)
# guest_mem_str = vmi.get("spec", {}).get("domain", {}).get("memory", {}).get("guest") or 
# vmi.get("spec", {}).get("domain", {}).get("resources", {}).get("requests", {}).get("memory", "1Gi")
# mem_bytes = float(parse_quantity(guest_mem_str))
# mem_mib = mem_bytes / (1024 ** 2)

# # Estimate non-shared ephemeral/container disks (approx 512 MiB per containerDisk/emptyDisk if not explicit)
# non_shared_mib = 0.0
# non_shared_vols = []
# for vol in vmi.get("spec", {}).get("volumes", []):
# if "containerDisk" in vol or "emptyDisk" in vol:
# non_shared_vols.append(vol["name"])
# cap = vol.get("emptyDisk", {}).get("capacity")
# non_shared_mib += (float(parse_quantity(cap)) / (1024 ** 2)) if cap else 512.0
# total_data_mib = mem_mib + non_shared_mib
# billed_gib = max(1, math.ceil(total_data_mib / 1024.0))
# timeout_ceiling_sec = billed_gib * mig_cfg["completionTimeoutPerGiB"]
# # Measure Live Dirty Rate
# domain_name = f"{namespace}_{vmi_name}"
# dirty_mbps, dirty_note = measure_dirty_rate_mbps(
# core_v1, namespace, active_pod.metadata.name, domain_name, dirty_sample_sec
# )
# # Calculate Effective Network Bandwidth (in MiB/s)
# is_dedicated_net = mig_cfg["network"] != ""
# protocol_efficiency = 0.90 if is_dedicated_net else 0.72
# if mig_cfg["disableTLS"]:
# protocol_efficiency += 0.05
# raw_nic_mibs = (nic_gbps * 1000.0 / 8.0) * (1000.0 ** 2 / 1024.0 ** 2)
# shared_nic_mibs = (raw_nic_mibs * protocol_efficiency) / max(1, concurrent_migrations)
# bw_limit_str = mig_cfg["bandwidthPerMigration"]
# if bw_limit_str and bw_limit_str != "0":
# cap_mibs = float(parse_quantity(bw_limit_str)) / (1024.0 ** 2)
# eff_bw_mibs = min(shared_nic_mibs, cap_mibs)
# else:
# eff_bw_mibs = shared_nic_mibs
# # Duration Estimation
# pod_startup_sec = 4.0
# dirty_mibs = dirty_mbps * (1000.0 ** 2 / 1024.0 ** 2)

# if dirty_mibs < eff_bw_mibs * 0.85:
# transfer_sec = total_data_mib / max(1.0, (eff_bw_mibs - dirty_mibs))
# est_duration = pod_startup_sec + transfer_sec
# status_note = f"Converges cleanly (~{est_duration:.1f}s)"
# elif mig_cfg["allowAutoConverge"]:
# transfer_sec = (total_data_mib / eff_bw_mibs) * 2.2
# est_duration = pod_startup_sec + transfer_sec
# status_note = f"High dirty rate ({dirty_mbps:.0f} MB/s >= {eff_bw_mibs:.0f} MiB/s); AutoConverge will throttle CPU (~{est_duration:.1f}s)"
# elif mig_cfg["allowPostCopy"]:
# transfer_sec = (total_data_mib / eff_bw_mibs) * 1.3
# est_duration = pod_startup_sec + transfer_sec
# status_note = f"High dirty rate; will switch to PostCopy (~{est_duration:.1f}s)"
# else:
# est_duration = float(timeout_ceiling_sec)
# status_note = f"RISK OF TIMEOUT: Dirty rate ({dirty_mbps:.0f} MB/s) exceeds bandwidth ({eff_bw_mibs:.0f} MiB/s) with AutoConverge/PostCopy OFF"
# # --- Output Report ---
# print("==================================================================")
# print(f" LIVE MIGRATION ASSESSMENT: {namespace}/{vmi_name}")
# print("==================================================================")
# print(f"Current Source Node   : {source_node} (Pod: {active_pod.metadata.name})")
# print(f"Matched Policy        : {mig_cfg['policyName']}")
# print(f"Migration Network     : {mig_cfg['network']} (TLS Enabled: {not mig_cfg['disableTLS']})")
# print(f"Policy Flags          : AutoConverge={mig_cfg['allowAutoConverge']}, PostCopy={mig_cfg['allowPostCopy']}, BWLimit={bw_limit_str}")
# print("------------------------------------------------------------------")
# print(f"Migratable Data       : {total_data_mib:.0f} MiB (RAM: {mem_mib:.0f} MiB, Non-shared disks: {non_shared_mib:.0f} MiB {non_shared_vols})")
# print(f"Guest Dirty Rate      : {dirty_mbps:.1f} MB/s ({dirty_note})")
# print(f"Est. Effective BW     : {eff_bw_mibs:.1f} MiB/s (assuming {nic_gbps} Gbps NIC, {concurrent_migrations} concurrent migration(s))")
# print("------------------------------------------------------------------")
# print(f"ESTIMATED DURATION    : {est_duration:.1f} seconds (Pod startup: ~{pod_startup_sec:.0f}s + Transfer: ~{est_duration - pod_startup_sec:.1f}s)")
# print(f"Hard Abort Ceiling    : {timeout_ceiling_sec} seconds ({billed_gib} GiB x {mig_cfg['completionTimeoutPerGiB']}s/GiB)")
# print(f"Assessment            : {status_note}")
# print("==================================================================\n")

# print("CANDIDATE TARGET NODES (Ranked):")
# if not candidates:
# print("  [NONE] No eligible target node found — migration would stay Pending!")
# for idx, (score, free_mem, name) in enumerate(candidates, 1):
# print(f"  {idx}. {name:<15} | Affinity Score: {score:>5}/100 | Free RAM: {free_mem/(1024**3):.1f} GiB")
# if rejected:
# print("\nEXCLUDED NODES:")
# for name, reason in rejected:
# print(f"  - {name:<15} | {reason}")
# if name == "main":
# parser = argparse.ArgumentParser(description="Predict KubeVirt VM live migration target and duration.")
# parser.add_argument("namespace", help="Namespace of the VMI")
# parser.add_argument("vmi", help="Name of the VMI")
# parser.add_argument("--nic-gbps", type=float, default=10.0, help="Migration NIC link speed in Gbps (default: 10.0)")
# parser.add_argument("--concurrent", type=int, default=1, help="Number of concurrent migrations sharing the NIC (default: 1)")
# parser.add_argument("--sample-sec", type=int, default=1, help="Seconds to sample guest dirty rate via virsh (default: 1)")
# args = parser.parse_args()

# estimate_migration(args.namespace, args.vmi, args.nic_gbps, args.concurrent, args.sample_sec)
