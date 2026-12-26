+++
title = "安装 Workflow"
description = "在纯主机上安装 Workflow，它可以是云服务器、裸机服务器、虚拟机，甚至您的笔记本电脑。"
+++

如果您有一个纯主机，它可以是云服务器、裸机服务器、虚拟机，甚至您的笔记本电脑。那么本章非常适合您。

## 操作系统 {#operating-systems}

Drycc 预计可以在大多数现代 Linux 系统上运行。一些操作系统有特定要求：

* (Red Hat/CentOS) Enterprise Linux，它们通常使用 RPM 包管理。
* Ubuntu (Desktop/Server/Cloud) Linux，一个非常流行的发行版。
* Debian GNU Linux，一个非常纯净的开源软件发行版。

如果您想添加更多 Linux 发行版支持，请在 GitHub 上提交 issue 或直接提交 PR。

安装程序面向 Kubernetes 1.34 或更高版本，并会安装满足该要求的当前 k3s 版本。如果要安装到现有集群，请先验证[系统要求](/topics/zh-cn-installing-workflow-system-requirements/)。

## 系统软件 {#system-software}

在安装 drycc workflow 之前，需要安装一些基本软件。

### OS 配置 {#os-configuration}

K8s 需要大量端口。如果您不确定它们是什么，请关闭本地防火墙或打开这些端口。
同时，因为 k8s 需要系统时间，您需要确保系统时间正确。

### 安装 NFSv4 客户端 {#installing-nfsv4-client}

安装 NFSv4 客户端的命令因 Linux 发行版而异。

对于 Debian 和 Ubuntu，使用此命令：

```
$ apt-get install nfs-common
```

对于 RHEL、CentOS 和 EKS 与 AmazonLinux2 镜像的 EKS Kubernetes Worker AMI，使用此命令：

```
$ yum install nfs-utils
```

### 安装 curl {#installing-curl}

对于 Debian 和 Ubuntu，使用此命令：

```
$ apt-get install curl
```

对于 RHEL、CentOS 和 EKS 与 AmazonLinux2 镜像的 EKS Kubernetes Worker AMI，使用此命令：

```
$ yum install curl
```

### 安装 zstd {#installing-zstd}

对于 Debian 和 Ubuntu，使用此命令：

```
$ apt-get install zstd
```

对于 RHEL、CentOS 和 EKS 与 AmazonLinux2 镜像的 EKS Kubernetes Worker AMI，使用此命令：

```
$ yum install zstd
```

### 安装 open-iscsi {#installing-open-iscsi}

对于 Debian 和 Ubuntu，使用此命令：

```
$ apt-get install open-iscsi
```

对于 RHEL、CentOS 和 EKS 与 AmazonLinux2 镜像的 EKS Kubernetes Worker AMI，使用此命令：

```
$ yum install iscsi-initiator-utils
```

## 硬件 {#hardware}

硬件要求基于您的部署规模而扩展。最低推荐在这里概述。

* RAM：1G 最低（我们推荐至少 2GB）
* CPU：1 最低

此配置仅包含满足操作的最低要求。

## 磁盘 {#disk}

Drycc 性能取决于数据库的性能。为了确保最佳速度，我们推荐尽可能使用 SSD。磁盘性能在利用 SD 卡或 eMMC 的 ARM 设备上会有所不同。

## 域名 {#domain-name}

Drycc 需要一个完全由您控制的根域名，并将此域名指向要安装的服务器。
假设有一个通配符域名指向当前安装 drycc 的服务器，即名称 `*.dryccdomain.com`。
我们需要在安装前设置 `PLATFORM_DOMAIN` 环境变量。

```
$ export PLATFORM_DOMAIN=dryccdomain.com
```

## 安装 {#install}

平台始终提供 HTTPS。默认的 `CERTIFICATE_ISSUER=selfSigned` 适用于内网或私网 IP 域名：浏览器会显示证书警告，CLI 登录应通过 `--ca-cert` 信任平台 CA（推荐），或使用 `--insecure`。在公网域名上请设置 `CERTIFICATE_ISSUER=acme`，由 cert-manager 通过 ACME 申请公共信任的证书。

```
$ export CERTIFICATE_ISSUER=acme
```

使用传统 CA（例如 GeoTrust、DigiCert）签发的证书时，设置 `CERTIFICATE_ISSUER=external`，并在安装前创建平台 Secret：

