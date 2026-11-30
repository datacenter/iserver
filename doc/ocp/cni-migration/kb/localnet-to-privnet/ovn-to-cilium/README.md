# Migrate from OVN to Cilium

[[Back]](../README.md)

## Goal 

- analyze the impact on virtual machines during ovn to cilium cni migration
- quantify the impact i.e. virtual machine downtime or unreachability time

## Test Environment

- OpenShift cluster with OVN CNI following the [setup](../localnet-to-lb/preperation.md)
- virtual machines connected to Linux bridge for secondary interface
- if the virtual machines are connected to localnet, they have to be first [migrated to lb](../localnet-to-lb/README.md)
- check all notes for expected [initial state](./initial.md)
- migration **must** use [extra interface](./initial.md#migration-interface)

## Workflow 

>[!CAUTION]
>The results below are based on lab test and 3-node cluster. The actual results may depend on cluster size, vm count and other factors.

Pre
- shutdown non-live-migration-friendly virtual machines
- the rest of virtual machines is up-and-running

![KPI-Initial](./kpi-initial.png)

Step | Intent | Link | ETA | Virtual Machine Impact
-- | -- | -- | -- | --
1 | Check cluster state and input parameters | [Link](./step1.md) | 5s | **none**
2 | Disable cluster network operator | [Link](./step2.md) | 10s | **none**
3 | Change default CNI | [Link](./step3.md) | 5s | **none**
4 | Deploy Cilium | [Link](./step4.md) | 5min | **none**
5 | Re-enable OpenShift operator management | [Link](./step5.md) | 1min | **none**
6 | Machine Config Operator controlled cluster restart | [Link](./step6.md) | 35min | 0-30sec during node eviction and live migration
7 | Wait cluster ready | [Link](./step7.md) | 1min | **none**
8 | Post migration | [Link](./step8.md) | 2min | **none**

The grafana dashboard below confirms short outage for two virtual machines, the other two had no-impact

![KPI-Finished](./kpi-final.png)

Post
- start non-live-migration-friendly virtual machines
- virtual machine connects automatically as soon as it boots up

![KPI-VM](./vm-start.png)

## Outcome

The virtual machine can be impacted in mcp-driver node restart cycle, virtual machines are evicted and then you may see short traffic outage probably caused network convergance and mac re-learning (tbc)

Virtual Machine | Initial Node | bm6-2 eviction | bm6-3 eviction | bm6-1 eviction | Total migrations | Total Outage
--- | --- | --- | --- | --- | --- | ---
tenant-a/alpine-a | bm6-1 | --- | --- | bm6-2 | 1 | 10sec
tenant-a/fedora-a | bm6-3 | --- | bm6-1 | bm6-2 | 2 | 0sec
tenant-b/alpine-b | bm6-3 | --- | bm6-1 | bm6-3 | 2 | 0sec
tenant-b/fedora-a | bm6-2 | bm6-1 | --- | bm6-3 | 2 | 30sec

[[Back]](../README.md)