+++
title = "配置注册表"
description = "Drycc Workflow 的 builder 和 controller 组件依赖注册表来存储应用程序容器镜像。"
+++

Drycc Workflow 默认附带 [registry][registry] 组件，它提供集群内容器注册表，由平台配置的 [object storage][storage] 支持。操作员可能出于性能或安全原因想要使用集群外注册表。

集群内注册表始终提供 HTTPS。它在首次安装时生成 CA 和服务证书，并将其保存在 `drycc-registry-tls` Secret 中；节点级代理 DaemonSet 在每个节点上向容器运行时暴露注册表。

## 配置集群外私有注册表 {#configuring-off-cluster-private-registry}

每个依赖注册表的组件使用两个输入进行配置：

1. 注册表位置，由 `registry.enabled` 选择（`true` 为集群内注册表，`false` 为集群外注册表）。
2. 访问凭据，由 chart 生成并存储在 Kubernetes Secret 中。

Drycc Workflow 支持使用长期用户名和密码（基本认证）的集群外注册表，例如 [Azure Container Registry][acr]、[Docker Hub][dockerhub]、[quay.io][quay] 或自托管容器注册表。

使用私有注册表时，容器镜像不再由 Drycc Workflow Controller 拉取，而是由 [Kubernetes][] 管理。这将提高安全性和整体速度，但是 `port` 信息不再能够被发现。相反，请在部署应用程序之前通过 `drycc config set PORT=<port>` 设置端口信息。

## 配置 {#configuration}

  1. 如果您尚未获取 values 文件，请使用 `helm show values oci://registry.drycc.dev/drycc/charts/workflow > values.yaml` 获取
  1. 在 values 文件中更新注册表设置：
     * 将 `registry.enabled` 设置为 `false` 以禁用集群内注册表。
     * 为构建流水线设置 `builder.registryHost`、`builder.registryUsername`、`builder.registryPassword` 和 `builder.registryOrganization`。
     * 设置 `controller.registryHost`、`controller.registryUsername` 和 `controller.registryPassword`，以便 Controller 为应用创建镜像拉取 Secret。
  1. 保存您的更改。

现在您可以使用所需的注册表运行 `helm upgrade --install drycc oci://registry.drycc.dev/drycc/charts/workflow --namespace drycc -f values.yaml`。

## 示例 {#examples}
在这里，我们展示了获取的 `values.yaml` 文件的相关部分在为特定集群外注册表配置后可能的样子：

### [Azure Container Registry](https://azure.microsoft.com/en-us/services/container-registry/) (ACR) {#azure-container-registry-acr}

按照 [docs](https://learn.microsoft.com/en-us/azure/container-registry/container-registry-get-started-azure-cli) 创建注册表后，例如 `myregistry`，其对应的登录服务器为 `myregistry.azurecr.io`，应提供以下值：

```
builder:
  registryHost: "myregistry.azurecr.io"
  registryUsername: "xxxx"
  registryPassword: "xxxx"
  registryOrganization: "xxxx"
controller:
  registryHost: "myregistry.azurecr.io"
  registryUsername: "xxxx"
  registryPassword: "xxxx"
registry:
  enabled: false
```

**注意：** 强制性组织字段（此处为 `xxxx`）将在 ACR 仓库中创建，如果它尚不存在。

### Quay.io {#quay-io}

```
builder:
  registryHost: "quay.io"
  registryUsername: "xxxx"
  registryPassword: "xxxx"
  registryOrganization: "xxxx"
controller:
  registryHost: "quay.io"
  registryUsername: "xxxx"
  registryPassword: "xxxx"
registry:
  enabled: false
```

[registry]: /topics/zh-cn-understanding-workflow-components/#registry
[storage]: /topics/zh-cn-understanding-workflow-components/#object-storage
[acr]: https://azure.microsoft.com/en-us/services/container-registry/
[dockerhub]: https://hub.docker.com/
[quay]: https://quay.io/
[Kubernetes]: https://kubernetes.io/
