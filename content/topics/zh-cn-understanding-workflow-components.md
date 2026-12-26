+++
title = "组件"
description = "Workflow 由许多小型、独立的服务的组合而成，创建了一个分布式 CaaS。"
+++

所有 Workflow 组件都作为服务（以及相关控制器）部署在您的 Kubernetes 集群中。如果您感兴趣，我们提供了更详细的 [Workflow 架构][architecture] 说明。

Workflow 的所有组件都是以可组合性为理念构建的。如果您需要为您的特定部署定制其中一个组件，或者在您自己的项目中需要该功能，我们邀请您尝试使用！

## Controller {#controller}

**项目位置：** [drycc/controller](https://github.com/drycc/controller)

controller 组件是一个 HTTP API 服务器，作为 `drycc` CLI 的端点。controller 提供所有平台功能以及与您的 Kubernetes 集群的接口。controller 将其所有数据持久化到数据库组件。

## Passport {#passport}

**项目位置：** [drycc/passport](https://github.com/drycc/passport)

passport 组件公开一个 Web API 并提供 OAuth2 身份验证。

## Database {#database}

**项目位置：** [drycc/database](https://github.com/drycc/database)

database 组件是一个托管的 [PostgreSQL][] 集群，保存平台的大部分状态。它由 Patroni 管理复制，并通过 [WAL-G][] 将备份和 WAL 文件推送到对象存储。当数据库重新启动或恢复时，备份从对象存储中获取并重放，因此不会丢失数据。

## Builder {#builder}

**项目位置：** [drycc/builder](https://github.com/drycc/builder)

builder 组件负责通过 [Git][] 接受代码推送并管理您的 [Application][] 的构建过程。构建过程是：

1. 通过 SSH 接收传入的 `git push` 请求
2. 通过 SSH 密钥指纹验证用户
3. 授权用户访问推送代码到应用程序
4. 启动应用程序构建阶段（见下文）
5. 通过 Controller 触发新的 [Release][]

Builder 目前支持基于 buildpack 和 Dockerfile 的构建。

**项目位置：** [drycc/imagebuilder](https://github.com/drycc/imagebuilder)

对于基于 Buildpack 的部署，builder 组件将在 `drycc` 命名空间中启动一个一次性 Job。此作业运行 `imagebuilder` 组件，该组件处理默认和自定义 buildpacks（由 `project.toml` 声明）。完成的镜像推送到集群上的托管容器注册表。有关 buildpacks 的更多信息，请参阅 [使用 buildpacks][using-buildpacks]。

与基于 buildpack 的构建不同，对于根目录中包含 `Dockerfile` 的应用程序，它会根据该 Dockerfile 构建容器镜像。有关更多信息，请参阅 [使用 Dockerfiles][using-dockerfiles]。

## Filer {#filer}

**项目位置：** [drycc/filer](https://github.com/drycc/filer)

filer 组件通过 `rclone serve` 提供卷文件服务，并增加存活 ping，使服务 Pod 在会话结束后退出。它支撑 `drycc volumes serve` 提供的 WebDAV 文件访问。

## Gateway {#gateway}

**项目位置：** [drycc/gateway](https://github.com/drycc/gateway)

gateway 组件渲染平台的 Kubernetes Gateway API 资源：`Gateway/drycc-gateway`、包含各组件主机名的 `ListenerSet`、HTTPS 监听器、HTTP 到 HTTPS 重定向路由，以及平台证书的 cert-manager Certificate。数据面由 Envoy Gateway 提供，每个 Gateway 运行一个 Envoy 代理，包括每个应用命名空间中用于应用流量的代理。

gateway chart 本身不运行 Pod。它附加到 `gateway.gatewayClass` 选择的 `GatewayClass`（默认为 `eg`），443 端口提供流量服务，80 端口用于 ACME 挑战和重定向。

## Object Storage {#object-storage}

**项目位置：** [drycc/storage](https://github.com/drycc/storage)

所有需要持久化数据的 Workflow 组件都会将它们发送到为集群配置的对象存储。例如，数据库发送其 WAL 文件，注册表存储容器镜像，Quickwit 存储日志数据。

Workflow 支持集群内或集群外存储。对于生产部署，我们强烈推荐您配置 [集群外对象存储][configure-objectstorage]。

为了便于实验、开发和测试环境，默认的 Workflow 图表通过 [storage](https://github.com/drycc/storage) 组件（RustFS）提供集群内 S3 兼容存储。

如果您也对使用 Kubernetes 持久卷感到满意，您可以配置存储以使用您的环境中可用的持久存储。

## Registry {#registry}

**项目位置：** [drycc/registry](https://github.com/drycc/registry)

registry 组件是一个托管的容器注册表，保存 builder 和 imagebuilder 组件构建的应用程序镜像。Registry 将镜像持久化到为集群配置的对象存储。集群内 registry 始终提供 HTTPS；其生成的 CA 和服务证书保存在 `drycc-registry-tls` Secret 中，节点级代理 DaemonSet 在每个节点上向容器运行时暴露 registry。

## Quickwit {#quickwit}

**项目位置：** [drycc/quickwit](https://github.com/drycc/quickwit)

Quickwit 是第一个直接在云存储上执行复杂搜索和分析查询的引擎，具有亚秒级延迟。由 Rust 和其解耦的计算和存储架构提供支持，它被设计为资源高效、易于操作，并可扩展到 PB 级数据。

Quickwit 非常适合日志管理、分布式跟踪，以及通常不可变的数据，如对话数据（电子邮件、文本、消息平台）和基于事件的分析。

## Fluentbit {#fluentbit}

**项目位置：** [drycc/fluentbit](https://github.com/drycc/fluentbit)

Fluent Bit 是一个快速且轻量级的遥测代理，用于 Linux、macOS、Windows 和 BSD 系列操作系统的日志、指标和跟踪。Fluent Bit 以强大的性能为重点而构建，允许从不同来源收集和处理遥测数据而无复杂性。

## Addon {#addons}

**项目位置：** [drycc-addons/provider-helm](https://github.com/drycc-addons/provider-helm)

addon 是托管的支撑服务。addon 平台使用 Crossplane 和每个 provider 的 chart（例如 `provider-helm`）：Controller 为每个 addon 实例创建一个命名空间级复合资源，provider 的 Composition 负责提供后端服务并发布连接 Secret。用户通过 `drycc addons` 查看目录并管理实例。

## Victoriametrics {#victoriametrics}

**项目位置：** [drycc/victoriametrics](https://github.com/drycc/victoriametrics)

VictoriaMetrics 是一个与 Prometheus 查询和摄取生态兼容的时间序列数据库和监控系统。它将指标作为带可选标签的时间序列存储，平台同时部署 vmagent、vminsert、vmselect、vmstorage、node-exporter、kube-state-metrics 以及 Grafana 仪表板。

## 另请参阅 {#see-also}

* [Workflow 概念][concepts]
* [Workflow 架构][architecture]

[Application]: /topics/zh-cn-reference-guide-terms/#application
[Config]: /topics/zh-cn-reference-guide-terms/#config
[Git]: http://git-scm.com/
[PostgreSQL]: http://www.postgresql.org/
[WAL-G]: https://github.com/wal-g/wal-g
[architecture]: /topics/zh-cn-understanding-workflow-architecture/
[concepts]: /topics/zh-cn-understanding-workflow-concepts/
[configure-objectstorage]: /topics/zh-cn-installing-workflow-configuring-object-storage/
[release]: /topics/zh-cn-reference-guide-terms/#release
[using-buildpacks]: /topics/zh-cn-applications-using-buildpacks/
[using-dockerfiles]: /topics/zh-cn-applications-using-dockerfiles/
