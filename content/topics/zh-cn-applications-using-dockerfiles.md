+++
title = "使用 Dockerfiles"
description = "使用 Dockerfile 将基于 Docker 的应用部署到 Drycc。"
+++

Drycc 支持通过 Dockerfiles 部署应用程序。[Dockerfile][] 自动化了制作 [容器镜像][] 的步骤。
Dockerfiles 非常强大，但需要额外的工作来定义您的确切应用程序运行时环境。

## 添加 SSH 密钥 {#add-ssh-key}

对于通过 `git push` 的基于 **Dockerfile** 的应用程序部署，Drycc Workflow 通过 SSH 密钥识别用户。SSH 密钥被推送到平台，并且必须对每个用户唯一。

- 请参阅 [此文档](/topics/zh-cn-users-ssh-keys/#generate-an-ssh-key) 以获取生成 SSH 密钥的说明。

- 运行 `drycc keys add` 将您的 SSH 密钥上传到 Drycc Workflow。

```
$ drycc keys add ~/.ssh/id_drycc.pub
Uploading id_drycc.pub to drycc... done
```

阅读有关添加/删除 SSH 密钥的更多信息 [此处](/topics/zh-cn-users-ssh-keys/#adding-and-removing-ssh-keys)。


## 准备应用程序 {#prepare-an-application}

如果您没有现有应用程序，您可以克隆演示 Dockerfile 工作流的示例应用程序。

```
$ git clone https://github.com/drycc/samples.git
$ cd samples/dockerfile/python
```


### Dockerfile 要求 {#dockerfile-requirements}

为了部署 Dockerfile 应用程序，它们必须符合以下要求：

* Dockerfile 必须使用 `EXPOSE` 指令来公开恰好一个端口。
* 该端口必须监听 HTTP 连接。
* Dockerfile 必须使用 `CMD` 指令来定义将在容器内运行的默认进程。
* 容器镜像必须包含 [bash](https://www.gnu.org/software/bash/) 来运行进程。

<aside class="docs-index-note" role="note">

**注意**

请注意，如果您使用任何类型的私有注册表（`gcr` 或其他），应用程序环境必须包含与 `EXPOSE` 端口匹配的 `$PORT` 配置变量，例如：`drycc config set PORT=5000`。有关更多信息，请参阅 [配置注册表](/topics/zh-cn-installing-workflow-configuring-registry/#configuring-off-cluster-private-registry)。

</aside>


## 创建应用程序 {#create-an-application}

使用 `drycc create` 在 [Controller][] 上创建应用程序。

```
$ drycc create
Creating application... done, created folksy-offshoot
Git remote drycc added
```


## 推送部署 {#push-to-deploy}

使用 `git push` 部署应用程序（请使用示例仓库的分支名，此处为 `main`）：

```
$ git push drycc main
...
-----> Building Docker image
-----> Pushing image to the platform registry
       Launching... done, v2

       folksy-offshoot deployed to Drycc
       https://folksy-offshoot.example.com

       To learn more, use `drycc help` or visit https://drycc.dev
```

在请求应用之前添加应用域名：

```
$ drycc domains add folksy-offshoot.example.com --ptype=web -a folksy-offshoot
$ curl https://folksy-offshoot.example.com
<h1>Powered by Drycc</h1>
```

平台使用默认自签名证书时请使用 `curl --cacert drycc-ca.crt`（或 `-k`）；使用 ACME 或公共信任证书时请省略该参数。

因为检测到 Dockerfile 应用程序，`web` 进程类型在首次部署时自动扩展到 1。

使用 `drycc scale web=3` 将 `web` 进程增加到 3，例如。直接扩展进程类型会更改运行该进程的 [容器][container] 数量。

## 容器构建参数 {#container-build-arguments}

Drycc 从应用根目录的 `.build-arg` 文件读取并传递 [Docker 构建参数][build-args]。每行是一个 `KEY=VALUE` 对：

```
$ cat .build-arg
POWERED_BY=Workflow
```

也可以在 `.drycc/*.toml` 清单的 `build.arg` 中按进程类型声明：

```toml
ptype = "web"

[build]
docker = "Dockerfile"

[build.arg]
POWERED_BY = "Workflow"
```

然后在 Dockerfile 中使用该参数：

```
ARG POWERED_BY
RUN echo "Powered by $POWERED_BY" > /etc/motd
```

只有写入 `.build-arg` 或 `.drycc` 的值会传递给构建；使用 `drycc config set` 设置的应用环境变量不会自动转发。

[build-args]: https://docs.docker.com/engine/reference/commandline/build/#set-build-time-variables---build-arg
[container]: /topics/zh-cn-reference-guide-terms/#container
[controller]: /topics/zh-cn-understanding-workflow-components/#controller
[Dockerfile]: https://docs.docker.com/reference/builder/
[Docker Image]: https://docs.docker.com/introduction/understanding-docker/
[CMD instruction]:  https://docs.docker.com/reference/builder/#cmd
[Procfile]: https://devcenter.heroku.com/articles/procfile

[容器镜像]: /topics/zh-cn-reference-guide-terms/#container
