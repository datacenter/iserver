# Loki Operator

[[Back]](../Operations.md)

The Loki Operator in Red Hat OpenShift is a Kubernetes controller that automates the deployment, scaling, configuration, and lifecycle management of Grafana Loki as an in-cluster log storage engine.

## Commands

Command | Intent | Details
--- | --- | ---
iserver get ocp loki | check the loki operator state | [Link](./get.md)
iserver set ocp loki --mode operator | install loki operator | [Link](./create_operator.md)
iserver set ocp task | in task way | [Link](./create_task.md)
iserver delete ocp loki --mode operator | uninstall loki operator | [Link](./delete_operator.md)
iserver delete ocp task | in task way | [Link](./delete_task.md)

[[Back]](../Operations.md)