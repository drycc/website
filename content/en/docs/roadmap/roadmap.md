---
title: Drycc Workflow Roadmap
linkTitle: Roadmap
description: Drycc roadmap is community driven and managed through GitHub.
weight: 2
---

## Drycc Workflow Roadmap

The Drycc Workflow Roadmap is a community document created as part of the open
[Planning Process](planning-process.md). It describes the direction of the platform
across releases; active work is tracked in GitHub milestones and discussed in
[drycc/workflow GitHub Discussions](https://github.com/orgs/drycc/discussions).

## Delivered Capabilities

The platform currently provides:

* **Workspaces and access control** — applications belong to workspaces with
  `admin`, `member`, and `viewer` roles, invitations, and per-workspace app limits.
* **Application delivery** — git push builds with Cloud Native Buildpacks or
  Dockerfiles, container image deploys with `drycc pull`, releases, rollback,
  scaling, and one-off commands with `drycc run`.
* **Gateway API networking** — per-application Gateways and Envoy data planes,
  domains, Services, Routes, and Gateway API TLS.
* **Automatic and uploaded TLS** — platform and application certificates managed
  by cert-manager or uploaded with `drycc certs`.
* **Storage** — JuiceFS CSI volumes, NFS, and S3-backed object storage volumes.
* **Addons** — managed backing services through the Crossplane addon platform and
  the `provider-helm` reference provider.
* **Observability** — VictoriaMetrics and Grafana monitoring, and Quickwit/Fluent Bit
  application log collection and search.
* **Deploy hooks** — outbound HTTP notifications for application releases.

## Current Focus

Ongoing work focuses on the Crossplane addon platform and its providers, further
TLS and security hardening, and platform upgrade and operational experience.
Propose and discuss roadmap items in
[drycc/workflow GitHub Discussions](https://github.com/orgs/drycc/discussions).
