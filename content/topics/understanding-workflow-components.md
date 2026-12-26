+++
title = "Components"
description = "Workflow is comprised of a number of small, independent services that combine to create a distributed CaaS."
+++

All Workflow components are deployed as services (and associated controllers) in your Kubernetes cluster.
If you are interested we have a more detailed exploration of the [Workflow architecture][architecture].

All of the componentry for Workflow is built with composability in mind. If you
need to customize one of the components for your specific deployment or need
the functionality in your own project we invite you to give it a shot!

## Controller

**Project Location:** [drycc/controller](https://github.com/drycc/controller)

The controller component is an HTTP API server which serves as the endpoint for
the `drycc` CLI. The controller provides all of the platform functionality as
well as interfacing with your Kubernetes cluster. The controller persists all
of its data to the database component.

## Passport

**Project Location:** [drycc/passport](https://github.com/drycc/passport)

The passport component exposes a web API and provide OAuth2 authentication.

## Database

**Project Location:** [drycc/database](https://github.com/drycc/database)

The database component is a managed [PostgreSQL][] cluster which holds a
majority of the platform state. It runs with Patroni-managed replication and
pushes backups and WAL files to object storage via [WAL-G][]. When the database
is restarted or restored, backups are fetched and replayed from object storage
so no data is lost.

## Builder

**Project Location:** [drycc/builder](https://github.com/drycc/builder)


The builder component is responsible for accepting code pushes via [Git][] and
managing the build process of your [Application][]. The builder process is:

1. Receives incoming `git push` requests over SSH
2. Authenticates the user via SSH key fingerprint
3. Authorizes the user's access to push code to the Application
4. Starts the Application Build phase (see below)
5. Triggers a new [Release][] via the Controller

Builder currently supports both buildpack and Dockerfile based builds.

**Project Location:** [drycc/imagebuilder](https://github.com/drycc/imagebuilder)

For Buildpack-based deploys, the builder component will launch a one-shot Job
in the `drycc` namespace. This job runs `imagebuilder` component which handles
default and custom buildpacks (declared in `project.toml`). The completed image
is pushed to the managed Container registry on cluster. For more information
about buildpacks see [using buildpacks][using-buildpacks].

Unlike buildpack-based builds, for applications which contain a `Dockerfile` in
the root of the repository, it builds a Container image from that Dockerfile.
For more information see [using Dockerfiles][using-dockerfiles].

## Filer

**Project Location:** [drycc/filer](https://github.com/drycc/filer)

The filer component serves volume files through `rclone serve` and adds a
liveness ping so the serving Pod exits when the session ends. It backs the
WebDAV file access provided by `drycc volumes serve`.

## Gateway

**Project Location:** [drycc/gateway](https://github.com/drycc/gateway)

The gateway component renders the platform's Kubernetes Gateway API resources: the `Gateway/drycc-gateway`, a `ListenerSet` with per-component hostnames, HTTPS listeners, HTTP-to-HTTPS redirect routes, and the cert-manager Certificate for the platform certificate. The data plane is provided by Envoy Gateway, which runs one Envoy proxy per Gateway, including one in each application namespace for application traffic.

The gateway chart does not run a pod itself. It attaches to the `GatewayClass` selected by `gateway.gatewayClass` (`eg` by default) and serves port 443 for traffic and port 80 for ACME challenges and redirects.

## Object Storage

**Project Location:** [drycc/storage](https://github.com/drycc/storage)

All of the Workflow components that need to persist data ship them to the
object storage configured for the cluster. For example, the database ships its
WAL files, the registry stores Container images, and Quickwit stores log data.

Workflow supports either on or off-cluster storage. For production deployments
we highly recommend that you configure [off-cluster object storage][configure-objectstorage].

To facilitate experimentation, development and test environments, the default charts for
Workflow include on-cluster S3-compatible storage through the [storage](https://github.com/drycc/storage)
component (RustFS).

If you also feel comfortable using Kubernetes persistent volumes you may
configure storage to use persistent storage available in your environment.

## Registry

**Project Location:** [drycc/registry](https://github.com/drycc/registry)

The registry component is a managed container registry which holds application
images built by the builder and imagebuilder components. Registry persists
images to the object storage configured for the cluster. The in-cluster
registry always serves HTTPS; its generated CA and serving certificate persist
in the `drycc-registry-tls` Secret, and a node-level proxy DaemonSet exposes the
registry to container runtimes on each node.

## Quickwit

**Project Location:** [drycc/quickwit](https://github.com/drycc/quickwit)

Quickwit is the first engine to execute complex search and analytics queries directly on cloud storage with 
sub-second latency. Powered by Rust and its decoupled compute and storage architecture, it is designed to 
be resource-efficient, easy to operate, and scale to petabytes of data.

Quickwit is a great fit for log management, distributed tracing, and generally immutable data such as 
conversational data (emails, texts, messaging platforms) and event-based analytics.

## Fluentbit

**Project Location:** [drycc/fluentbit](https://github.com/drycc/fluentbit)

Fluent Bit is a fast and lightweight telemetry agent for logs, metrics, and traces for Linux, macOS, Windows, 
and BSD family operating systems. Fluent Bit has been made with a strong focus on performance to allow the 
collection and processing of telemetry data from different sources without complexity.


## Addons

**Project Location:** [drycc-addons/provider-helm](https://github.com/drycc-addons/provider-helm)

Addons are managed backing services. The addon platform uses Crossplane and
per-provider charts such as `provider-helm`: the Controller creates one
namespaced composite resource per addon instance, and the provider's
Composition provisions the backing service and publishes its connection Secret.
Users inspect the catalog and manage instances with `drycc addons`.

## Victoriametrics

**Project Location:** [drycc/victoriametrics](https://github.com/drycc/victoriametrics)

VictoriaMetrics is a time series database and monitoring system compatible with
the Prometheus query and ingestion ecosystem. It stores metrics as time series
with optional labels, and the platform bundles vmagent, vminsert, vmselect,
vmstorage, node-exporter, and kube-state-metrics alongside Grafana dashboards.

## See Also

* [Workflow Concepts][concepts]
* [Workflow Architecture][architecture]

[Application]: /topics/reference-guide-terms/#application
[Config]: /topics/reference-guide-terms/#config
[Git]: http://git-scm.com/
[PostgreSQL]: http://www.postgresql.org/
[WAL-G]: https://github.com/wal-g/wal-g
[architecture]: /topics/understanding-workflow-architecture/
[concepts]: /topics/understanding-workflow-concepts/
[configure-objectstorage]: /topics/installing-workflow-configuring-object-storage/
[release]: /topics/reference-guide-terms/#release
[using-buildpacks]: /topics/applications-using-buildpacks/
[using-dockerfiles]: /topics/applications-using-dockerfiles/
