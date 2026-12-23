---
title: Troubleshooting using Kubectl
linkTitle: Troubleshooting using Kubectl
description: Kubernetes provides a command line tool for communicating with a Kubernetes cluster's control plane, using the Kubernetes API.
weight: 2
---

This document describes how one can use `kubectl` to debug any issues with the cluster.

## Diving into the Components

Using `kubectl`, one can inspect the cluster's current state. When Workflow is installed
with `helm`, Workflow is installed into the `drycc` namespace. To inspect if Workflow is
running, run:

	$ kubectl --namespace=drycc get pods
	NAME                          READY     STATUS              RESTARTS   AGE
	drycc-builder-gqum7            0/1       ContainerCreating   0          4s
	drycc-controller-h6lk6         0/1       ContainerCreating   0          4s
	drycc-controller-celery-cmxxn  0/3       ContainerCreating   0          4s
	drycc-database-56v39           0/1       ContainerCreating   0          4s
	drycc-fluentbit-xihr1          0/1       Pending             0          2s
	drycc-storage-c2exb            0/1       Pending             0          3s
	drycc-grafana-9ccur            0/1       Pending             0          3s
	drycc-registry-5bor6           0/1       Pending             0          3s

{{% alert title="Note" color="primary" %}} tip
To save precious keystrokes, alias `kubectl --namespace=drycc` to `kd` so it is easier to type
in the future.
{{% /alert %}}

To fetch the logs of a specific component, use `kubectl logs`:

	$ kubectl --namespace=drycc logs drycc-controller-h6lk6
	system information:
	Django Version: 5.x
	Python 3.x
	Django checks:
	System check identified no issues.
	[...]

To dive into a running container to inspect its environment, use `kubectl exec`:

	$ kubectl --namespace=drycc exec -it drycc-database-0 -- psql -U postgres
	psql (18.6)
	Type "help" for help.

	postgres=# \l
	                                                List of databases
	     Name          |  Owner   | Encoding |  Collate   |   Ctype    |   Access privileges
	-------------------+----------+----------+------------+------------+-----------------------
	 controller        | postgres | UTF8     | en_US.utf8 | en_US.utf8 |
	 passport          | postgres | UTF8     | en_US.utf8 | en_US.utf8 |
	 grafana           | postgres | UTF8     | en_US.utf8 | en_US.utf8 |
	 quickwit          | postgres | UTF8     | en_US.utf8 | en_US.utf8 |
	 postgres          | postgres | UTF8     | en_US.utf8 | en_US.utf8 |
	 template0         | postgres | UTF8     | en_US.utf8 | en_US.utf8 | =c/postgres          +
	                   |          |          |            |            | postgres=CTc/postgres
	 template1         | postgres | UTF8     | en_US.utf8 | en_US.utf8 | =c/postgres          +
	                   |          |          |            |            | postgres=CTc/postgres
	(4 rows)
	postgres=# \connect controller
	You are now connected to database "controller" as user "postgres".
	controller=# \dt
	                                 List of relations
	 Schema |              Name              | Type  |      Owner
	--------+--------------------------------+-------+-------------------
	 public | api_app                        | table | postgres
	 public | api_build                      | table | postgres
	 public | api_certificate                | table | postgres
	 public | api_config                     | table | postgres
	 public | api_domain                     | table | postgres
	 public | api_key                        | table | postgres
	 public | api_push                       | table | postgres
	 public | api_release                    | table | postgres
	 public | auth_group                     | table | postgres
	 --More--
	 controller=# SELECT COUNT(*) from api_app;
	 count
	-------
	     0
	(1 row)
