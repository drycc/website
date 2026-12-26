+++
title = "配置应用程序"
description = "如何在环境中存储 Drycc 应用的配置，将配置与代码分离，使其易于维护应用或部署特定的配置。"
+++


## 配置应用程序 {#configuring-an-application}

Drycc 应用程序[将配置存储在环境变量中][]。


## 设置环境变量 {#setting-environment-variables}

使用 `drycc config` 修改已部署应用程序的环境变量。

```
$ drycc help config
管理定义应用配置的环境变量

Usage:
  drycc config [flags]
  drycc config [command]

Available Commands:
  info        应用程序配置信息
  set         设置应用环境变量
  unset       清除应用环境变量
  pull        将环境变量拉取到指定路径
  push        从指定路径推送环境变量
  attach      选择要附加配置组的环境组
  detach      选择要分离配置组的环境组

Flags:
  -a, --app string     应用唯一标识名称
  -g, --group string   要列出配置的组
  -p, --ptype string   要列出配置的进程类型
  -v, --version int    要查询对应版本的配置

Global Flags:
  -c, --config string       配置文件的路径 (default "~/.drycc/client.json")
  -h, --help[=true|false]   显示帮助信息

Use "drycc config [command] --help" for more information about a command.
```

当配置更改时，会自动创建并部署新版本。

您可以使用一个 `drycc config set` 命令设置多个环境变量，
或者使用 `drycc config push` 和本地 .env 文件。

```
$ drycc config set FOO=1 BAR=baz && drycc config pull
$ cat .env
FOO=1
BAR=baz
$ echo "TIDE=high" >> .env
$ drycc config push
Creating config... done, v4

=== yuppie-earthman
DRYCC_APP: yuppie-earthman
FOO: 1
BAR: baz
TIDE: high
```

它可以修改应用程序进程类型的环境变量。

```
$ drycc config set FOO=1 BAR=baz --ptype=web
```

它还可以修改环境组的环境变量。

```
$ drycc config set FOO1=1 BAR1=baz --group=web.env
```

然后将此环境变量组绑定到 web。

```
$ drycc config attach web web.env
```

当然，您也可以分离它。

```
$ drycc config detach web web.env
```

## 附加到后端服务 {#attach-to-backing-services}

Drycc 将数据库、缓存和队列等后端服务视为[附加资源][]。
附加使用环境变量执行。

例如，使用 `drycc config` 设置 `DATABASE_URL`，将
应用程序附加到外部 PostgreSQL 数据库。

```
$ drycc config set DATABASE_URL=postgres://user:pass@example.com:5432/db
=== peachy-waxworks
DATABASE_URL: postgres://user:pass@example.com:5432/db
```

可以使用 `drycc config unset` 执行分离。


## Buildpacks 缓存 {#buildpacks-cache}

使用 [Imagebuilder][] 的应用默认复用最新的镜像缓存，这可以加速需要获取第三方库的部署。Buildpack 通过写入缓存目录实现缓存。

### 清除缓存 {#clear-the-cache}

在应用根目录添加空的 `.clear-cache` 文件，下一次构建会收到 `--clear-cache` 参数：

```
$ touch .clear-cache
$ git add .clear-cache
$ git commit -m "Clear Drycc cache"
$ git push drycc # （如果远程名称不同请替换）
```

每次需要从空缓存开始时都必须包含该文件；希望重新使用缓存时删除它。

## 自定义健康检查 {#custom-health-checks}

默认情况下，Workflow 仅检查应用程序是否在其容器中启动。可以为应用程序配置健康检查探针来添加健康检查。健康检查基于 Kubernetes 容器探针实现，包含三种探针类型：`startup_probe`、`liveness_probe` 和 `readiness_probe`。每个探针都支持 `http_get`、`exec` 或 `tcp_socket` 检查类型。

### 探针类型 {#probe-types}

- **startup_probe**：指示容器内的应用程序是否已启动。在启动探针成功之前，会禁用其他探针；失败时会触发重启策略。

- **liveness_probe**：适用于可能进入异常状态且需要重启才能恢复的长时间运行应用。

- **readiness_probe**：适用于容器暂时无法处理请求但随后会自行恢复的场景。探测失败的容器会停止接收流量，但不会被重启。

### 检查类型 {#check-types}

- **http_get**：对容器执行 HTTP GET 请求。返回 200–399 状态码视为通过，需指定端口号。

