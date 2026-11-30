# Loki Operator - Create Operator

[[Back]](./README.md)

## HowTo

```
# iserver set ocp loki --cluster bm1 --mode operator --no-confirm

# iserver set ocp loki --mode operator
  --cluster TEXT     Cluster Name
  --channel TEXT     Operator channel  [default: __default__]
  --no-confirm       Confirmation mode
```

## Workflow

- create openshift-operators-redhat namespace
- create operator group
- create subscription with user controlled channel or defaultChannelName

## Requirements

None

## Expected outcome

![OperatorCreate](../images/loki/operator_create.png)

## Example

```
# iserver set ocp loki --cluster bm1 --mode operator --no-confirm

OpenShift Workflow - Loki Operator - Create Operator
====================================================

OpenShift Cluster: bm1

Create Namespace
----------------
- name: openshift-operators-redhat

~~~
apiVersion: v1
kind: Namespace
metadata:
  labels:
    openshift.io/cluster-monitoring: 'true'
  name: openshift-operators-redhat
~~~
Namespace [openshift-operators-redhat] created
Wait for namespace [timeout:60]...

Check labels
- openshift.io/cluster-monitoring:true found

Create OperatorGroup
--------------------
- namespace: openshift-operators-redhat
- name: loki-operator

~~~
apiVersion: operators.coreos.com/v1
kind: OperatorGroup
metadata:
  name: loki-operator
  namespace: openshift-operators-redhat
spec:
  upgradeStrategy: Default
~~~
OperatorGroup [openshift-operators-redhat/loki-operator] created
Wait for OperatorGroup openshift-operators-redhat/loki-operator [timeout:60s]

Create Subscription
-------------------
Subscription: openshift-operators-redhat/loki-operator
Source: openshift-marketplace/redhat-operators/loki-operator
Install plan approval: Automatic
Getting subscription and package manifest information...
Resolving channel name...
Channel: stable-6.7
- CSV [loki-operator.v6.7.0]
- CSV Display name [Loki Operator]
- CVS Version [6.7.0]
- CSV Provider [{'name': 'Red Hat'}]
- CSV Maturity [alpha]

~~~
apiVersion: operators.coreos.com/v1alpha1
kind: Subscription
metadata:
  name: loki-operator
  namespace: openshift-operators-redhat
spec:
  channel: stable-6.7
  installPlanApproval: Automatic
  name: loki-operator
  source: redhat-operators
  sourceNamespace: openshift-marketplace
  startingCSV: loki-operator.v6.7.0
~~~

Subscription created

Wait for subscription install plan started [timeout:360]...
Install plan: install-wrxwj
Wait for subscription install plan ready [timeout:600]...
Install plan succeeded

Completed tasks
- Loki operator installed

+----+----------------+-------+-----------------+---------+---------+--------------+
| ID | Target         | Scope | Workflow        | Changes | Success | Duration [s] |
+----+----------------+-------+-----------------+---------+---------+--------------+
| 1  | ocp:bm1        | loki  | create operator | 3       | ✓       | 58           | 
+----+----------------+-------+-----------------+---------+---------+--------------+
```

[[Back]](./README.md)