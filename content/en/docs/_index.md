---
title: Docs
linkTitle: Docs
menu: { main: { weight: 10 } }
weight: 20
outputs: ['HTML', 'PRINT', 'RSS']
cascade:
  - _target:
      kind: section
    outputs: ['HTML', 'PRINT', 'RSS']
---

{{% pageinfo %}}
An Open, Unified, Lightweight, Simpler Containers as a Service (CaaS).
{{% /pageinfo %}}

## Welcome to Drycc

Drycc Workflow is an open source container cloud platform.

We also call it Container as a Service (CaaS) that adds a developer-friendly
layer to any Kubernetes cluster, making it easy to deploy and manage
applications.

Drycc Workflow includes capabilities for building and deploying from source via
`git push`, simple application configuration, creating and rolling back
releases, managing domain names and SSL certificates, providing seamless edge
routing, aggregating logs, and sharing applications with teams. All of this is
exposed through a simple REST API and command line interface.

## Getting Started

To get started with Workflow, follow our [Quick Start](quickstart/overview.md)
guide.

Take a deep dive into Drycc Workflow in our
[Concepts](understanding-workflow/concepts.md),
[Architecture](understanding-workflow/architecture.md), and
[Components](understanding-workflow/components.md) sections.

Feel like contributing some code or want to get started as a maintainer? Pick an
issue tagged as an
[easy fix](https://github.com/pulls?utf8=%E2%9C%93&q=user%3Adrycc+label%3A%22easy+fix%22+is%3Aopen)
or
[help wanted](https://github.com/pulls?utf8=%E2%9C%93&q=user%3Adrycc+label%3A%22help+wanted%22+is%3Aopen)
and start contributing!
