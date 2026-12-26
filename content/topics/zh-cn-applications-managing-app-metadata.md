+++
title = "管理应用元数据和钩子"
description = "配置应用标签、调度标签、终止宽限期、生命周期钩子、可路由性、Git remote 和私有仓库凭据。"
+++

除了配置变量和资源限制，应用还支持元数据和运行时设置。本页介绍 `drycc labels`、`drycc tags`、`drycc timeouts`、`drycc lifecycles`、`drycc routing`、`drycc git` 和 `drycc registry` 命令。

## 标签 {#labels}

标签是附加到应用记录上的自由格式键值对，用于管理和维护信息，例如所属团队或源代码仓库。标签不会发送给 Kubernetes 调度器。

```
$ drycc labels set git_repo=https://github.com/drycc/workflow team=platform -a peachy-waxworks
Applying labels on peachy-waxworks... done

$ drycc labels list -a peachy-waxworks
KEY        VALUE
git_repo   https://github.com/drycc/workflow
team       platform
```

使用 `drycc labels unset git_repo team -a peachy-waxworks` 删除标签。`drycc apps info` 也会显示标签。

## 调度标签 {#tags}

调度标签会作为键值对添加到进程类型的 Pod `nodeSelector` 中。可用它将工作负载限制到具有匹配调度元数据的节点：

```
$ drycc tags set environ=prod rack=1 --ptype=web -a peachy-waxworks
Applying tags... done

$ drycc tags list -a peachy-waxworks
PTYPE    KEY        VALUE
web      environ    prod
web      rack       1
```

使用 `drycc tags unset environ --ptype=web -a peachy-waxworks` 删除标签。如果没有节点匹配选择器，该进程类型将无法调度。

## 终止宽限期 {#termination-grace-period}

终止宽限期是 Kubernetes 发送停止信号后、强制杀死容器前等待的时间。按进程类型以秒为单位设置：

```
$ drycc timeouts set web=30 worker=60 -a peachy-waxworks
Applying timeouts... done

$ drycc timeouts list -a peachy-waxworks
PTYPE    TIMEOUT
web      30
worker   60
```

使用 `drycc timeouts unset web -a peachy-waxworks` 删除进程类型的覆盖值。未设置时默认为 30 秒，或由 Controller 的 `KUBERNETES_POD_TERMINATION_GRACE_PERIOD_SECONDS` 控制。

## 生命周期钩子 {#lifecycle-hooks}

生命周期钩子在容器生命周期的特定时点运行命令。Drycc 支持两种处理器：

| 处理器 | 运行时机 | 失败行为 |
|--------|----------|----------|
| `post_start` | 容器创建后立即运行 | 容器会按重启策略被终止并重启。 |
| `pre_stop` | 容器终止前立即运行 | 处理器必须在停止信号发送前完成，否则容器进入终止宽限期，随后被强制终止。 |

每种处理器支持四种动作类型：

| 动作 | 行为 |
|------|------|
| `http_get` | 发送 HTTP GET；状态码 200–399 视为成功。需要端口，支持 `--path` 和 `--headers`。 |
| `exec` | 在容器中运行命令；退出码 0 视为成功。 |
| `tcp_socket` | 打开 TCP 连接；连接成功视为成功。需要端口。 |
| `sleep` | 等待指定的秒数。 |

示例：

```
# 启动后发送 HTTP GET
$ drycc lifecycles set post_start http_get --path=/health -- 8000 -a peachy-waxworks

# 停止前运行命令
$ drycc lifecycles set pre_stop exec -- /bin/sh -c "sleep 5" -a peachy-waxworks

# 使用不同的停止信号
$ drycc lifecycles set pre_stop exec --stop-signal=SIGQUIT -- /bin/cleanup -a peachy-waxworks
```

列出钩子：

```
$ drycc lifecycles list -a peachy-waxworks
```

使用 `drycc lifecycles unset post_start -a peachy-waxworks` 删除处理器。钩子应用于 `--ptype` 选择的进程类型（默认为 `web`）。

## 可路由性 {#routability}

路由默认启用，应用可通过其网关路由访问。禁用后应用继续运行，但不对外提供流量：

```
$ drycc routing disable -a peachy-waxworks
Disabling routing for peachy-waxworks... done

$ drycc routing info -a peachy-waxworks
Routing is disabled.
```

使用 `drycc routing enable -a peachy-waxworks` 重新启用。

## Git Remote {#git-remotes}

为当前仓库添加 `drycc` git remote：

```
$ drycc git remote -a peachy-waxworks
Git remote drycc successfully created for app peachy-waxworks.
```

删除应用的所有 Drycc remote：

```
$ drycc git remove -a peachy-waxworks
Git remotes for app peachy-waxworks removed.
```

`drycc create` 会自动添加 remote，除非传入 `--no-remote`。使用 `--force` 替换指向其他应用的 remote。

## 私有仓库凭据 {#private-registry-credentials}

当应用镜像来自私有仓库时，在应用上保存仓库凭据：

```
$ drycc registry set _json_key "$(cat google_cloud_cred.json | jq -c .)" -a peachy-waxworks
Applying registry information... done

PTYPE    USERNAME    PASSWORD
web      _json_key   {...}
```

使用 `drycc registry unset -p web -a peachy-waxworks` 删除凭据。完整的私有仓库流程请参阅[使用容器镜像](/topics/zh-cn-applications-using-container-images/#private-registry)。

## 相关主题 {#related-topics}

- [配置应用](/topics/zh-cn-applications-managing-app-configuration/)：环境变量、健康检查、自动部署和自动回滚。
- [管理资源限制](/topics/zh-cn-applications-managing-resource-limits/)：CPU 和内存计划。
- [管理应用进程](/topics/zh-cn-applications-managing-app-processes/)：扩缩容和进程类型。
