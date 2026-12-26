+++
title = "Production Deployments"
description = "When preparing a Workflow deployment for production workloads, there are some additional recommendations."
+++

## Run Workflow with External Object Storage

In production, persistent storage should use an external S3-compatible object store. An external object store removes state from worker nodes, reduces resource usage, and simplifies operations.

Running Workflow without the in-cluster storage component provides several advantages:

- Removes state from worker nodes
- Reduces resource usage
- Reduces complexity and operational burden

See [Configuring Object Storage][] for details. For an off-cluster database, see [Configuring Postgres](/topics/installing-workflow-configuring-postgres/), and for an external container registry, see [Configuring Registry](/topics/installing-workflow-configuring-registry/).

## Use a Publicly Trusted Certificate

The default `global.certificateIssuer=selfSigned` is intended for private networks. For a production cluster on a public domain, set `CERTIFICATE_ISSUER=acme` so cert-manager obtains a publicly trusted certificate. If you use a certificate from a traditional CA, set `CERTIFICATE_ISSUER=external` and create the `drycc-tls` Secret before installing. See [Requirements](/topics/installing-workflow-system-requirements/#cert-manager).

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

See [Workspaces and Access](/topics/users-workspaces/#app-limits-and-quotas) and [Tuning Component Settings][customizing controller].

## Grafana Access

Grafana authenticates users through Passport, and self-service signups are disabled in the chart configuration. Grant Grafana access by adding the user to Passport. See [Platform Monitoring](/topics/managing-workflow-platform-monitoring/) for the Grafana endpoint and persistence settings.

[configuring object storage]: /topics/installing-workflow-configuring-object-storage/
[customizing controller]: /topics/managing-workflow-tuning-component-settings/#customizing-the-controller
[security considerations]: /docs/security/1d6a97d0.txt
[storage]: /topics/understanding-workflow-components/#object-storage
[registry]: /topics/understanding-workflow-components/#registry
