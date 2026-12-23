---
title: 安装 Drycc Workflow
linkTitle: 安装 Workflow
description: 本文档面向那些已经配置了 Kubernetes 集群并想要安装 Drycc Workflow 的人。
weight: 2
---

如果需要有关 Kubernetes 和 Drycc Workflow 入门的帮助，请遵循[快速入门指南](../quickstart/overview.md)以获取帮助。

## 先决条件

1. 验证 [Kubernetes 系统要求](system-requirements.md)。
2. 安装 [Helm 4.0 或更高版本和 Drycc Workflow CLI](../quickstart/install-cli-tools.md)。
3. 安装 Gateway API 实现（默认为 Envoy Gateway）、cert-manager 和 `eg` GatewayClass。[网关指南](gateway.md)同时介绍脚本安装和手动安装方式。

## 检查您的设置

检查 `helm` 可用并支持 OCI 仓库（Helm 4.0 或更高版本）：

```
$ helm version
version.BuildInfo{Version:"v4.0.0", ...}
```

## 选择您的部署策略

Drycc Workflow 包含运行所需的一切。然而，这些默认设置旨在简单而不是生产就绪。Workflow 的生产和暂存部署至少应该使用集群外存储，Workflow 组件使用它来存储和备份关键数据。如果操作员需要完全重新安装 Workflow，所需组件可以从集群外存储恢复。更多信息请参阅[配置对象存储](configuring-object-storage.md)。

更严格的安装可以使用外部服务：

* [Postgres](configuring-postgres.md) — 例如 AWS RDS。
* [Registry](configuring-registry.md) — 例如 Quay.io、Docker Hub 或自托管注册表。
* Valkey — 例如 AWS ElastiCache 或其他 Redis 兼容服务；设置 `valkey.enabled=false` 以及各组件的 `valkeyUrl`。
* [Grafana](../managing-workflow/platform-monitoring.md#off-cluster-grafana)。

### 网关和证书

Workflow 需要 Gateway API 实现和 cert-manager。平台的所有端点都提供 HTTPS；`global.certificateIssuer` 选择 `selfSigned`、`acme` 或 `external` 签发方式。参见[安装网关](gateway.md)和[系统要求](system-requirements.md#cert-manager)。

## 安装 Drycc Workflow

Workflow 安装程序会一次性部署 Kubernetes、网关、cert-manager、平台和 JuiceFS：

```
$ export PLATFORM_DOMAIN=drycc.example.com
$ export DRYCC_ADMIN_USERNAME=admin
$ export DRYCC_ADMIN_PASSWORD='<strong-password>'
$ export CERTIFICATE_ISSUER=selfSigned
$ curl -sfL https://www.drycc.cc/install.sh | bash -
```

`PLATFORM_DOMAIN`、`DRYCC_ADMIN_USERNAME` 和 `DRYCC_ADMIN_PASSWORD` 是必需的。还可以设置 `DRYCC_ADMIN_EMAIL` 指定管理员账户邮箱。

如果要在现有集群中使用 Helm 安装：

```
$ kubectl create namespace drycc
$ helm upgrade --install drycc oci://registry.drycc.cc/drycc/charts/workflow \
    --namespace drycc \
    --set global.platformDomain=drycc.example.com \
    --set global.certificateIssuer=selfSigned \
    --set gateway.gatewayClass=eg \
    --set controller.appGatewayClass=eg \
    --set passport.adminUsername=admin \
    --set passport.adminPassword='<strong-password>'
```

如果要从其他仓库拉取镜像，请为每个组件设置 `imageRegistry`，例如 `--set builder.imageRegistry=quay.io --set controller.imageRegistry=quay.io`，或使用安装程序的 `DRYCC_REGISTRY` 变量。完整值列表见 Workflow chart 的 [values.yaml][values]。

> 应用 addon 由独立的基于 Crossplane 的 addon 平台（`drycc-addons/provider-helm`）提供。Workflow 主 chart 不会安装 addon 栈；在使用 `drycc addons` 之前，请单独安装其目录和所需 operator。

Helm 将在 `drycc` 命名空间中安装各种 Kubernetes 资源。等待 Pod 准备就绪：

```
$ kubectl --namespace=drycc get pods
```

如果希望 `kubectl` 在 Pod 状态变化时自动更新，请运行（按 Ctrl-C 停止监视）：

```
$ kubectl --namespace=drycc get pods -w
```

根据 Workflow 组件的初始化顺序，一些 Pod 可能会重启。这在安装期间很常见：如果组件的依赖项尚不可用，该组件会退出，Kubernetes 会自动重启它。

当所有 Pod 都处于 `READY` 状态后，Drycc Workflow 即运行正常。

更多安装参数请参阅 Workflow chart 的 [values.yaml][values]。

安装 Workflow 后，[注册用户并部署应用](../quickstart/deploy-an-app.md)。

## 配置 DNS

用户需要为平台域名设置通配符主机名，将 `*.$host` 指向网关地址：

```
$ kubectl -n drycc get gateway drycc-gateway
NAME            CLASS   ADDRESS         PROGRAMMED   AGE
drycc-gateway   eg      203.0.113.10    True         5m
```

对于 `drycc.example.com`，创建以下记录：

| 名称 | 类型 | 值 |
|------|------|-----|
| `*.example.com` | A | `203.0.113.10` |

当所有 Pod 都处于 `READY` 状态并且 `*.$host` 解析到网关地址后，Workflow 即可访问。

如果 Kubernetes 集群没有公网负载均衡器，请参阅[配置 DNS](../managing-workflow/configuring-dns.md)中的节点 IP 和 `ip.drycc.cc` 方案。

[values]: https://github.com/drycc/workflow/blob/main/charts/workflow/values.yaml
