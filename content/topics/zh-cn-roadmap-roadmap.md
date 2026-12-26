+++
title = "Drycc Workflow 路线图"
description = "Drycc 路线图由社区驱动并通过 GitHub 管理。"
+++

## Drycc Workflow 路线图 {#drycc-workflow-roadmap}

Drycc Workflow 路线图是一个社区文档，作为开放[规划过程](/topics/zh-cn-roadmap-planning-process/)的一部分创建。它描述平台跨版本的发展方向；当前工作通过 GitHub 里程碑跟踪，并在 [drycc/workflow GitHub Discussions](https://github.com/orgs/drycc/discussions) 中讨论。

## 已交付能力 {#delivered-capabilities}

平台目前提供：

* **工作空间和访问控制** — 应用属于工作空间，成员拥有 `admin`、`member` 和 `viewer` 角色，支持邀请和每个工作空间的应用数量限制。
* **应用交付** — 使用 Cloud Native Buildpacks 或 Dockerfiles 的 git push 构建、使用 `drycc pull` 部署容器镜像、发布、回滚、扩缩容，以及使用 `drycc run` 执行一次性命令。
* **Gateway API 网络** — 每个应用的 Gateway 和 Envoy 数据面、域名、Service、Route 以及 Gateway API TLS。
* **自动和上传 TLS** — 由 cert-manager 管理或通过 `drycc certs` 上传的平台和应用证书。
* **存储** — JuiceFS CSI 卷、NFS 和基于 S3 的对象存储卷。
* **Addon** — 通过 Crossplane addon 平台和 `provider-helm` 参考 provider 提供的托管后端服务。
* **可观测性** — VictoriaMetrics 和 Grafana 监控，以及 Quickwit/Fluent Bit 应用日志收集和搜索。
* **部署钩子** — 应用发布时的出站 HTTP 通知。

## 当前重点 {#current-focus}

正在进行的工作集中在 Crossplane addon 平台及其 provider、进一步的 TLS 和安全加固，以及平台升级和运维体验。请在 [drycc/workflow GitHub Discussions](https://github.com/orgs/drycc/discussions) 中提出和讨论路线图项目。
