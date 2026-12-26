+++
title = "指定网关"
description = "安装 Envoy Gateway、cert-manager 以及将流量路由到 Drycc 应用所需的 Workflow 网关资源。"
+++

Drycc Workflow 使用 Kubernetes [Gateway API][gateway-api] 暴露 Controller、Builder、Passport、Grafana、存储控制台以及每个应用。支持的数据面是 [Envoy Gateway][envoy-gateway]，并安装名为 `eg` 的 `GatewayClass`。

平台始终提供 HTTPS。网关 chart 会创建 `Gateway/drycc-gateway`、用于各组件主机名的 `ListenerSet`，以及从 80 端口到 443 端口的重定向。`global.certificateIssuer` 决定平台证书的签发方式。

## 推荐：使用脚本安装全部组件 {#recommended-install-everything-with-the-script}

Workflow 安装程序会按顺序部署 Cilium、MetalLB、Envoy Gateway、cert-manager、`eg` GatewayClass、平台和 JuiceFS：

```
$ export PLATFORM_DOMAIN=drycc.example.com
$ export DRYCC_ADMIN_USERNAME=admin
$ export DRYCC_ADMIN_PASSWORD='<strong-password>'
$ export CERTIFICATE_ISSUER=selfSigned
$ curl -sfL https://drycc.dev/install.sh | bash -
```

相关安装变量：

