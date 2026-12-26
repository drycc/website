+++
title = "Configuring Postgres"
description = "Drycc Workflow's controller, passport, grafana, and quickwit components rely on a PostgreSQL database to store platform state."
+++

## Configuring Postgres

By default, Drycc Workflow ships with the [database] component, which provides an in-cluster PostgreSQL database backed up to in-cluster or off-cluster [object storage]. Experience has shown that many operators who already opt for off-cluster object storage also prefer to host Postgres off-cluster, using Amazon RDS or similar. When exercising both options, a Workflow installation becomes entirely stateless, and is thus restored or rebuilt with greater ease should the need ever arise.

## Provisioning off-cluster Postgres

First, provision a PostgreSQL RDBMS using the cloud provider or other infrastructure of your choice. Take care to ensure that security groups or other firewall rules permit connectivity from your Kubernetes worker nodes, any of which may host the Workflow controller component.

Take note of the following:

1. The hostname or public IP of your PostgreSQL RDBMS
2. The port on which your PostgreSQL RDBMS runs — typically 5432

Within the off-cluster RDBMS, manually provision a database user and one database for each Workflow component that uses PostgreSQL: `controller`, `passport`, `grafana`, and `quickwit` (the defaults created by `database.initDatabases`).

If you can log into the RDBMS as a superuser or a user with appropriate permissions, this process typically looks like this:

```
$ psql -h <host> -p <port> -d postgres -U <"postgres" or your own username>
> create user drycc with password '<password>';
> create database controller with owner drycc;
> create database passport with owner drycc;
> create database grafana with owner drycc;
> create database quickwit with owner drycc;
> \q
```

## Configuring Workflow

The Helm chart for Drycc Workflow can be configured to connect each component to an off-cluster PostgreSQL database.

* **Step 1:** If you haven't already fetched the values, do so with `helm show values oci://registry.drycc.dev/drycc/charts/workflow > values.yaml`
* **Step 2:** Update database connection details in `values.yaml`:
    * Set `database.enabled` to `false`.
    * Set `controller.databaseUrl` and `passport.databaseUrl` to the component database URLs. `controller.databaseReplicaUrl` and `passport.databaseReplicaUrl` are optional read-replica URLs.
    * Set `grafana.databaseUrl` and `quickwit.databaseUrl` to their database URLs.
    * Set `global.platformDomain` to your platform domain.
    * Save your changes.
    * Note: you do not need to (and must not) base64 encode any values, as the Helm chart handles encoding as necessary.

You are now ready to `helm upgrade --install drycc oci://registry.drycc.dev/drycc/charts/workflow --namespace drycc -f values.yaml` [as usual](/topics/installing-workflow-workflow/).

[database]: /topics/understanding-workflow-components/#database
[object storage]: /topics/installing-workflow-configuring-object-storage/
