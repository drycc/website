+++
title = "使用 Buildpacks"
description = "Buildpacks 概述，负责将部署的代码转换为 slug，然后可以在容器上执行。"
+++

Drycc 支持通过 [Cloud Native Buildpacks](https://buildpacks.io/) 部署应用程序。如果您想遵循 [cnb 的文档](https://buildpacks.io/docs/) 来构建应用程序，Cloud Native Buildpacks 会很有用。

## 添加 SSH 密钥 {#add-ssh-key}

对于通过 `git push` 的基于 **Buildpack** 的应用程序部署，Drycc Workflow 通过 SSH 密钥识别用户。SSH 密钥被推送到平台，并且必须对每个用户唯一。

- 请参阅 [此文档](/topics/zh-cn-users-ssh-keys/#generate-an-ssh-key) 以获取生成 SSH 密钥的说明。

- 运行 `drycc keys add` 将您的 SSH 密钥上传到 Drycc Workflow。

```
$ drycc keys add ~/.ssh/id_drycc.pub
Uploading id_drycc.pub to drycc... done
```

阅读有关添加/删除 SSH 密钥的更多信息 [此处](/topics/zh-cn-users-ssh-keys/#adding-and-removing-ssh-keys)。

## 准备应用程序 {#prepare-an-application}

如果您没有现有应用程序，您可以克隆演示 Heroku Buildpack 工作流的示例应用程序。

```
$ git clone https://github.com/drycc/samples.git
$ cd samples/buildpacks/python
```


## 创建应用程序 {#create-an-application}

使用 `drycc create` 在 [Controller][] 上创建应用程序。

```
$ drycc create
Creating application... done, created skiing-keypunch
Git remote drycc added
```


## 推送以部署 {#push-to-deploy}

使用 `git push` 部署应用程序（请使用示例仓库的分支名，此处为 `main`）：

```
$ git push drycc main
...
---> Building with Cloud Native Buildpacks
---> Python Buildpack
...
---> Done, skiing-keypunch:v2 deployed to Workflow

To ssh://git@drycc.<your-domain>:2222/skiing-keypunch.git
 * [new branch]      main -> main
```

在请求应用之前添加应用域名：

```
$ drycc domains add skiing-keypunch.example.com --ptype=web -a skiing-keypunch
$ curl https://skiing-keypunch.example.com
Powered by Drycc
Release v2 on skiing-keypunch-v2-web-...
```

平台使用默认自签名证书时请使用 `curl --cacert drycc-ca.crt`（或 `-k`）；使用 ACME 或公共信任证书时请省略该参数。

Drycc 会自动检测 buildpack 应用，并在首次部署时将 `web` 进程类型扩展到 1。

使用 `drycc scale web=3` 将 `web` 进程增加到 3，例如。

## 包含的 Buildpacks {#included-buildpacks}

为方便起见，Drycc 捆绑了许多 buildpacks：

 * [Go Buildpack][]
 * [Java Buildpack][]
 * [Nodejs Buildpack][]
 * [PHP Buildpack][]
 * [Python Buildpack][]
 * [Ruby Buildpack][]
 * [Rust Buildpack][]

Drycc 将循环遍历每个 buildpack 的 `bin/detect` 脚本以匹配您推送的代码。

## 使用自定义构建器 {#using-a-custom-builder}

平台构建器是默认值。要使用不同的 CNB 构建器镜像，请在应用根目录的 `project.toml` 中声明：

```toml
[build]
builder = "registry.example.com/custom/buildpacks:latest"
```

也支持 `[io.buildpacks] builder = "..."` 形式。构建器引用必须是单个镜像名称。工作区中的 `.pack-builder` 文件会被忽略，永远不会读取。

`project.toml` 中的外部 buildpack 声明（`build.buildpacks`）会在 pack 运行前被拒绝；可用的 buildpack 由所选构建器镜像定义。

## 使用私有仓库 {#using-private-repositories}

需要从私有仓库获取依赖的 buildpack 可以使用 `SSH_KEY` 环境变量。将其设置为具有访问权限的私钥，可以是文件路径或原始密钥材料：

```
$ drycc config set SSH_KEY=/home/user/.ssh/id_rsa
$ drycc config set SSH_KEY="""-----BEGIN RSA PRIVATE KEY-----
(...)
-----END RSA PRIVATE KEY-----"""
```

密钥会挂载到构建环境，但不会覆盖构建器镜像。

## 构建器选择器 {#builder-selection}

构建项目的哪种方式符合以下原则：

- 如果项目中存在 Dockerfile，堆栈使用 `container`
- 如果项目中存在 Procfile，堆栈使用 `buildpack`
- 如果两者都存在，默认使用 `container`
- 您也可以设置 `DRYCC_STACK` 为 `container` 或 `buildpack` 来确定使用哪种堆栈。


[controller]: /topics/zh-cn-understanding-workflow-components/#controller
[builder]: /topics/zh-cn-understanding-workflow-components/#builder
[Go Buildpack]: https://github.com/drycc/pack-images/tree/main/buildpacks/go
[Java Buildpack]: https://github.com/drycc/pack-images/tree/main/buildpacks/java
[Nodejs Buildpack]: https://github.com/drycc/pack-images/tree/main/buildpacks/node
[PHP Buildpack]: https://github.com/drycc/pack-images/tree/main/buildpacks/php
[Python Buildpack]: https://github.com/drycc/pack-images/tree/main/buildpacks/python
[Ruby Buildpack]: https://github.com/drycc/pack-images/tree/main/buildpacks/ruby
[Rust Buildpack]: https://github.com/drycc/pack-images/tree/main/buildpacks/rust
[Cloud Native Buildpacks]: https://buildpacks.io/
[GitHub settings]: https://github.com/settings/ssh
