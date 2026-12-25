---
title: 文档
linkTitle: 文档
menu: { main: { weight: 10 } }
weight: 20
outputs: ['HTML', 'PRINT', 'RSS']
cascade:
  - _target:
      kind: section
    outputs: ['HTML', 'PRINT', 'RSS']
---

{{% pageinfo %}}
一个开放、统一、轻量级、更简单的容器即服务 (CaaS)。
{{% /pageinfo %}}

## 欢迎使用 Drycc

Drycc Workflow 是一个开源容器云平台。

通常我们也称之为容器即服务 (CaaS)，它为任何 Kubernetes 集群添加了一个开发者友好的层，使部署和管理应用程序变得更加容易。

Drycc Workflow 包括通过 `git push`
从源代码构建和部署的能力、简单的应用程序配置、创建和回滚发布、管理域名和 SSL 证书、提供无缝边缘路由、聚合日志以及与团队共享应用程序。所有这些功能都通过简单的 REST
API 和命令行界面提供。

## 开始使用

要开始使用 Workflow，请遵循我们的 [快速开始](quickstart/overview.md) 指南。

在我们的
[概念](understanding-workflow/concepts.md)、[架构](understanding-workflow/architecture.md)
和 [组件](understanding-workflow/components.md) 部分深入了解 Drycc Workflow。

想要贡献一些代码或想成为维护者？选择一个标记为
[简单修复](https://github.com/pulls?utf8=%E2%9C%93&q=user%3Adrycc+label%3A%22easy+fix%22+is%3Aopen)
或
[需要帮助](https://github.com/pulls?utf8=%E2%9C%93&q=user%3Adrycc+label%3A%22help+wanted%22+is%3Aopen)
的问题并开始贡献！
