+++
title = "平台监控"
description = "为您的应用提供平台监控，提前发现问题并快速响应事件。"
+++

## 描述 {#description}

平台包含一个用于运行中 Kubernetes 集群内省的监控堆栈：

* [kube-state-metrics](https://github.com/kubernetes/kube-state-metrics)，它监听 Kubernetes API 服务器并生成关于集群对象状态的指标。
* [Node Exporter](https://github.com/prometheus/node_exporter)，Prometheus 导出器，用于 *NIX 内核暴露的硬件和操作系统指标。
* [VictoriaMetrics](https://victoriametrics.com/)，兼容 Prometheus 的时间序列数据库和监控系统，以 vmagent、vminsert、vmselect 和 vmstorage 部署。
* [Grafana](https://grafana.com/)，带预置仪表板的时间序列图形化工具。
* Quickwit 和 Fluent Bit 用于应用日志收集和搜索；参见[平台日志](/topics/zh-cn-managing-workflow-platform-logging/)。

## 架构图 {#architecture-diagram}

```
┌────────────────┐                                                        
│ HOST           │                                                        
│  node-exporter │◀──┐                          ┌──────────────────┐         
└────────────────┘   │                          │kube-state-metrics│         
                     │                          └──────────────────┘         
┌────────────────┐   │                                    ▲                    
│ HOST           │   │    ┌─────────────────┐             │                    
│  node-exporter │◀──┼────│ victoriametrics │─────────────┘                    
└────────────────┘   │    └─────────────────┘                                  
                     │             ▲                                         
┌───────────────┐    │             │                                         
│ HOST          │    │             ▼                                         
│  node-exporter│◀───┘       ┌──────────┐                                    
└───────────────┘            │ Grafana  │                                    
                             └──────────┘                                    
```

## [Grafana](https://grafana.com/) {#grafana}
Grafana 允许用户创建自定义仪表板，可视化运行中的 VictoriaMetrics 组件捕获的数据。默认情况下，Grafana 通过平台网关暴露在 `https://drycc-grafana.<platformDomain>`，并通过 Passport 认证用户；自助注册已禁用。本地管理员账户使用 `grafana.adminUsername` 和 `grafana.adminPassword` 初始化（为空时在首次安装时生成）并保存在 `grafana-creds` Secret 中。如需更改这些值，请参阅[调整组件设置][]。

Grafana 将预加载几个仪表板，帮助操作员开始监控 Kubernetes 和 Drycc Workflow。这些仪表板旨在作为起点，并不包括生产安装中可能需要监控的每个项目。

Drycc Workflow 监控默认不会将数据写入主机文件系统。生产环境应持久化 Grafana 和 VictoriaMetrics 存储；否则修改的仪表板和指标会在 Pod 被替换后丢失。

### 生产配置 {#production-configuration}
生产安装的 Grafana 应尽可能应用以下配置：

* 显式设置 `grafana.adminUsername` 和 `grafana.adminPassword`，而不是使用生成的凭据。
* 为 Grafana 启用持久化（`grafana.persistence.enabled=true`）。
* 使用平台 PostgreSQL 数据库，或将 `grafana.databaseUrl` 设置为外部 PostgreSQL 数据库。

### 集群内持久性 {#on-cluster-persistence}
启用持久性可以让自定义配置和仪表板在 Pod 重启和 Workflow 升级后保持。

```
grafana:
  persistence:
    enabled: true
    size: 5Gi
    storageClass: ""
```

### 集群外 Grafana {#off-cluster-grafana}

如果您希望提供自己的 Grafana 实例，可以在运行 `helm install` 之前在 `values.yaml` 文件中设置 `grafana.enabled=false`。

## [VictoriaMetrics](https://victoriametrics.com/) {#victoriametrics}
VictoriaMetrics 是一个快速且可扩展的开源时序数据库和监控解决方案，让用户无需扩展性问题和最小的运营负担即可构建监控平台。它兼容 Prometheus 的查询和摄取格式。

### 集群内持久性 {#on-cluster-persistence-1}
可以在 `victoriametrics` 部分启用或禁用 node-exporter 和 kube-state-metrics。要持久化 VictoriaMetrics 数据，请在运行 `helm install` 或 `helm upgrade` 之前启用 `vmstorage.persistence`：

```
victoriametrics:
  vmstorage:
    replicas: 3
    extraArgs:
    - --retentionPeriod=30d
    persistence:
      enabled: true
      size: 10Gi
      storageClass: ""
  nodeExporter:
    enabled: true
  kubeStateMetrics:
    enabled: true
```

### 集群外 VictoriaMetrics {#off-cluster-victoriametrics}

要使用外部 Prometheus 兼容监控后端，请在运行 `helm install` 或 `helm upgrade` 之前提供以下值：

* `victoriametrics.enabled=false`
* `controller.victoriametricsUrl="https://my.prometheus.url"`

Controller 通过该 URL 代理 Grafana 的指标查询，因此 Grafana 不需要单独的外部监控 URL。

[调整组件设置]: /topics/zh-cn-managing-workflow-tuning-component-settings/
