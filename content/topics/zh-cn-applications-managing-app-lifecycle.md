+++
title = "管理应用"
description = "了解如何跟踪变更、回滚发布、归档应用、查看配额以及在整个生命周期中管理应用访问权限。"
+++

## 跟踪应用更改 {#track-application-changes}

Drycc Workflow 跟踪对您的应用的所有更改。应用更改来自推送到平台的新应用代码（通过 `git push drycc master`），或应用配置更新（通过 `drycc config set KEY=VAL`）。

每次构建或配置更改都会为应用创建一个新的[发布][release]，版本号单调递增。

使用 `drycc releases` 查看应用变更记录：

```
$ drycc releases
STATE      VERSION    CREATED                 SUMMARY
succeed    v3         2023-12-04T10:17:46Z    dev deleted PIP_INDEX_URL, DISABLE_COLLECTSTATIC
succeed    v2         2023-12-01T10:20:22Z    dev added IMAGE_PULL_POLICY, PIP_INDEX_URL, PORT, DISABLE_COLLEC[...]
succeed    v1         2023-11-30T17:54:57Z    dev created initial release
```

## 回滚发布 {#rollback-a-release}

Drycc Workflow 支持回滚到以前的发布。如果有缺陷的代码或错误的配置更改被推送到应用，您可以回滚到之前已知良好的发布。

<aside class="docs-index-note" role="note">

**注意**

所有回滚都会创建一个新的带编号发布，新发布引用回滚点的构建/代码和配置。

</aside>

在下面的示例中，应用当前运行 v4。使用 `drycc releases rollback v2` 会让 Workflow 部署 v2 使用的构建和配置。这会创建一个名为 v5 的新发布，其内容是 v2 的源代码和配置：

```
$ drycc releases
STATE      VERSION    CREATED                 SUMMARY
succeed    v3         2023-12-04T10:17:46Z    dev deleted PIP_INDEX_URL, DISABLE_COLLECTSTATIC
succeed    v2         2023-12-01T10:20:22Z    dev added IMAGE_PULL_POLICY, PIP_INDEX_URL, PORT, DISABLE_COLLEC[...]
succeed    v1         2023-11-30T17:54:57Z    dev created initial release

$ drycc releases rollback v2
Rolled back to v2

$ drycc releases
STATE      VERSION    CREATED                 SUMMARY
succeed    v4         2023-12-04T10:20:46Z    dev rolled back to v2
succeed    v3         2023-12-04T10:17:46Z    dev deleted PIP_INDEX_URL, DISABLE_COLLECTSTATIC
succeed    v2         2023-12-01T10:20:22Z    dev added IMAGE_PULL_POLICY, PIP_INDEX_URL, PORT, DISABLE_COLLEC[...]
succeed    v1         2023-11-30T17:54:57Z    dev created initial release
```

只回滚 web 进程类型：

```
$ drycc releases rollback web v3
Rolled back to v3
```

## 运行一次性管理任务 {#run-one-off-administration-tasks}

Drycc 应用[使用一次性进程执行管理任务][use one-off processes for admin tasks]，例如数据库迁移和其他必须针对运行中应用执行的命令。

使用 `drycc run` 在已部署的应用上执行命令：

```
$ drycc run -- 'ls -l'
Running `ls -l`...

total 28
-rw-r--r-- 1 root root  553 Dec  2 23:59 LICENSE
-rw-r--r-- 1 root root   60 Dec  2 23:59 Procfile
-rw-r--r-- 1 root root   33 Dec  2 23:59 README.md
-rw-r--r-- 1 root root 1622 Dec  2 23:59 pom.xml
-rw-r--r-- 1 root root   25 Dec  2 23:59 system.properties
drwxr-xr-x 3 root root 4096 Dec  2 23:59 src
drwxr-xr-x 6 root root 4096 Dec  2 23:59 target
```

## 使用 Workspace 管理访问 {#manage-access-with-workspaces}

应用属于某个工作空间。工作空间成员身份取代了应用级权限：用户在工作空间中的角色决定了他能对该工作空间内的所有应用执行哪些操作。

| 角色 | 权限 |
|------|------|
| `admin` | 管理工作空间成员、创建和转移应用、归档和恢复应用，并管理所有应用资源。 |
| `member` | 部署和管理工作空间内的应用。 |
| `viewer` | 对工作空间内的应用具有只读访问权限。 |

使用 `drycc workspaces invite` 将用户添加到工作空间，使用 `drycc workspaces remove` 撤销访问权限：

```
$ drycc workspaces invite myworkspace user@example.com
Inviting user@example.com to myworkspace... done
```

