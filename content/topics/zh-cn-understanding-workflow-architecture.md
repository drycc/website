+++
title = "架构"
description = "Drycc Workflow 使用面向服务的架构构建。"
+++

所有组件都作为一组容器镜像发布，可以部署到任何兼容的 Kubernetes 集群。

## 概述 {#overview}

![系统概述](/docs-assets/diagrams/Ecosystem_Basic.jpg)

操作员使用 [Helm][] 配置和安装 Workflow 组件，这些组件直接与底层 Kubernetes 集群对接。服务发现、容器可用性和网络都委托给 Kubernetes，而 Workflow 提供干净简单的开发者体验。

## 平台服务 {#platform-services}

![Workflow 概述](/docs-assets/diagrams/Workflow_Overview.jpg)

Drycc Workflow 为您的 Kubernetes 集群提供额外功能，包括：

* [源到镜像构建器][builder]，通过 Buildpacks 或 Dockerfiles 编译您的应用程序代码
* [简单 REST API][controller]，为 CLI 和任何外部集成提供支持
* 应用程序发布和回滚
* 对应用程序资源的身份验证和授权

## Kubernetes 原生 {#kubernetes-native}

所有平台组件和通过 Workflow 部署的应用程序都期望在现有的 Kubernetes 集群上运行。这意味着您可以愉快地在通过 Drycc Workflow 管理的应用程序旁边运行您的 Kubernetes 原生工作负载。

![Workflow 和 Kubernetes](/docs-assets/diagrams/Workflow_Detail.png)

## 应用程序布局和边缘路由 {#application-layout-and-edge-routing}

默认情况下，Workflow 为每个应用程序创建命名空间和服务，因此您可以通过标准 Kubernetes 机制轻松将您的应用程序连接到集群上的其他服务。

![应用程序配置](/docs-assets/diagrams/Application_Layout.png)

网关负责将 HTTP/S 流量路由到您的应用程序、使用平台证书提供 HTTPS，并将明文 HTTP 重定向到 HTTPS。它使用 Kubernetes Gateway API 和 Envoy Gateway 实现。

默认情况下，网关通过类型为 `LoadBalancer` 的 Service 暴露；根据您的配置，这将自动配置云负载均衡器。每个应用在自己的命名空间中拥有自己的 Gateway 和 Envoy 数据面。

Controller 会为可路由的应用、其域名和证书协调 Gateway、ListenerSet、Route 以及 cert-manager 资源。路由或证书的更改会在几秒钟内应用。

## 拓扑 {#topologies}

Drycc Workflow 不再为您的部署规定特定的拓扑或服务器计数。平台组件可以在单服务器配置以及多服务器生产集群上愉快运行。

[builder]: /topics/zh-cn-understanding-workflow-components/#builder
[components]: /topics/zh-cn-understanding-workflow-components/
[controller]: /topics/zh-cn-understanding-workflow-components/#controller
[helm]: https://github.com/kubernetes/helm
