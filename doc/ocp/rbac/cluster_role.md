## Filter by name

```
python.exe .\iserver.py get k8s crb --cluster bm4 --name console-ext*  
Cluster: bm4 (type: ocp)
\
+----+---------------------------+---------------------------+---------------+-----+
| ID | Cluster Role Binding      | Role                      | Subject       | Age |
+----+---------------------------+---------------------------+---------------+-----+
| 1  | console-extensions-reader | console-extensions-reader | Group         | 9d  | 
|    |                           |                           | system        |     | 
|    |                           |                           | authenticated |     | 
+----+---------------------------+---------------------------+---------------+-----+
```

## Filter by role name

```
python.exe .\iserver.py get k8s crb --cluster bm4 --role lvms-operator*               
Cluster: bm4 (type: ocp)
\
+----+--------------------------------------------------------------+--------------------------------------------------------------+-------------------+-----+
| ID | Cluster Role Binding                                         | Role                                                         | Subject           | Age |
+----+--------------------------------------------------------------+--------------------------------------------------------------+-------------------+-----+
| 1  | lvms-operator.v4.21.2-3sy9pYWeSGiqgW13Cm49ASF7imHgjUhm1byvgX | lvms-operator.v4.21.2-3sy9pYWeSGiqgW13Cm49ASF7imHgjUhm1byvgX | ServiceAccount    | 5d  | 
|    |                                                              |                                                              | openshift-storage |     | 
|    |                                                              |                                                              | vg-manager        |     | 
+----+--------------------------------------------------------------+--------------------------------------------------------------+-------------------+-----+
```

## Filter by service account namespace

```
python.exe .\iserver.py get k8s crb --cluster bm4 --sa openshift-monitoring/*
Cluster: bm4 (type: ocp)
\
+----+-------------------------------------------+-------------------------------------------+-----------------------------+-----+
| ID | Cluster Role Binding                      | Role                                      | Subject                     | Age |
+----+-------------------------------------------+-------------------------------------------+-----------------------------+-----+
| 1  | alertmanager-main                         | alertmanager-main                         | ServiceAccount              | 9d  | 
|    |                                           |                                           | openshift-monitoring        |     | 
|    |                                           |                                           | alertmanager-main           |     | 
+----+-------------------------------------------+-------------------------------------------+-----------------------------+-----+
```

## Filter by service account namespace/name

```
python.exe .\iserver.py get k8s crb --cluster bm4 --sa openshift-storage/lvms-operator
Cluster: bm4 (type: ocp)
\
+----+--------------------------------------------------------------+--------------------------------------------------------------+-------------------+-----+
| ID | Cluster Role Binding                                         | Role                                                         | Subject           | Age |
+----+--------------------------------------------------------------+--------------------------------------------------------------+-------------------+-----+
| 1  | lvms-operator-service-system:auth-delegator                  | system                                                       | ServiceAccount    | 8d  | 
|    |                                                              | auth-delegator                                               | openshift-storage |     | 
|    |                                                              |                                                              | lvms-operator     |     | 
+----+--------------------------------------------------------------+--------------------------------------------------------------+-------------------+-----+
```