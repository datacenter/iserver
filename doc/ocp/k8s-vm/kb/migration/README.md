# Virtual Machine Migration

[[Back]](../../README.md)

Live migration moves a running virtual machine to another node without interrupting the workload. It enables smooth transitions during cluster upgrades and node maintenance. Traffic is encrypted using TLS by default.

Requirements
- shared storage with ReadWriteMany (RWX) access mode
- sufficient RAM and network bandwidth
- restricted to users who are explicitly granted `kubevirt.io:migrate` cluster role (OCP 4.19+)
- dedicated Multus network for live migration is highly recommended

You can adjust your cluster-wide live migration settings based on the type of workload and migration scenario. This enables you to control how many VMs migrate at the same time, the network bandwidth you want to use for each migration, and how long OpenShift Virtualization attempts to complete the migration before canceling the process. Configure these settings in the cluster-wide HyperConverged custom resource (CR) and use MigrationPolicy to fine-tune the behavior for group of virtual machines.

The live migration requests are represented by VirtualMachineInstanceMigration (VMIM) custom resources.

More detailed information
- [migration vs. eviction](./migration_vs_eviction.md)
- [migration settings](./settings.md)
- [migration timers](./timers.md)
- [VirtualMachineInstanceMigration CR](./vmim.md)
- [migration data transfer](./network_copy.md)
- [example: nad update triggered migration](./migrate_with_lb_nad_change.md)

[[Back]](../../README.md)