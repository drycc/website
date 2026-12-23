---
title: PostgreSQL Major Version Upgrade
linkTitle: PostgreSQL Major Version Upgrade
description: Upgrade the Drycc database PostgreSQL cluster across major versions with an offline pg_upgrade workflow.
weight: 7
---

{{% alert title="Downtime required" color="warning" %}}
A PostgreSQL major-version upgrade is an offline operation. All database pods
are stopped while the primary data directory is upgraded. Replicas are rebuilt
after the new primary starts.
{{% /alert %}}

Drycc database images declare their PostgreSQL major version in `PG_MAJOR`. The
data directory declares its own major version in `/data/<major>/PG_VERSION`.
When the image major is newer than the only existing data directory, the
entrypoint refuses to start the database. This prevents Patroni from creating an
empty cluster on the new version.

## Before you begin

- Enable persistent storage for the database chart.
- Take a WAL-G full backup and verify that it can be restored.
- Use the same OS codename for the source and target images.
- Confirm that every extension used by the cluster is available for the target
  major.
- The upgrade Job must be able to reach the Drycc stack download endpoint.
- Disable WAL-G restore mode; the chart suspends the backup CronJob during the
  upgrade window.

## Upgrade procedure

1. Move the Patroni leader to the ordinal-0 pod:

   ```bash
   kubectl -n drycc exec <current-leader-pod> -- \
     patronictl switchover drycc-database \
     --candidate drycc-database-0 --force
   ```

2. Scale the database StatefulSet to zero, one member at a time.

3. Start the upgrade Job by upgrading the chart with the target image:

   ```bash
   helm upgrade drycc-database drycc/database \
     --namespace drycc \
     --set imageTag=<target-image-tag> \
     --set postgres.majorVersion=19 \
     --set upgrade.enabled=true \
     --set upgrade.sourceMinor=6 \
     --set upgrade.primaryPVC=database-data-drycc-database-0
   ```

   The chart keeps the StatefulSet at zero and creates a Job that runs
   `pg_upgrade --link` on the primary PVC. `upgrade.sourceMinor` is the source
   image's PostgreSQL minor version (for example, `6` for 18.6); a data
   directory records only the major version.

4. After the Job succeeds, clear the Patroni DCS initialize state with
   `patronictl -c /data/patroni.yaml remove drycc-database` (this requires
   temporary administrator access to the DCS), then delete the replica PVCs so
   replicas clone from the upgraded primary:

   ```bash
   kubectl -n drycc delete pvc \
     database-data-drycc-database-1 \
     database-data-drycc-database-2
   ```

5. Start the new major:

   ```bash
   helm upgrade drycc-database drycc/database \
     --namespace drycc \
     --set imageTag=<target-image-tag> \
     --set postgres.majorVersion=19 \
     --set upgrade.enabled=false
   ```

6. Verify the server version, business data, replication health, and a new
   WAL-G backup. Run `ANALYZE` and apply any `update_extensions.sql` produced by
   `pg_upgrade`.

## Rollback

Before the new primary starts, the old data directory is still available and
the image can be reverted. After the new primary starts, `--link` makes the old
directory unsafe; restore the pre-upgrade backup instead. Use
`upgrade.method=copy` or `clone` when a post-start rollback path is required.

The complete operational runbook is maintained in the
[database repository](https://github.com/drycc/database/blob/main/docs/postgres-major-upgrade.md).