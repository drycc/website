+++
title = "工作空间与访问控制"
description = "了解工作空间、角色和邀请如何控制 Drycc Workflow 中应用的访问权限。"
+++

Drycc Workflow 中的每个应用都属于一个**工作空间**。工作空间用于对应用及其协作者进行分组，也是访问控制的基本单位：用户在工作空间中的角色适用于该工作空间中的所有应用，不需要再单独管理应用级的所有者共享。

工作空间同时限定了客户端命令的作用范围。CLI 将当前工作空间保存在客户端配置中，`drycc apps list` 只列出该工作空间中的应用。非交互环境可通过 `DRYCC_WORKSPACE` 指定工作空间。

## 角色 {#roles}

工作空间成员拥有以下三种角色之一：

| 角色 | 读取 | 部署和修改 | 管理成员、转移、归档 |
|------|------|------------|----------------------|
| `viewer` | 是 | 否 | 否 |
| `member` | 是 | 是 | 否 |
| `admin` | 是 | 是 | 是 |

工作空间的创建者会成为第一个 `admin`。删除工作空间、修改其他成员角色、把应用转移到其他工作空间、归档或恢复应用等管理操作都要求 `admin` 角色。

<aside class="docs-index-note" role="note">

**注意**

商业部署还可以在所属组织的付款未激活时暂停工作空间。Controller 仍会独立执行本地工作空间成员校验；商业状态检查只是对整个工作空间额外增加一道门禁。

</aside>

## 列出和查看工作空间 {#list-and-inspect-workspaces}

```
$ drycc workspaces list
NAME             EMAIL                CREATED                 UPDATED
myworkspace     team@example.com     2025-01-10T09:00:00Z    2025-01-10T09:00:00Z

$ drycc workspaces info myworkspace
Name:      myworkspace
Email:     team@example.com
Created:   2025-01-10T09:00:00Z
Updated:   2025-01-10T09:00:00Z
Members:
           User:   admin
           Email:  admin@example.com
           Role:   admin
           Alerts: true
```

## 创建工作空间 {#create-a-workspace}

```
$ drycc workspaces create myworkspace --email team@example.com
Creating Workspace... done, created myworkspace
```

`--email` 是工作空间的联系邮箱。创建者会被添加为 `admin`。

## 邀请和移除成员 {#invite-and-remove-members}

通过邮箱邀请协作者：

```
$ drycc workspaces invite myworkspace user@example.com
Inviting user@example.com to myworkspace... done
```

平台已配置邮件发送时，邀请邮件包含接受链接。未配置 `EMAIL_HOST` 时，已存在账户的邀请会立即被接受。

移除成员：

```
$ drycc workspaces remove myworkspace user@example.com
Removing user@example.com from myworkspace... done
```

成员可以移除自己以退出工作空间。只有 `admin` 可以移除其他成员。只有一个成员的工作空间不能移除该成员。

## 修改成员角色 {#change-a-member-s-role}

```
$ drycc workspaces update myworkspace user@example.com --role=member --alerts=false
Updating user@example.com in myworkspace... done, user@example.com is now role=member alerts=false in myworkspace
```

有效角色为 `admin`、`member` 和 `viewer`。`--alerts` 控制成员是否接收工作空间告警通知。非管理员成员可以修改自己的告警设置，但不能修改自己的角色或其他成员的设置。

## 切换默认工作空间 {#switch-the-default-workspace}

```
$ drycc workspaces switch myworkspace
Switched to workspace myworkspace
Configuration file written to /home/testuser/.drycc/client.json
```

新应用会在所选工作空间中创建，应用命令也会在该工作空间中解析应用名称。CI 等非交互环境请使用 `DRYCC_WORKSPACE`，而不是 `workspaces switch`。

## 转移应用 {#transfer-an-application}

同时是当前工作空间和目标工作空间 `admin` 的用户可以移动应用：

```
$ drycc apps transfer targetworkspace -a peachy-waxworks
Transferring peachy-waxworks to targetworkspace... done
```

转移会保留应用及其构建、发布、配置和卷。转移后目标工作空间的应用数量和商业状态限制开始生效；如果目标工作空间已达到应用数量上限，转移会以冲突错误失败。

## 删除工作空间 {#delete-a-workspace}

```
$ drycc workspaces delete myworkspace
 !    WARNING: Potentially Destructive Action
 !    This command will destroy the workspace: myworkspace
 !    To proceed, type "myworkspace" or re-run this command with --confirm=myworkspace

>
```

只有 `admin` 可以删除工作空间，且工作空间必须只有一个成员。请先删除或转移其中的应用。

## 应用数量限制和配额 {#app-limits-and-quotas}

每个工作空间有最大应用数量限制（`DRYCC_WORKSPACE_MAX_APPS`，默认 10；0 表示不限制）。已归档的应用仍占用名额。达到上限后，新建应用和向该工作空间转移应用都会被拒绝；限制不会删除已有应用。

每个应用还有自己的 Kubernetes `ResourceQuota`，可通过以下命令查看：

```
$ drycc apps quota -a peachy-waxworks
Name: drycc-app

RESOURCE                    HARD    USED
limits.cpu                  32      2
limits.memory               64Gi    4Gi
pods                        20      3
```

应用侧的说明请参阅[管理应用生命周期](/topics/zh-cn-applications-managing-app-lifecycle/)和[管理资源限制](/topics/zh-cn-applications-managing-resource-limits/)。

[controller]: /topics/zh-cn-understanding-workflow-components/#controller