```
$ kubectl create namespace drycc --dry-run=client -o yaml | kubectl apply -f -
$ kubectl -n drycc create secret tls drycc-tls \
    --cert=fullchain.crt --key=private.key
```

`fullchain.crt` 必须包含叶子证书和中间证书。此时 chart 不再渲染 Issuer 或 Certificate。续期时替换该 Secret，并重启 Controller、Builder、Grafana 的 Pod，让它们的 CA bundle 重新生成。

然后您可以使用 https://drycc.dev/install.sh 上的安装脚本在基于 systemd 和 openrc 的系统上将 drycc 安装为服务。`PLATFORM_DOMAIN`、`DRYCC_ADMIN_USERNAME` 和 `DRYCC_ADMIN_PASSWORD` 是必需的。

```
$ export PLATFORM_DOMAIN=dryccdomain.com
$ export DRYCC_ADMIN_USERNAME=admin
$ export DRYCC_ADMIN_PASSWORD='<strong-password>'
$ export CERTIFICATE_ISSUER=selfSigned
$ curl -sfL https://drycc.dev/install.sh | bash -
```

安装完成后，在工作站上登录。使用默认自签名证书时，请使用 `--ca-cert` 信任平台 CA（推荐），或使用 `--insecure` 跳过校验；使用 ACME 或公共信任的 external 证书时不需要这两个参数。

{% raw %}
```
# 自签名：信任平台证书（推荐）
$ kubectl -n drycc get secret drycc-tls \
    -o go-template='{{index .data "tls.crt" | base64decode}}' > drycc-ca.crt
$ drycc login https://drycc.<your-domain> --ca-cert drycc-ca.crt

# 自签名：或跳过校验
$ drycc login https://drycc.<your-domain> --insecure

# ACME 或公共信任的外部证书
$ drycc login https://drycc.<your-domain>
```
{% endraw %}

安装程序默认使用 `testing` 通道。要安装稳定通道，请设置 `CHANNEL=stable`：

```
$ export CHANNEL=stable
$ curl -sfL https://drycc.dev/install.sh | bash -
```

如需通过镜像直接运行当前 main 分支的安装脚本，请使用：

```
$ curl -sfL https://mirrors.drycc.dev/drycc/workflow/raw/refs/heads/main/install.sh | bash -
```

<aside class="docs-index-note" role="alert">

**注意**

如果您在中国，需要使用镜像加速。它会将 GitHub release、Helm、k3s 以及上游基础设施 chart（Cilium、MetalLB、Envoy Gateway、cert-manager）路由到 Drycc 镜像：

```
$ curl -sfL https://drycc.dev/install.sh | INSTALL_DRYCC_MIRROR=cn bash -
```

</aside>

### 安装节点 {#install-node}

节点可以是简单的代理或服务器；服务器具有代理的功能。多个服务器具有高可用性，但服务器数量最多不应超过 7 个。代理数量没有限制。

* 首先，检查主节点的集群令牌。

```
$ cat /var/lib/rancher/k3s/server/node-token
K1078e7213ca32bdaabb44536f14b9ce7926bb201f41c3f3edd39975c16ff4901ea::server:33bde27f-ac49-4483-b6ac-f4eec2c6dbfa
```

我们假设集群主节点的 IP 地址是 `192.168.6.240`。

* 然后，设置环境变量：

```
$ export K3S_URL=https://192.168.6.240:6443
$ export K3S_TOKEN="K1078e7213ca32bdaabb44536f14b9ce7926bb201f41c3f3edd39975c16ff4901ea::server:33bde27f-ac49-4483-b6ac-f4eec2c6dbfa"
```

<aside class="docs-index-note" role="alert">

**注意**

如果您在中国，需要使用镜像加速：

```
$ export INSTALL_DRYCC_MIRROR=cn
```

</aside>

* 以服务器身份加入集群：

```
$ curl -sfL https://drycc.dev/install.sh | bash -s - install_k3s_server
```

* 以代理身份加入集群：

```
$ curl -sfL https://drycc.dev/install.sh | bash -s - install_k3s_agent
```

### 安装选项 {#install-options}

使用此方法安装 drycc 时，可以使用以下环境变量来配置安装：

