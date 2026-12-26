+++
title = "配置 Postgres"
description = "Drycc Workflow 的 controller、passport、grafana 和 quickwit 组件依赖 PostgreSQL 数据库来存储平台状态。"
+++

## 配置 Postgres {#configuring-postgres}

默认情况下，Drycc Workflow 附带 [database] 组件，它提供集群内 PostgreSQL 数据库，并备份到集群内或集群外 [object storage]。经验表明，许多操作员已经选择集群外对象存储，同样更喜欢在集群外托管 Postgres，使用 Amazon RDS 或类似服务。同时使用这两个选项时，Workflow 安装变得完全无状态，因此在需要时可以更容易地恢复或重建。

## 提供集群外 Postgres {#provisioning-off-cluster-postgres}

首先，使用您选择的云提供商或其他基础设施提供 PostgreSQL RDBMS。请注意确保安全组或其他防火墙规则允许从您的 Kubernetes 工作节点连接，任何节点都可能托管 Workflow controller 组件。

记下以下内容：

1. 您的 PostgreSQL RDBMS 的主机名或公共 IP
2. 您的 PostgreSQL RDBMS 运行的端口 — 通常为 5432

在集群外 RDBMS 中，手动创建数据库用户，并为每个使用 PostgreSQL 的 Workflow 组件创建一个数据库：`controller`、`passport`、`grafana` 和 `quickwit`（`database.initDatabases` 的默认值）。

如果您能够以超级用户或具有适当权限的用户身份登录 RDBMS，此过程通常如下所示：

```
$ psql -h <host> -p <port> -d postgres -U <"postgres" 或您自己的用户名>
> create user drycc with password '<password>';
> create database controller with owner drycc;
> create database passport with owner drycc;
> create database grafana with owner drycc;
> create database quickwit with owner drycc;
> \q
```

## 配置 Workflow {#configuring-workflow}

Drycc Workflow 的 Helm chart 可以配置每个组件连接到集群外 PostgreSQL 数据库。

* **步骤 1：** 如果您尚未获取 values，请使用 `helm show values oci://registry.drycc.dev/drycc/charts/workflow > values.yaml` 获取
* **步骤 2：** 在 `values.yaml` 中更新数据库连接详细信息：
    * 将 `database.enabled` 设置为 `false`。
    * 将 `controller.databaseUrl` 和 `passport.databaseUrl` 设置为各自的数据库 URL。`controller.databaseReplicaUrl` 和 `passport.databaseReplicaUrl` 是可选的只读副本 URL。
    * 将 `grafana.databaseUrl` 和 `quickwit.databaseUrl` 设置为各自的数据库 URL。
    * 将 `global.platformDomain` 设置为您的平台域名。
    * 保存您的更改。
    * 注意：您不需要（也不必须）对任何值进行 base64 编码，因为 Helm chart 将根据需要处理编码。

现在您可以使用 `helm upgrade --install drycc oci://registry.drycc.dev/drycc/charts/workflow --namespace drycc -f values.yaml` [照常](/topics/zh-cn-installing-workflow-workflow/)安装。

[database]: /topics/zh-cn-understanding-workflow-components/#database
[object storage]: /topics/zh-cn-installing-workflow-configuring-object-storage/