- **exec**：在容器内执行命令。退出码为 0 视为通过，非零视为失败，需提供命令参数。

- **tcp_socket**：尝试与容器建立 TCP 套接字连接。连接成功则视为健康，需指定端口号。

可以使用 `drycc healthchecks set` 按进程类型配置健康检查。如果未指定进程类型，默认应用于 `web` 进程类型。

配置 HTTP GET 存活探针：

```
$ drycc healthchecks set liveness_probe http_get 80 --ptype web
Applying liveness_probe healthcheck... done

App:             peachy-waxworks
UUID:            afd84067-29e9-4a5f-9f3a-60d91e938812
Owner:           dev
Created:         2023-12-08T10:25:00Z
Updated:         2023-12-08T10:25:00Z
Healthchecks:
                 liveness_probe web http-get headers=[] path=/ port=80 delay=50s timeout=50s period=10s #success=1 #failure=3
```

如果应用程序依赖特定的请求头（如 `Host` 请求头）或根路径下的特定 URL 路径，也可以同时指定路径和 HTTP 请求头：

```
$ drycc healthchecks set liveness_probe http_get 80 \
    --path /welcome/index.html \
    --headers "X-Client-Version:v1.0,X-Foo:bar"
Applying liveness_probe healthcheck... done

App:             peachy-waxworks
UUID:            afd84067-29e9-4a5f-9f3a-60d91e938812
Owner:           dev
Created:         2023-12-08T10:25:00Z
Updated:         2023-12-08T10:25:00Z
Healthchecks:
                 liveness_probe web http-get headers=[X-Client-Version=v1.0] path=/welcome/index.html port=80 delay=50s timeout=50s period=10s #success=1 #failure=3
```

配置 `exec` 就绪探针：

```
$ drycc healthchecks set readiness_probe exec -- /bin/echo -n hello --ptype web
Applying readiness_probe healthcheck... done

App:             peachy-waxworks
UUID:            afd84067-29e9-4a5f-9f3a-60d91e938812
Owner:           dev
Created:         2023-12-08T10:25:00Z
Updated:         2023-12-08T10:25:00Z
Healthchecks:
                 readiness_probe web exec /bin/echo -n hello delay=50s timeout=50s period=10s #success=1 #failure=3
```

再次运行 `drycc healthchecks set` 即可覆盖已有探针。配置健康检查后也会影响应用的默认部署行为：Workflow 会等待新启动的 Pod 通过健康检查后再继续部署下一个 Pod。


## 自动部署 {#autodeploy}
默认情况下，更改配置、限制或健康检查等将触发部署。
如果您不想部署，可以禁用。

```
$ drycc autodeploy disable
```

要重新启用自动部署。
```
drycc autodeploy enable
```

您可以通过执行以下命令进行部署。
部署所有 ptype
```
drycc releases deploy

```
部署 web 进程类型，并支持 `--force` 选项强制部署。
```
drycc releases deploy web --force
```

## 自动回滚 {#autorollback}
默认情况下，部署失败将回滚到之前的成功版本。
如果您不想发生这种情况，可以禁用。

```
$ drycc autorollback disable
```

要重新启用自动回滚。
```
drycc autorollback enable
```

## 隔离应用程序 {#isolate-applications}

Workflow 支持使用 `drycc tags` 将应用程序隔离到一组节点上。

<aside class="docs-index-note" role="note">

**注意**

为了使用标签，您必须首先使用适当的节点标签启动集群。如果您没有这样做，标签命令将失败。通过阅读["将 Pod 分配给节点"][pods-to-nodes]了解更多。

</aside>

一旦您的节点配置了适当的标签选择器，使用 `drycc tags set` 将应用的进程类型限制到这些节点：

```
$ drycc tags set environ=prod --ptype=web -a peachy-waxworks
Applying tags... done

PTYPE    KEY        VALUE
web      environ    prod
```


[attached resources]: http://12factor.net/backing-services
[附加资源]: http://12factor.net/backing-services
[kubernetes-probes]: https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/#container-probes
[pods-to-nodes]: https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/
[release]: /topics/zh-cn-reference-guide-terms/#release
[router]:  /topics/zh-cn-understanding-workflow-components/#gateway
[stores config in environment variables]: http://12factor.net/config
[将配置存储在环境变量中]: http://12factor.net/config

[Imagebuilder]: /topics/zh-cn-understanding-workflow-components/#builder
