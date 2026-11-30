# Migrate from OVN Localnet to Linux bridge

[[Back]](../README.md)

## Goal 

- analyze the virtual machine migration options from secondary interface connected to OVS Localnet to Linux Bridge
- quantify the impact i.e. virtual machine downtime or unreachability time
- the broader context of this analysis is the phased migration workflow from OVN localnet to Cilium Private Network via Linux Bridge during CNI migration

## Test Environment

- OpenShift cluster with OVN CNI following the [setup](./preperation.md)
- [verification setup](./common/verification/README.md)
- [automation setup](./common/automation/README.md)

## Workflows 

>[!NOTE]
>Outage time example based on the test environment setup, real values may depend on multiple factors incl. scale

Type | Description | OpenShift Version | Kubevirt Version | Live Migration | Extra upstream | VM Remains Up | Key Outage Reason | Alpine Linux Example 
--- | --- | --- | --- | --- | --- | --- | --- | ---
[A](./type-a/README.md) | Change network on vm shutdown | Any | Any | -- | -- | :x: | VM Boot Time + API changes | ca. 2min
[B](./type-b/README.md) | Hot plug/unplug | 4.17+ | 1.4+ | :white_check_mark: | -- | :white_check_mark: | 2-step live migration incl. disconnected step + API changes | ca. 2min
[C](./type-c/README.md) | Live update | 4.22+ | 1.8+ | :white_check_mark: | -- | :white_check_mark: | upstream interface swap + live migration + API changes | ca. 30sec
[D](./type-d/README.md) | Live update with extra upstream | 4.22+ | 1.8+ | :white_check_mark: | :white_check_mark: | :white_check_mark: | live migration | ca. 0-10sec 
[E](./type-e/README.md) | Live update with node-by-node migration | 4.22+ | 1.8+ | :white_check_mark: | -- | :white_check_mark: | live migration | tbd

[[Back]](../README.md)