---
title: Production Deployments
linkTitle: Production Deployments
description: When preparing a Workflow deployment for production workloads, there are some additional recommendations.
weight: 6
---

## Run Workflow with External Object Storage

In production, persistent storage should use an external object store. On AWS, GCE/GKE, or Azure, Amazon S3, Google Cloud Storage, or Azure Blob Storage remove state from worker nodes, reduce resource usage, and simplify operations.

Running Workflow without the in-cluster storage component provides several advantages:

- Removes state from worker nodes
- Reduces resource usage
- Reduces complexity and operational burden

See [Configuring Object Storage][] for details. For an off-cluster database, see [Configuring Postgres](../installing-workflow/configuring-postgres.md), and for an external container registry, see [Configuring Registry](../installing-workflow/configuring-registry.md).

## Use a Publicly Trusted Certificate

The default `global.certificateIssuer=selfSigned` is intended for private networks. For a production cluster on a public domain, set `CERTIFICATE_ISSUER=acme` so cert-manager obtains a publicly trusted certificate. If you use a certificate from a traditional CA, set `CERTIFICATE_ISSUER=external` and create the `drycc-tls` Secret before installing. See [Requirements](../installing-workflow/system-requirements.md#cert-manager).

## Review Security Considerations

There are additional security-related considerations when running Workflow in production. See [Security Considerations][] for details.

## Registration is Admin-Only

By default, registration with Passport is in `admin_only` mode. The administrator account is created from `passport.adminUsername` and `passport.adminPassword` (or generated on first install when the password is empty), and subsequent registrations are allowed only when requested by an administrator.

See the following documentation to learn about changing registration mode:

- [Customizing Controller][]

## Set Workspace and Application Quotas

Production clusters should bound resource growth with:

- `DRYCC_WORKSPACE_MAX_APPS` — maximum applications per workspace (default 10; 0 disables the limit).
- `config.resourceQuotaTemplate` — the Kubernetes `ResourceQuota` template applied to each application namespace.

See [Workspaces and Access](../users/workspaces.md#app-limits-and-quotas) and [Tuning Component Settings][customizing controller].

## Disable Grafana Signups

It is also recommended to disable signups for the Grafana dashboards.

Please see the following documentation to learn about disabling Grafana signups:

- [Customizing Monitor][]

[configuring object storage]: ../installing-workflow/configuring-object-storage.md
[customizing controller]: tuning-component-settings.md#customizing-the-controller
[customizing monitor]: tuning-component-settings.md#customizing-the-monitor
[security considerations]: ../security/1d6a97d0.txt
[storage]: ../understanding-workflow/components.md#object-storage
[registry]: ../understanding-workflow/components.md#registry