---
title: Terms
linkTitle: Terms
description: Definitions of the core objects and concepts used throughout Drycc Workflow.
weight: 2
---

## Application

An Application is the unit you deploy and manage on Drycc. It has a name, belongs to exactly one [workspace](#workspace), runs in its own Kubernetes namespace, and owns builds, releases, configuration, domains, certificates, volumes, addons, services, gateways, and routes.

## Build

A Build is a container image produced from application code or an imported image. A `git push` build runs through the Builder and Imagebuilder; `drycc pull` imports an existing image. Each build is associated with a release when it is deployed.

## Release

A Release is the immutable combination of a [build](#build) and the application [configuration](#config) at a point in time. Releases are numbered monotonically (`v1`, `v2`, ...). Deploying configuration changes, rolling back, and scaling create new releases.

## Config

Config is the set of application settings that are not part of the source code: environment variables, resource limits, health checks, tags, timeouts, lifecycle hooks, and autoscale rules. Config changes are versioned through releases.

## Container

A Container is a running instance of a process type, implemented as a Kubernetes container inside a pod. Containers are stateless by default; use [volumes](#volume) or [addons](#addon) for state.

## Process Type

A Process Type is a named command from the application's `Procfile`, such as `web` or `worker`. Each process type is deployed as its own Kubernetes Deployment and can be scaled independently.

## Service

A Service is a Kubernetes Service that selects pods by process type and gives them a stable in-cluster DNS name. Its name is used by Route `backend_refs`; see [Managing App Gateway](../applications/managing-app-gateway.md).

## Gateway

A Gateway is a Kubernetes Gateway API resource that defines how traffic enters the cluster. Each application has a Gateway in its namespace, backed by an Envoy data plane. The platform also has a Gateway for its own component hostnames.

## Route

A Route is a Gateway API route (`HTTPRoute`, `GRPCRoute`, `TCPRoute`, `UDPRoute`, or `TLSRoute`) that attaches to a Gateway and forwards matching traffic to Service backends.

## Addon

An Addon is a managed backing service, such as a database, cache, or message queue, provisioned for an application from an addon class through the Crossplane addon platform and a provider such as `provider-helm`. See [Managing App Addons](../applications/managing-app-resources.md).

## Volume

A Volume is persistent storage mounted into one or more process types. Drycc supports CSI (JuiceFS), NFS, and object storage volumes. See [Managing App Volumes](../applications/managing-app-volumes.md).

## Workspace

A Workspace groups applications and collaborators and is the unit of access control. Members have the `admin`, `member`, or `viewer` role. See [Workspaces and Access](../users/workspaces.md).

## Domain

A Domain is a hostname that routes to an application process type. Applications do not get a default domain automatically; add hostnames with `drycc domains add <hostname> --ptype web` and serve them with uploaded or automatically issued certificates.

## Certificate

A Certificate is a TLS certificate uploaded with `drycc certs` or issued automatically by cert-manager. Certificates are attached to domains and served by the application's Gateway.