---
title: Requirements
linkTitle: System Requirements
description: Kubernetes, gateway, certificate, storage, and resource requirements for running Drycc Workflow.
weight: 1
---

## Kubernetes Versions

Drycc Workflow requires **Kubernetes v1.34 or later** and a matching `kubectl`. The gateway stack targets Envoy Gateway v1.10, whose compatibility baseline is Kubernetes 1.34. The default install path also provisions JuiceFS application storage through TiDB Operator v2, which requires Kubernetes 1.30 or later (satisfied by the 1.34 requirement).

Helm 4.0 or later is required to install the Workflow charts.

The platform uses the Gateway API **standard channel** (v1.6 or later, `gateway.networking.k8s.io/v1`), including `Gateway`, `HTTPRoute`, `GRPCRoute`, `TCPRoute`, `UDPRoute`, `TLSRoute`, and `ListenerSet`. The experimental channel is not required.

## Components Requirements

### Gateway

Drycc uses [Envoy Gateway][envoy-gateway] as its Gateway API implementation. The Workflow installer deploys Envoy Gateway and creates a `GatewayClass` named `eg`, which is the default `GATEWAY_CLASS`. Any Gateway API implementation that supports the standard-channel resources above can be used instead; set `GATEWAY_CLASS` and `CONTROLLER_APP_GATEWAY_CLASS` when installing.

Each application gets its own Gateway and Envoy data plane in the application namespace. Port 443 serves HTTPS; port 80 exists for ACME HTTP-01 challenges and redirects to HTTPS.

### cert-manager

[cert-manager][cert-manager] is a core dependency in every installation profile. It issues the platform certificate according to `global.certificateIssuer`:

| Value | Behavior |
|-------|----------|
| `selfSigned` | cert-manager issues a self-signed certificate. Default; browsers warn unless the CA is trusted, and the CLI uses `--ca-cert` or `--insecure`. |
| `acme` | cert-manager obtains a publicly trusted certificate through ACME. The platform domain must be reachable for HTTP-01 validation. |
| `external` | The operator supplies the certificate in Secret `drycc-tls` (`tls.crt` must contain the leaf and intermediates). The chart renders no Issuer or Certificate. |

Application-domain TLS follows the same issuer mode. In `acme` and `selfSigned` modes the Controller creates a per-application Issuer and Certificate; in `external` mode, upload and attach certificates with `drycc certs`. If you use cert-manager external account binding, keep the ACME EAB key ID and secret in the install variables shown in the [installation guide](../quickstart/install-workflow.md).

### Application Storage

Application `csi` volumes use the `juicefs` StorageClass, a `ReadWriteMany` POSIX filesystem backed by object storage. The default installer creates the JuiceFS CSI driver, a TiKV metadata cluster managed by TiDB Operator v2, and the StorageClass. The platform requires nodes to expose `/dev/fuse`.

If you use NFS or object storage volumes instead, the corresponding driver and a `ReadWriteMany` StorageClass must already exist. Set `controller.appStorageClass` to the StorageClass that `drycc volumes` should use.

### Addons

Application addons use the Crossplane-based addon platform. `drycc-addons/provider-helm` is the reference provider: it publishes one chart containing the AddonClass catalog and the per-addon instance templates. The Controller creates one namespaced composite resource per addon, and the provider's Composition provisions the backing service and publishes its connection Secret.

The Workflow umbrella chart does not install Crossplane or the addon providers. Install the runtime, API, and provider charts (and any required third-party operators) separately; `drycc addons classes` lists the available classes once the catalog is installed.

## Storage Requirements

A variety of Drycc Workflow components rely on object storage, including storing build artifacts, container images, log data, and database backups.

Drycc Workflow ships with the [storage][storage] component (RustFS) by default, which provides in-cluster S3-compatible storage.

Workflow uses S3-compatible object storage. See [configuring object storage](configuring-object-storage.md) for setup instructions.

## Resource Requirements

When deploying Drycc Workflow, provision machines with adequate resources. Drycc is a highly available distributed system, which means that Drycc components and your deployed applications move around the cluster onto healthy hosts as hosts leave the cluster for various reasons (failures, reboots, autoscalers, and so on). Because of this, you should have ample spare resources on any machine in your cluster to withstand the additional load of running services for failed machines.

Drycc Workflow components use about 2.5GB of memory across the cluster and require approximately 30GB of hard disk space, before application workloads and the JuiceFS metadata cluster. Because a machine may need to handle additional load if another one fails, each machine has minimum requirements of:

* At least 4GB of RAM (more is better)
* At least 40GB of hard disk space

TiKV metadata requires SSD-class persistence. On clusters with fewer than three Ready nodes, the JuiceFS metadata cluster runs with single replicas and provides no availability; use three or more nodes for production.

These estimates are for Drycc Workflow and Kubernetes only. Be sure to leave enough spare capacity for your application footprint as well.

Running smaller machines will likely result in increased system load and has been known to result in component failures and instability.

[envoy-gateway]: https://gateway.envoyproxy.io/
[cert-manager]: https://cert-manager.io/
[storage]: ../understanding-workflow/components.md#object-storage
