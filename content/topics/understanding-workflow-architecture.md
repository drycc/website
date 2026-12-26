+++
title = "Architecture"
description = "Drycc Workflow is built using a service oriented architecture."
+++

All components are published as a set of container images which can be deployed to any
compliant Kubernetes cluster.

## Overview

![System Overview](/docs-assets/diagrams/Ecosystem_Basic.jpg)

Operators use [Helm][] to configure and install the Workflow components which
interface directly with the underlying Kubernetes cluster. Service discovery,
container availability and networking are all delegated to Kubernetes, while
Workflow provides a clean and simple developer experience.

## Platform Services

![Workflow Overview](/docs-assets/diagrams/Workflow_Overview.jpg)

Drycc Workflow provides additional functionality to your Kubernetes cluster, including:

* [Source to Image Builder][builder] which compiles your Application code via Buildpacks or Dockerfiles
* [Simple REST API][controller] which powers the CLI and any external integrations
* Application release and rollback
* Authentication and Authorization to Application resources

## Kubernetes-Native

All platform components and applications deployed via Workflow expect to be
running on an existing Kubernetes cluster. This means that you can happily run
your Kubernetes-native workloads next to applications that are managed through
Drycc Workflow.

![Workflow and Kubernetes](/docs-assets/diagrams/Workflow_Detail.png)

## Application Layout and Edge Routing

By default Workflow creates per-application Namespaces and Services so you can
easily connect your applications to other on-cluster services through standard
Kubernetes mechanisms.

![Application Configuration](/docs-assets/diagrams/Application_Layout.png)

The gateway is responsible for routing HTTP/S traffic to your Applications, for
serving HTTPS with the platform certificate, and for redirecting plaintext HTTP
to HTTPS. It is implemented with the Kubernetes Gateway API and Envoy Gateway.

By default, the gateway is exposed by a Service of type `LoadBalancer`; depending
on your configuration, this provisions a cloud load balancer automatically. Each
application has its own Gateway and Envoy data plane in its namespace.

The Controller reconciles Gateway, ListenerSet, Route, and cert-manager resources
for routable Applications, their domains, and their certificates. Changes to
routing or certificates are applied within seconds.

## Topologies

Drycc Workflow no longer dictates a specific topology or server count for your
deployment. The platform components will happily run on single-server
configurations as well as multi-server production clusters.

[builder]: /topics/understanding-workflow-components/#builder
[components]: /topics/understanding-workflow-components/
[controller]: /topics/understanding-workflow-components/#controller
[helm]: https://github.com/kubernetes/helm
