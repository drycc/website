---
title: Installing Drycc Workflow
linkTitle: Installing Workflow
description: This document is aimed at those who have already provisioned a Kubernetes cluster and want to install Drycc Workflow.
weight: 2
---

If help is required getting started with Kubernetes and Drycc Workflow, follow the [quickstart guide](../quickstart/overview.md) for assistance.

## Prerequisites

1. Verify the [Kubernetes system requirements](system-requirements.md).
2. Install [Helm and the Drycc Workflow CLI](../quickstart/install-cli-tools.md).
3. Install a Gateway API implementation (Envoy Gateway by default), cert-manager, and the `eg` GatewayClass. The [gateway guide](gateway.md) covers both the scripted and manual paths.

## Check Your Setup

Check that Helm is available and supports OCI registries (Helm 3.8 or later):

```
$ helm version
version.BuildInfo{Version:"v3.16.0", ...}
```

## Choose Your Deployment Strategy

Drycc Workflow includes everything it needs to run out of the box. However, these defaults are aimed at simplicity rather than production readiness. Production and staging deployments of Workflow should, at a minimum, use off-cluster storage, which is used by Workflow components to store and back up critical data. Should an operator need to completely reinstall Workflow, the required components can recover from off-cluster storage. See [configuring object storage](configuring-object-storage.md).

More rigorous installations can use external services for:

* [Postgres](configuring-postgres.md) — for example AWS RDS.
* [Registry](configuring-registry.md) — for example Quay.io, Docker Hub, Amazon ECR, or Google Artifact Registry.
* Valkey — for example AWS ElastiCache or another Redis-compatible service; set `valkey.enabled=false` and the component `valkeyUrl` values.
* [Grafana](../managing-workflow/platform-monitoring.md#off-cluster-grafana).

### Gateway and Certificates

Workflow requires a Gateway API implementation and cert-manager. The platform serves HTTPS on every endpoint; `global.certificateIssuer` selects `selfSigned`, `acme`, or `external` issuance. See [Installing Gateway](gateway.md) and [Requirements](system-requirements.md#cert-manager).

## Install Drycc Workflow

The Workflow installer provisions Kubernetes, the gateway, cert-manager, the platform, and JuiceFS in one pass:

```
$ export PLATFORM_DOMAIN=drycc.cc
$ export CERTIFICATE_ISSUER=selfSigned
$ curl -sfL https://www.drycc.cc/install.sh | bash -
```

To install into an existing cluster with Helm instead:

```
$ kubectl create namespace drycc
$ helm upgrade --install drycc oci://registry.drycc.cc/drycc/charts/workflow \
    --namespace drycc \
    --set global.platformDomain=drycc.cc \
    --set global.certificateIssuer=selfSigned \
    --set gateway.gatewayClass=eg \
    --set controller.appGatewayClass=eg
```

To pull images through a different registry, set `imageRegistry` on each component, for example `--set builder.imageRegistry=quay.io --set controller.imageRegistry=quay.io`, or use the installer's `DRYCC_REGISTRY` variable. The full value list is in the Workflow chart's [values.yaml][values].

Helm installs a variety of Kubernetes resources in the `drycc` namespace. Wait for the pods to become ready:

```
$ kubectl --namespace=drycc get pods
```

If it's preferred to have `kubectl` automatically update as pod states change, run (type Ctrl-C to stop the watch):

```
$ kubectl --namespace=drycc get pods -w
```

Depending on the order in which the Workflow components initialize, some pods may restart. This is common during installation: if a component's dependencies are not yet available, that component exits and Kubernetes restarts it automatically.

Once all pods are in the `READY` state, Drycc Workflow is running.

For more installation parameters, see the Workflow chart's [values.yaml][values].

After installing Workflow, [register a user and deploy an application](../quickstart/deploy-an-app.md).

## Configure DNS

Users must set up a wildcard hostname for the platform domain. Point `*.$host` at the gateway address:

```
$ kubectl -n drycc get gateway drycc-gateway
NAME            CLASS   ADDRESS         PROGRAMMED   AGE
drycc-gateway   eg      203.0.113.10    True         5m
```

For `drycc.cc`, create this record:

| Name | Type | Value |
|------|------|-------|
| `*.drycc.cc` | A | `203.0.113.10` |

Once all pods are in the `READY` state and `*.$host` resolves to the gateway address, Workflow is reachable.

If your Kubernetes cluster does not provide a public network load balancer, see [Configuring DNS](../managing-workflow/configuring-dns.md) for node IP and `ip.drycc.cc` options.

[values]: https://github.com/drycc/workflow/blob/main/charts/workflow/values.yaml