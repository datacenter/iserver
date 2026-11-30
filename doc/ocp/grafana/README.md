# Grafana Operator

[[Back]](../Operations.md)

![Logo](../images/grafana/logo.png)

[Grafana Operator](https://github.com/grafana/grafana-operator) is an open-source based Kubernetes operator that manages Grafana instances and its resources. 

## Knowledge base

- [overview](./overview.md)
- [grafana instance](./grafana_instance.md)
- [empty dashboard](./add_empty_dashboard.md)
- [dashboard with panels](./add_panels_dashboard.md)
- [integration with Intersight OpenTelemtry](https://github.com/akaliwod/imonitor/blob/master/README.md)

## Commands

Command | Intent | Details
--- | --- | ---
iserver get ocp grafana | check the grafana operator state | [Link](./get.md)
iserver set ocp grafana --mode operator | install grafana operator | [Link](./create_operator.md)
iserver set ocp grafana --mode instance | create and configure instance | [Link](./create_instance.md)
iserver set ocp task | in task way | [Link](./create_task.md)
iserver delete ocp grafana --mode operator | delete nvidia grafana operator | [Link](./delete_operator.md)
iserver delete ocp grafana --mode instance | delete instance | [Link](./delete_instance.md)
iserver delete ocp grafana --mode wipe | delete grafana crds | [Link](./delete_wipe.md)
iserver delete ocp task | in task way | [Link](./delete_task.md)

[[Back]](../Operations.md)