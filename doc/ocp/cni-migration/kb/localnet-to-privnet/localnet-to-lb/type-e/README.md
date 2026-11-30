# Migrate from Localnet to Linux Bridge - Type E

[[Back]](../README.md)

## Introduction

Optimization of [workflow d](../type-c/README.md) that does not require extra interface. Achieved by phased (node-by-node) deployment of Linux Bridge combined with live migration of the virtual machines. This approach also avoids break-before-make scenario and should have similar outcome.

## Workflow

Preparation
- analyze existing affinity and node selector rules per virtual machine to detect list of live migration candidate nodes per virtual machine
- restart required or migration required virtual machine condition unexpected
- select least loaded node as the first one

For every node and for every virtual machine running on that node
- if the virtual machine is down, do nothing
- if vm is live migration ready and there are at least 1 candidate nodes other than current node
    - remember all affinity and node selector definitions and clean it up by patching
    - if no candidate node has transitioned yet
        - annotate the virtual machine with other candidate nodes
        - trigger live migration
        - vm will move to the node with ovs active
    - if at least of the candidate nodes has transitioned
        - annotate the virtual machine with transitioned nodes
        - live nad update
        - vm will move to the node with lb active
- if vm is not live migration friendly or has only 1 candidate node
    - shutdown the virtual machines
    - remember all affinity and node selector definitions and clean it up by patching
    - annotate the virtual machine with current node as single candidate node
- once all virtual machines are migrated or shutdown
    - if this is the very first node
        - label the node
        - create bridge with node selector using label
        - create nads
    - if this is consecutive node
        - label the node
    - wait until bridge is created
- for the virtual machines that were originally shut down
    - update multus definition
    - that virtual machine will not be touched again
- for the virtual machines that were shut down by workflow
    - update multus definition
    - bring virtual machine up
    - it will not change location due to affinity
    - once it is up, restore original affinity and node selectors
    - that virtual machine will not be touched again
- for the virtual machines that were migrated to ovs
    - annotate the virtual machine with current node
    - live nad update
    - wait till virtual machine migrates 
    - re-annotate the virtual machine with original definition
    - that virtual machine will not be touched again
- for the virtual machines that were migrated to other lb node
    - annotate the virtual machine with current node
    - trigger live migration
    - wait till virtual machine migrates 
    - re-annotate the virtual machine with original definition
    - that virtual machine will not be touched again

Once the procedure for node is finished
- node still has ovs but with upstream detached
- linux bridge instantiated on the node with upstream attached
- virtual machines' location the same
- annotations and node selectors are restored

Once bridge deployed on all nodes
- decomission cudn and localnet
- the virtual machines are back with all original annotations and node selectors
- if lb is deployed on all nodes
    - update `NodeNetworkConfigurationPolicy` for Linux Bridge to remove nodeSelector
    - remove node label
- if lb is deployed on subset of nodes, leave nodeSelectors and node labels

## Analysis

- [verification](./verification/README.md)
- [automation](./automation/README.md)

## Outcome

tbd

[[Back]](../README.md)