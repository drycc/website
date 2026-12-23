---
title: Upgrading Workflow
linkTitle: Upgrading Workflow
description: Drycc Workflow releases may be upgraded in-place with minimal downtime.
weight: 6
---

This upgrade process requires:

* Helm 4.0 or later
* Configured off-cluster storage for production installations (see [Configuring Object Storage](../installing-workflow/configuring-object-storage.md))

## Upgrade Process

### Step 1: Apply the Workflow upgrade

Helm updates the Workflow release in place. Traffic to applications deployed through
Workflow continues to flow during the upgrade. No service interruptions should occur.

If Workflow is not configured to use off-cluster Postgres, the Workflow API may experience a brief
period of downtime while the database recovers from backup.

First, find the name of the release Helm manages in the `drycc` namespace:

```
$ helm list --namespace drycc
```

Then upgrade the release. `--reset-then-reuse-values` preserves your existing values while applying the new chart defaults:

```
$ helm upgrade drycc oci://registry.drycc.cc/drycc/charts/workflow \
    --namespace drycc \
    --reset-then-reuse-values --wait
```

To upgrade the platform components and infrastructure charts together with the same sequence used by the installer, run the installer's `upgrade` function:

```
$ curl -sfL https://www.drycc.cc/install.sh | bash -s - upgrade
```

If you customized the Workflow chart values with a values file, pass it with `-f values.yaml` instead of relying on the stored release values.

### Step 2: Verify Upgrade

Verify that all components have started and passed their readiness checks:

```
$ kubectl --namespace=drycc get pods
NAME                                     READY     STATUS    RESTARTS   AGE
drycc-builder-2448122224-3cibz            1/1       Running   0          5m
drycc-controller-1410285775-ipc34         1/1       Running   3          5m
drycc-controller-celery-694f75749b-cmxxn  3/3       Running   0          5m
drycc-database-e7c5z                      1/1       Running   0          5m
drycc-fluentbit-45h7j                     1/1       Running   0          5m
drycc-grafana-tm266                       1/1       Running   0          5m
drycc-registry-1814324048-yomz5           1/1       Running   0          5m
```

Also verify the platform gateway and certificate remain healthy:

```
$ kubectl --namespace drycc get gateway drycc-gateway
$ kubectl --namespace drycc get certificate drycc-tls
```

### Step 3: Upgrade the Drycc Client

Users of Drycc Workflow should now upgrade their drycc client to avoid getting `WARNING: Client and server API versions do not match. Please consider upgrading.` warnings.

```
curl -sfL https://www.drycc.cc/install-cli.sh | bash - && sudo mv drycc $(which drycc)
```

[Configuring Object Storage]: ../installing-workflow/configuring-object-storage.md
