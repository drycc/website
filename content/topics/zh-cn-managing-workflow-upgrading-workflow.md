+++
title = "升级 Workflow"
description = "Drycc Workflow 版本可以就地升级，最小化停机时间。"
+++

此升级过程需要：

* Helm 4.0 或更高版本
* 生产环境需要配置集群外存储（参见[配置对象存储](/topics/zh-cn-installing-workflow-configuring-object-storage/)）

## 升级过程 {#upgrade-process}

### 步骤 1：应用 Workflow 升级 {#step-1-apply-the-workflow-upgrade}

Helm 会就地更新 Workflow release。通过 Workflow 部署的应用程序流量将在升级期间继续流动。不应发生服务中断。

如果 Workflow 未配置为使用集群外 Postgres，Workflow API 可能在数据库从备份恢复时经历短暂的停机时间。

首先，查找 Helm 在 `drycc` 命名空间中管理的 release 名称：

```
$ helm list --namespace drycc
```

然后升级 release。`--reset-then-reuse-values` 会保留您现有的值，同时应用新 chart 的默认值：

```
$ helm upgrade drycc oci://registry.drycc.dev/drycc/charts/workflow \
    --namespace drycc \
    --reset-then-reuse-values --wait
```

要使用与安装程序相同的顺序同时升级平台组件和基础设施 chart，请运行安装程序的 `upgrade` 函数：

```
$ curl -sfL https://drycc.dev/install.sh | bash -s - upgrade
```

如果您使用 values 文件自定义了 Workflow chart 的值，请使用 `-f values.yaml` 传入该文件，而不是依赖已存储的 release 值。

### 步骤 2：验证升级 {#step-2-verify-upgrade}

验证所有组件已启动并通过了就绪检查：

```
$ kubectl --namespace=drycc get pods
NAME                                     READY     STATUS    RESTARTS   AGE
drycc-builder-2448122224-3cibz            1/1       Running   0          5m
drycc-controller-1410285775-ipc34         1/1       Running   3          5m
drycc-controller-celery-694f75749b-cmxxn  3/3       Running   0          5m
drycc-database-e7c5z                      1/1       Running   0          5m
drycc-fluentbit-45h7j                     1/1       Running   0          5m
drycc-grafana-tm266                       1/1       Running   0          5m
drycc-registry-1814324048-yomz5           1/1       Running   0          5m
```

还要验证平台网关和证书保持健康：

```
$ kubectl --namespace drycc get gateway drycc-gateway
$ kubectl --namespace drycc get certificate drycc-tls
```

### 步骤 3：升级 Drycc 客户端 {#step-3-upgrade-the-drycc-client}

Drycc Workflow 的用户现在应该升级他们的 drycc 客户端，以避免收到 `WARNING: Client and server API versions do not match. Please consider upgrading.` 警告。

```
curl -sfL https://drycc.dev/install-cli.sh | bash - && sudo mv drycc $(which drycc)
```

[配置对象存储]: /topics/zh-cn-installing-workflow-configuring-object-storage/
