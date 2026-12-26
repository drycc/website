+++
title = "生产部署"
description = "为生产工作负载准备 Workflow 部署时，有一些额外的建议。"
+++

## 使用外部对象存储运行 Workflow {#run-workflow-with-external-object-storage}

生产环境应使用外部 S3 兼容对象存储实现持久化。外部对象存储可以把状态从工作节点移除，降低资源使用并简化运维。

不使用集群内 storage 组件运行 Workflow 有以下优势：

- 从工作节点移除状态
- 减少资源使用
- 降低管理 Workflow 的复杂性和运维负担

详情请参阅[配置对象存储][]。集群外数据库请参阅[配置 Postgres](/topics/zh-cn-installing-workflow-configuring-postgres/)，外部容器仓库请参阅[配置 Registry](/topics/zh-cn-installing-workflow-configuring-registry/)。

## 使用公共信任的证书 {#use-a-publicly-trusted-certificate}

默认的 `global.certificateIssuer=selfSigned` 适用于私有网络。公网域名的生产集群应设置 `CERTIFICATE_ISSUER=acme`，由 cert-manager 获取公共信任的证书。如果使用传统 CA 签发的证书，请设置 `CERTIFICATE_ISSUER=external` 并在安装前创建 `drycc-tls` Secret。参见[系统要求](/topics/zh-cn-installing-workflow-system-requirements/#cert-manager)。

## 审查安全注意事项 {#review-security-considerations}

在生产环境中运行 Workflow 时，还有额外的安全注意事项。详情请参阅[安全注意事项][security considerations]。

## 注册仅限管理员 {#registration-is-admin-only}

默认情况下，Passport 的注册模式为 `admin_only`。管理员账户由 `passport.adminUsername` 和 `passport.adminPassword` 创建（密码为空时在首次安装时生成），后续注册只有在管理员允许时才能进行。

请参阅以下文档了解如何更改注册模式：

- [自定义 Controller][customizing controller]

## 设置工作空间和应用配额 {#set-workspace-and-application-quotas}

生产集群应通过以下配置限制资源增长：

- `DRYCC_WORKSPACE_MAX_APPS` — 每个工作空间的最大应用数（默认 10；0 表示不限制）。
- `config.resourceQuotaTemplate` — 应用于每个应用命名空间的 Kubernetes `ResourceQuota` 模板。

参见[工作空间与访问控制](/topics/zh-cn-users-workspaces/#app-limits-and-quotas)和[调整组件设置][customizing controller]。

## Grafana 访问 {#grafana-access}

Grafana 通过 Passport 认证用户，chart 配置中已禁用自助注册。请将用户添加到 Passport 以授予 Grafana 访问权限。Grafana 端点和持久化设置请参阅[平台监控](/topics/zh-cn-managing-workflow-platform-monitoring/)。

[configuring object storage]: /topics/zh-cn-installing-workflow-configuring-object-storage/
[customizing controller]: /topics/zh-cn-managing-workflow-tuning-component-settings/#customizing-the-controller
[security considerations]: /zh-cn/docs/security/1d6a97d0.txt
[storage]: /topics/zh-cn-understanding-workflow-components/#object-storage
[registry]: /topics/zh-cn-understanding-workflow-components/#registry
[配置对象存储]: /topics/zh-cn-installing-workflow-configuring-object-storage/