环境变量                                      | 描述
----------------------------------------------------------|---------------------------------------------------------------------------------------------
PLATFORM_DOMAIN                                           | 必需项，指定 drycc 的域名
DRYCC_ADMIN_USERNAME                                      | 必需项，指定 drycc 的管理员用户名
DRYCC_ADMIN_PASSWORD                                      | 必需项，指定 drycc 的管理员密码
DRYCC_ADMIN_EMAIL                                         | 可选的管理员邮箱地址
CERTIFICATE_ISSUER                                        | 平台证书签发方式：`selfSigned`（默认，适用于内网）、`acme`（适用于公网域名）或 `external`（使用 Secret `drycc-tls` 中的操作者证书）
CHANNEL                                                   | 安装通道。默认为 `testing`；设置为 `stable` 以安装稳定版本
DRYCC_REGISTRY                                            | 覆盖容器镜像注册表。默认为 `registry.drycc.dev`
GATEWAY_CLASS                                             | 为安装的网关资源指定 GatewayClass。默认为 `eg`（Envoy Gateway）
ENVOY_GATEWAY_VERSION                                     | Envoy Gateway chart 版本。默认为 `v1.10.0`
CILIUM_VERSION                                            | Cilium chart 版本。默认为 `1.20.6`
METALLB_VERSION                                           | MetalLB chart 版本。默认为 `0.16.2`
CERT_MANAGER_VERSION                                      | cert-manager chart 版本。默认为 `v1.22.0`
CONTAINERD_RUNTIMES                                      | 要安装的 containerd 运行时列表，用逗号分隔，例如 `runc,crun,kata`。默认为 `runc`
KUBERNETES_SERVICE_HOST                                   | 设置为 kube-apiserver 前面的负载均衡器的 HOST
KUBERNETES_SERVICE_PORT                                   | 设置为 kube-apiserver 前面的负载均衡器的 PORT
METALLB_CONFIG_FILE                                       | metallb 配置文件路径，默认使用 layer 2 网络
JUICEFS_CONFIG_FILE                                       | 自定义 JuiceFS manifest 文件路径（元数据集群、JuiceFS Secret、StorageClass）；未设置时，安装器会生成由平台 RustFS 对象存储支撑的默认 manifest
JUICEFS_BUCKET                                            | 承载 JuiceFS 文件内容的 RustFS 桶名称。默认为 `juicefs`
INSTALL_DRYCC_MIRROR                                      | 指定加速镜像位置。目前仅支持 `cn`
BUILDER_REPLICAS                                          | 要部署的构建器副本数
CONTROLLER_API_REPLICAS                                   | 要部署的控制器 API 副本数
CONTROLLER_CELERY_REPLICAS                                | 要部署的控制器 celery 副本数
CONTROLLER_METRIC_REPLICAS                                | 要部署的控制器指标副本数
CONTROLLER_MUTATE_REPLICAS                                | 要部署的控制器变异副本数
CONTROLLER_APP_RUNTIME_CLASS                              | RuntimeClass 用于选择容器运行时配置
CONTROLLER_APP_GATEWAY_CLASS                              | 由 `drycc gateways` 分配的 GatewayClass；默认使用默认 GatewayClass
CONTROLLER_APP_STORAGE_CLASS                              | 由 `drycc volumes` 分配的 StorageClass；默认使用默认 StorageClass
VALKEY_USERNAME                                           | 客户端和复制使用的 Valkey ACL 用户名。默认为 `default`
VALKEY_PERSISTENCE_SIZE                                   | 分配给 `valkey` 的持久化空间大小，默认是 `5Gi`
VALKEY_PERSISTENCE_STORAGE_CLASS                          | `valkey` 的 StorageClass；默认使用默认 StorageClass
STORAGE_PERSISTENCE_SIZE                                  | 分配给 `storage` 的持久化空间大小，默认是 `5Gi`
STORAGE_PERSISTENCE_STORAGE_CLASS                         | `storage` 的 StorageClass；默认使用默认 StorageClass
MONITOR_GRAFANA_PERSISTENCE_SIZE                          | 分配给 `grafana` 的持久化空间大小，默认是 `5Gi`
MONITOR_GRAFANA_PERSISTENCE_STORAGE_CLASS                 | `grafana` 的 StorageClass；默认使用默认 StorageClass
DATABASE_PERSISTENCE_SIZE                                 | 分配给 `database` 的持久化空间大小，默认是 `5Gi`
DATABASE_PERSISTENCE_STORAGE_CLASS                        | `database` 的 StorageClass；默认使用默认 StorageClass
PASSPORT_REPLICAS                                         | 要部署的 passport 副本数
REGISTRY_REPLICAS                                         | 要部署的 registry 副本数
VICTORIAMETRICS_CONFIG_FILE                               | victoriametrics 配置文件的路径；开启此项后，下面的两个持久化设置不会生效
VICTORIAMETRICS_VMAGENT_PERSISTENCE_SIZE                  | 分配给 `victoriametrics` vmagent 的持久化空间大小，默认是 `10Gi`
VICTORIAMETRICS_VMAGENT_PERSISTENCE_STORAGE_CLASS         | `victoriametrics` vmagent 的 StorageClass；默认使用默认 StorageClass
VICTORIAMETRICS_VMSTORAGE_PERSISTENCE_SIZE                | 分配给 `victoriametrics` vmstorage 的持久化空间大小，默认是 `10Gi`
VICTORIAMETRICS_VMSTORAGE_PERSISTENCE_STORAGE_CLASS       | `victoriametrics` vmstorage 的 StorageClass；默认使用默认 StorageClass
K3S_DATA_DIR                                              | k3s 数据目录的配置；如果未设置，使用默认路径
ACME_SERVER                                               | ACME 服务器 URL，默认使用 letsencrypt
ACME_EAB_KEY_ID                                           | 您的外部账户绑定所索引的密钥 ID
ACME_EAB_KEY_SECRET                                       | 您的外部账户对称 MAC 密钥的密钥 Secret
CLUSTER_CIDR                                              | K3S 用于 Pod IP 的 IPv4/IPv6 网络 CIDR，默认是 `10.42.0.0/16`
SERVICE_CIDR                                              | K3S 用于 Service 的 IPv4/IPv6 网络 CIDR，默认是 `10.43.0.0/16`
CLUSTER_POOL_IPV4_MASK_SIZE                               | Cilium 分配给各个节点用于 IPAM 的 IPv4 CIDR 掩码大小，默认是 `24`
CLUSTER_POOL_IPV4_PODCIDR_LIST                            | Cilium 分配给各个节点用于 IPAM 的 IPv4 CIDR 列表范围，默认是 `10.0.0.0/8`
HELM_MAX_RETRIES                                         | Helm 升级的最大重试次数。默认为 `3`
HELM_RETRY_INTERVAL                                       | Helm 重试间隔秒数。默认为 `10`

