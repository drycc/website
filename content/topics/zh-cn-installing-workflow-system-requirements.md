+++
title = "要求"
description = "运行 Drycc Workflow 所需的 Kubernetes、网关、证书、存储和资源要求。"
+++

## Kubernetes 版本 {#kubernetes-versions}

Drycc Workflow 需要 **Kubernetes v1.34 或更高版本**以及匹配的 `kubectl`。网关栈面向 Envoy Gateway v1.10，其兼容性基线是 Kubernetes 1.34。默认安装流程还通过 TiDB Operator v2 提供 JuiceFS 应用存储，TiDB Operator v2 要求 Kubernetes 1.30 或更高版本（1.34 的最低要求已满足）。

安装 Workflow chart 需要 Helm 4.0 或更高版本。

平台使用 Gateway API 的**标准通道**（v1.6 或更高版本，`gateway.networking.k8s.io/v1`），包括 `Gateway`、`HTTPRoute`、`GRPCRoute`、`TCPRoute`、`UDPRoute`、`TLSRoute` 和 `ListenerSet`。不需要实验通道。

## 组件要求 {#components-requirements}

### 网关 {#gateway}

Drycc 使用 [Envoy Gateway][envoy-gateway] 作为 Gateway API 实现。Workflow 安装程序会部署 Envoy Gateway 并创建名为 `eg` 的 `GatewayClass`，这也是默认的 `GATEWAY_CLASS`。也可以使用任何支持上述标准通道资源的 Gateway API 实现；安装时设置 `GATEWAY_CLASS` 和 `CONTROLLER_APP_GATEWAY_CLASS` 即可。

每个应用在应用命名空间中拥有自己的 Gateway 和 Envoy 数据面。443 端口提供 HTTPS；80 端口用于 ACME HTTP-01 挑战并重定向到 HTTPS。

### cert-manager {#cert-manager}

[cert-manager][cert-manager] 是所有安装配置的核心依赖。它根据 `global.certificateIssuer` 签发平台证书：

| 值 | 行为 |
|----|------|
| `selfSigned` | cert-manager 签发自签名证书。默认值；除非信任该 CA，否则浏览器会告警，CLI 需要使用 `--ca-cert` 或 `--insecure`。 |
| `acme` | cert-manager 通过 ACME 获取公共信任的证书。平台域名必须可通过 HTTP-01 验证访问。 |
| `external` | 运维人员在 Secret `drycc-tls` 中提供证书（`tls.crt` 必须包含叶子证书和中间证书）。chart 不渲染 Issuer 或 Certificate。 |

应用域名 TLS 遵循相同的签发模式。在 `acme` 和 `selfSigned` 模式下，Controller 会为每个应用创建 Issuer 和 Certificate；在 `external` 模式下，请使用 `drycc certs` 上传并附加证书。如果使用 cert-manager 外部账户绑定，请在[安装指南](/topics/zh-cn-quickstart-install-workflow/)所示的安装变量中设置 ACME EAB key ID 和 secret。

### 应用存储 {#application-storage}

应用 `csi` 卷使用 `juicefs` StorageClass，这是一个由对象存储支撑的 `ReadWriteMany` POSIX 文件系统。默认安装程序会创建 JuiceFS CSI 驱动、由 TiDB Operator v2 管理的 TiKV 元数据集群以及 StorageClass。平台要求节点暴露 `/dev/fuse`。

如果改用 NFS 或对象存储卷，对应驱动和支持 `ReadWriteMany` 的 StorageClass 必须已经存在。将 `controller.appStorageClass` 设置为 `drycc volumes` 应使用的 StorageClass。

### Addon {#addons}

应用 addon 使用基于 Crossplane 的 addon 平台。`drycc-addons/provider-helm` 是参考 provider：它发布一个包含 AddonClass 目录和各 addon 实例模板的 chart。Controller 为每个 addon 创建一个命名空间级复合资源，provider 的 Composition 负责提供后端服务并发布连接 Secret。

Workflow 主 chart 不会安装 Crossplane 或 addon provider。请单独安装 runtime、API 和 provider chart（以及所需的第三方 operator）；目录安装完成后，`drycc addons classes` 会列出可用的 addon 类。

## 存储要求 {#storage-requirements}

各种 Drycc Workflow 组件依赖对象存储，包括存储构建产物、容器镜像、日志数据和数据库备份。

Drycc Workflow 默认附带 [storage][storage] 组件（RustFS），提供集群内 S3 兼容存储。

Workflow 使用 S3 兼容的对象存储。设置说明请参阅[配置对象存储](/topics/zh-cn-installing-workflow-configuring-object-storage/)。

## 资源要求 {#resource-requirements}

部署 Drycc Workflow 时，请为机器提供充足的资源。Drycc 是一个高可用分布式系统，这意味着当主机因各种原因（故障、重启、自动扩缩容等）离开集群时，Drycc 组件和已部署的应用会迁移到集群中的健康主机上。因此，集群中的每台机器都应有充足的备用资源，以承受运行故障机器服务所需的额外负载。

Drycc Workflow 组件在整个集群中大约使用 2.5GB 内存，需要约 30GB 硬盘空间，这还不包括应用工作负载和 JuiceFS 元数据集群。由于一台机器在另一台故障时可能需要处理额外负载，每台机器的最低要求为：

* 至少 4GB RAM（越多越好）
* 至少 40GB 硬盘空间

TiKV 元数据要求 SSD 级持久化。在少于三个 Ready 节点的集群中，JuiceFS 元数据集群以单副本运行，不提供可用性保障；生产环境请使用三个或更多节点。

这些估算仅适用于 Drycc Workflow 和 Kubernetes。请确保为应用负载留出足够的备用容量。

运行配置较低的机器可能会导致系统负载增加，并已知会导致组件故障和不稳定。

[envoy-gateway]: https://gateway.envoyproxy.io/
[cert-manager]: https://cert-manager.io/
[storage]: /topics/zh-cn-understanding-workflow-components/#object-storage