| 变量 | 默认值 | 用途 |
|------|--------|------|
| `GATEWAY_CLASS` | `eg` | 平台网关使用的 GatewayClass。 |
| `CONTROLLER_APP_GATEWAY_CLASS` | `GATEWAY_CLASS` 的值 | 每个应用网关使用的 GatewayClass。 |
| `CERTIFICATE_ISSUER` | `selfSigned` | `selfSigned`、`acme` 或 `external`；参见[系统要求](/topics/zh-cn-installing-workflow-system-requirements/#cert-manager)。 |
| `ENVOY_GATEWAY_VERSION` | `v1.10.0` | Envoy Gateway chart 版本。 |
| `CILIUM_VERSION` | `1.20.6` | Cilium chart 版本。 |
| `METALLB_VERSION` | `0.16.2` | MetalLB chart 版本。 |
| `CERT_MANAGER_VERSION` | `v1.22.0` | cert-manager chart 版本。 |

基础设施 chart（Cilium、MetalLB、Envoy Gateway 和 cert-manager）从各自的上游 OCI
仓库拉取。设置 `INSTALL_DRYCC_MIRROR=cn` 可将它们改为通过 `m.drycc.dev` 拉取。

安装后验证网关及其数据面：

```
$ kubectl get gatewayclass
NAME   CONTROLLER                                      ACCEPTED   AGE
eg     gateway.envoyproxy.io/gatewayclass-controller   True       5m

$ kubectl -n drycc get gateway
NAME            CLASS   ADDRESS         PROGRAMMED   AGE
drycc-gateway   eg      203.0.113.10    True         5m

$ kubectl -n drycc get service drycc-envoy
NAME          TYPE           CLUSTER-IP      EXTERNAL-IP     PORT(S)                      AGE
drycc-envoy   LoadBalancer   10.43.120.10    203.0.113.10    80:30180/TCP,443:30443/TCP   5m
```

每个 Gateway 命名空间都有自己的 `drycc-envoy` 数据面 Service：平台主机名使用平台命名空间，应用主机名使用各自的应用命名空间。

## 手动 Helm 安装 {#manual-helm-installation}

如果集群已经提供前置组件，请在安装 Workflow chart 之前安装它们。脚本方式还会部署作为 CNI 的 Cilium 和用于裸机负载均衡的 MetalLB；在现有集群上，需要自行提供 CNI，并在没有云负载均衡器时提供 MetalLB 等负载均衡实现。

### 1. 安装 Envoy Gateway {#1-install-envoy-gateway}

Envoy Gateway 的 CRD chart 必须渲染后应用，而不是作为 release 安装；渲染出的 Gateway API CRD 超过了 Helm release Secret 的大小限制。以下步骤与 Workflow 安装程序一致：

```
$ helm template envoy-gateway-crds oci://docker.io/envoyproxy/gateway-crds-helm \
    --version v1.10.0 \
    --set crds.gatewayAPI.enabled=true \
    --set crds.gatewayAPI.channel=standard \
    --set crds.envoyGateway.enabled=true \
    | kubectl apply --server-side --force-conflicts -f -

$ helm upgrade --install envoy-gateway oci://docker.io/envoyproxy/gateway-helm \
    --version v1.10.0 \
    --namespace envoy-gateway-system --create-namespace \
    --set crds.enabled=false \
    --set config.envoyGateway.provider.kubernetes.deploy.type=GatewayNamespace \
    --wait
```

创建 `EnvoyProxy` 默认值和 `eg` GatewayClass。`drycc-envoy` Service 名称是必需的，因为它同时也是 Controller 在集群内的后端：

```
$ kubectl apply --server-side -f - <<'EOF'
apiVersion: gateway.envoyproxy.io/v1alpha1
kind: EnvoyProxy
metadata:
  name: eg
  namespace: envoy-gateway-system
spec:
  provider:
    type: Kubernetes
    kubernetes:
      envoyDeployment:
        replicas: 1
        container:
          resources:
            requests: {cpu: 100m, memory: 128Mi}
            limits: {cpu: 500m, memory: 512Mi}
      envoyService:
        name: drycc-envoy
        type: LoadBalancer
  telemetry:
    metrics:
      enableRequestResponseSizesStats: true
---
apiVersion: gateway.networking.k8s.io/v1
kind: GatewayClass
metadata:
  name: eg
spec:
  controllerName: gateway.envoyproxy.io/gatewayclass-controller
  parametersRef:
    group: gateway.envoyproxy.io
    kind: EnvoyProxy
    name: eg
    namespace: envoy-gateway-system
EOF
```

### 2. 安装 cert-manager {#2-install-cert-manager}

```
$ helm upgrade --install cert-manager oci://quay.io/jetstack/charts/cert-manager \
    --version v1.22.0 \
    --namespace cert-manager --create-namespace \
    --set clusterResourceNamespace=drycc \
    --set config.gatewayAPI.enabled=true \
    --set crds.enabled=true --wait
```

该 chart 为上游 OCI 发布版本；在 `install.sh` 中设置 `INSTALL_DRYCC_MIRROR=cn` 可通过 `m.drycc.dev` 拉取基础设施 chart，包括 `oci://m.drycc.dev/quay.io/jetstack/charts/cert-manager`。

### 3. 安装 Workflow {#3-install-workflow}

```
$ kubectl create namespace drycc
$ helm upgrade --install drycc oci://registry.drycc.dev/drycc/charts/workflow \
    --namespace drycc \
    --set global.platformDomain=drycc.example.com \
    --set global.certificateIssuer=selfSigned \
    --set gateway.gatewayClass=eg \
    --set controller.appGatewayClass=eg \
    --set passport.adminUsername=admin \
    --set passport.adminPassword='<strong-password>'
```

builder 保持在网关后方的 `ClusterIP` Service；网关在 2222 端口上的 TCP 监听器将 git SSH 流量转发给它，无需单独暴露 builder Service。

## 配置 DNS {#configure-dns}

将平台域名的通配符记录指向网关地址：

```
$ kubectl -n drycc get gateway drycc-gateway
NAME            CLASS   ADDRESS         PROGRAMMED   AGE
drycc-gateway   eg      203.0.113.10    True         5m
```

对于 `drycc.example.com`，创建一条 `A` 记录：

| 名称 | 类型 | 值 |
|------|------|-----|
| `*.example.com` | A | `203.0.113.10` |

该通配符覆盖 `drycc.<domain>`（Controller 和通过 SSH 的 git push）、`drycc-passport.<domain>`、`drycc-grafana.<domain>` 以及应用主机名。

如果集群没有公网负载均衡器，请参阅[配置 DNS](/topics/zh-cn-managing-workflow-configuring-dns/)中的节点 IP 和 `ip.drycc.dev` 方案。

## 验证 {#verify}

```
$ curl -I https://drycc.<your-domain>
```

明文请求会以 `301` 重定向到 HTTPS。在平台使用自签名证书时，请使用 `--ca-cert` 或 `--insecure` 登录；参见 [CLI TLS 证书校验](/topics/zh-cn-users-cli/#tls-certificate-verification)。

[gateway-api]: https://gateway-api.sigs.k8s.io/
[envoy-gateway]: https://gateway.envoyproxy.io/
