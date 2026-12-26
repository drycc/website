+++
title = "术语"
description = "Drycc Workflow 中使用的核心对象和概念定义。"
+++

## 应用 (Application) {#application}

应用是您在 Drycc 上部署和管理的单位。它有一个名称，属于且仅属于一个[工作空间](#workspace)，在自己的 Kubernetes 命名空间中运行，并拥有构建、发布、配置、域名、证书、卷、addon、Service、Gateway 和 Route。

## 构建 (Build) {#build}

构建是根据应用代码生成的容器镜像，或导入的现有镜像。`git push` 构建通过 Builder 和 Imagebuilder 执行；`drycc pull` 导入现有镜像。构建在部署时与发布关联。

## 发布 (Release) {#release}

发布是某一时刻[构建](#build)与应用[配置](#config)的不可变组合。发布版本号单调递增（`v1`、`v2`……）。部署配置更改、回滚和扩缩容都会创建新的发布。

## 配置 (Config) {#config}

配置是不属于源代码的应用设置：环境变量、资源限制、健康检查、标签、超时、生命周期钩子和自动扩缩容规则。配置更改通过发布进行版本管理。

## 容器 (Container) {#container}

容器是进程类型的运行实例，以 Pod 中的 Kubernetes 容器实现。容器默认无状态；需要持久化时请使用[卷](#volume)或[addon](#addon)。

## 进程类型 (Process Type) {#process-type}

进程类型是应用 `Procfile` 中的命名命令，例如 `web` 或 `worker`。每个进程类型都部署为独立的 Kubernetes Deployment，可以单独扩缩容。

## 服务 (Service) {#service}

Service 是按进程类型选择 Pod 并为其提供稳定集群内 DNS 名称的 Kubernetes Service。其名称用于 Route 的 `backend_refs`；参见[管理应用网关](/topics/zh-cn-applications-managing-app-gateway/)。

## 网关 (Gateway) {#gateway}

Gateway 是定义流量如何进入集群的 Kubernetes Gateway API 资源。每个应用在自己的命名空间中有一个 Gateway，由 Envoy 数据面支撑。平台自身组件主机名也有一个 Gateway。

## 路由 (Route) {#route}

Route 是附加到 Gateway 的 Gateway API 路由（`HTTPRoute`、`GRPCRoute`、`TCPRoute`、`UDPRoute` 或 `TLSRoute`），将匹配的流量转发到 Service 后端。

## Addon {#addon}

Addon 是通过 Crossplane addon 平台和 provider（例如 `provider-helm`）为应用从 addon 类提供的托管后端服务，例如数据库、缓存或消息队列。参见[管理应用 addon](/topics/zh-cn-applications-managing-app-resources/)。

## 卷 (Volume) {#volume}

卷是挂载到一个或多个进程类型的持久化存储。Drycc 支持 CSI（JuiceFS）、NFS 和对象存储卷。参见[管理应用卷](/topics/zh-cn-applications-managing-app-volumes/)。

## 工作空间 (Workspace) {#workspace}

工作空间对应用和协作者进行分组，是访问控制的单位。成员拥有 `admin`、`member` 或 `viewer` 角色。参见[工作空间与访问控制](/topics/zh-cn-users-workspaces/)。

## 域名 (Domain) {#domain}

域名是路由到应用进程类型的主机名。应用不会自动获得默认域名；请使用 `drycc domains add <hostname> --ptype web` 添加主机名，并使用上传或自动签发的证书提供 HTTPS。

## 证书 (Certificate) {#certificate}

证书是使用 `drycc certs` 上传或由 cert-manager 自动签发的 TLS 证书。证书附加到域名，由应用的 Gateway 提供。
