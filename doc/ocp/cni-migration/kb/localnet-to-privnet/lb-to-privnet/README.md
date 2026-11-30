# Migrate from Linux bridge to Cilium privnet

[[Back]](../README.md)

## Goal 

- analyze the virtual machine migration options from secondary interface connected to Linux Bridge into Cilium private network local-access mode
- quantify the impact i.e. virtual machine downtime or unreachability time
- the broader context of this analysis is the big phased migration workflow from OVN localnet to Cilium Private Network via Linux Bridge during CNI migration

## Test Environment

- OpenShift cluster with Cilium CNI following the [setup](./preperation.md)
- Linux bridge [setup](./common/README.md)

## Workflows 

>[!NOTE]
>Outage time example based on the test environment setup, real values may depend on multiple factors incl. scale

Type | Description | OpenShift Version | Kubevirt Version | Live Migration | Extra upstream | VM Remains Up | Key Outage Reason | Alpine Linux Example 
--- | --- | --- | --- | --- | --- | --- | --- | ---
[A](./type-a/README.md) | Change network on vm shutdown | Any | Any | -- | -- | :x: | VM Boot Time + API changes | ca. 0:50

[[Back]](../README.md)