使用 `drycc workspaces update` 更改成员角色或告警设置，使用 `drycc workspaces info` 查看成员和权限：

```
$ drycc workspaces update myworkspace user@example.com --role=admin --alerts=true
Updating user@example.com in myworkspace... done, user@example.com is now role=admin alerts=true in myworkspace
```

使用 `drycc apps transfer` 在的工作空间之间移动应用。您必须是当前工作空间和目标工作空间的管理员：

```
$ drycc apps transfer targetworkspace -a peachy-waxworks
Transferring peachy-waxworks to targetworkspace... done
```

完整的工作空间生命周期、角色和邀请流程请参阅[工作空间与访问控制](/topics/zh-cn-users-workspaces/)。

## 归档和恢复应用 {#archive-and-restore-an-application}

归档会停止应用命名空间中的所有工作负载，同时保留构建、发布、配置、卷和数据。适用于仍需保留但不应消耗计算资源的应用。

```
$ drycc apps archive -a peachy-waxworks
Archiving peachy-waxworks... done
```

使用 `drycc apps unarchive` 恢复应用：

```
$ drycc apps unarchive -a peachy-waxworks
Unarchiving peachy-waxworks... done
```

这两个命令都要求用户是应用所在工作空间的管理员。归档会把选定的进程类型副本数设置为零并禁用自动扩缩容的扩容；恢复时会把副本数和自动扩缩容行为还原到归档前记录的状态。

## 查看应用资源配额 {#inspect-application-resource-quota}

启用自动配额创建时，每个应用命名空间都有一个名为 `drycc-app` 的托管 `ResourceQuota`。使用 `drycc apps quota` 查看硬限制和当前用量：

```
$ drycc apps quota -a peachy-waxworks
Name: drycc-app

RESOURCE                    HARD    USED
count/deployments.apps      20      3
limits.cpu                  32      2
limits.memory               64Gi    4Gi
pods                        20      3
requests.storage            1Ti     200M
services                    20      4
```

配额限制应用中所有进程类型可以消耗的聚合资源。超过硬限制的部署会被 Kubernetes 拒绝；请先减少副本或删除未使用的资源，然后重新部署。运维人员可以通过 `config.resourceQuotaTemplate` 配置默认配额模板，参见[调整组件设置](/topics/zh-cn-managing-workflow-tuning-component-settings/)。

## 应用故障排除 {#application-troubleshooting}

部署在 Drycc Workflow 上的应用[将日志视为事件流][treat logs as event streams]。Drycc Workflow 聚合每个[容器][container]的 `stdout` 和 `stderr`，便于排查应用问题。

先列出应用 Pod，然后从需要检查的 Pod 流式读取日志：

```
$ drycc ps
NAME                                RELEASE    STATE    PTYPE    STARTED
peachy-waxworks-v5-web-7d8f9c        v5         up       web      2023-12-04T10:20:46Z

$ drycc logs peachy-waxworks-v5-web-7d8f9c --follow
Dec  3 00:30:31 ip-10-250-15-201 peachy-waxworks[web.5]: INFO:oejsh.ContextHandler:started o.e.j.s.ServletContextHandler{/,null}
Dec  3 00:30:31 ip-10-250-15-201 peachy-waxworks[web.5]: INFO:oejs.Server:jetty-7.6.0.v20120127
Dec  3 00:30:31 ip-10-250-15-201 peachy-waxworks[web.5]: INFO:oejs.AbstractConnector:Started SelectChannelConnector@0.0.0.0:10005
```

平台级日志搜索通过 Grafana 中的 Quickwit 提供，参见[平台日志](/topics/zh-cn-managing-workflow-platform-logging/)。

## 手动部署所有进程类型 {#deploy-all-process-types-manually}

启用自动部署时，配置、限制和健康检查更改会自动触发部署。要手动部署所有进程类型的最新发布：

```
$ drycc releases deploy
```

只部署选定的进程类型，或强制重新部署：

```
$ drycc releases deploy web worker --force
```

`drycc autodeploy` 和 `drycc autorollback` 的说明请参阅[配置应用](/topics/zh-cn-applications-managing-app-configuration/#autodeploy)。

[application]: /topics/zh-cn-reference-guide-terms/#application
[container]: /topics/zh-cn-reference-guide-terms/#container
[release]: /topics/zh-cn-reference-guide-terms/#release
[treat logs as event streams]: http://12factor.net/logs
[use one-off processes for admin tasks]: http://12factor.net/admin-processes
[Procfile]: http://ddollar.github.io/foreman/#PROCFILE