安装脚本还可以使用特定的安装函数运行，例如：

```bash
$ curl -sfL https://drycc.dev/install.sh | bash -s - install_k3s_server
$ curl -sfL https://drycc.dev/install.sh | bash -s - install_drycc
$ curl -sfL https://drycc.dev/install.sh | bash -s - install_juicefs
$ curl -sfL https://drycc.dev/install.sh | bash -s - upgrade
```

如果未指定命令，脚本会执行完整安装：k3s 服务器、Helm、网络组件（Cilium、MetalLB、Envoy Gateway、cert-manager）、Drycc 和 JuiceFS。

应用的 `csi` 卷使用 `juicefs` StorageClass：一个共享 POSIX 文件系统，容量由对象存储后端统一承载（默认 RustFS 后端对应 `STORAGE_PERSISTENCE_SIZE`）。安装 JuiceFS 要求 Kubernetes 1.30 或更高版本（TiDB Operator v2 的要求；平台 1.34 的最低要求已满足）。Ready 节点数少于三的集群上，元数据集群以单副本运行，不提供可用性保障。租户文件数量达到十亿级时，建议通过 `JUICEFS_CONFIG_FILE` 使用外部 S3 后端。

应用 addon 由独立的基于 Crossplane 的 addon 平台（`drycc-addons/provider-helm`）提供。Workflow 安装程序不会安装 addon 栈；请单独安装 runtime、API 和 provider chart。

由于安装脚本将安装 k3s，其他环境变量可以参考 k3s 安装[环境变量](https://docs.k3s.io/installation/configuration)。

## 卸载 {#uninstall}

如果您使用安装脚本安装了 drycc，您可以使用此脚本卸载整个 drycc。

```
$ curl -sfL https://drycc.dev/uninstall.sh | bash -
```
