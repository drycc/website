+++
title = "开发环境"
description = "本文档面向对直接在 Drycc 代码库上工作的开发者。"
+++

在本指南中，我们将引导您完成设置适合对大多数 Drycc 组件进行开发的开发环境的过程。

我们努力使 Drycc 组件的开发变得简单。然而，必然有几个移动部件和一些设置要求。我们欢迎任何自动化或简化此过程的建议。

<aside class="docs-index-note" role="note">

**注意**

Drycc 组件在共享的容器化开发镜像中构建和测试（Go 组件使用 `go-dev`，Python 组件使用 `python-dev`）。这样可以让本地工具版本与 CI 保持一致，并尽量减少工作站上的设置。

</aside>

如果您刚刚接触 Drycc 代码库，请寻找带有 [easy-fix][] 标签的 GitHub 问题。这些是更直接或低风险的问题，是熟悉 Drycc 的好方法。

## 先决条件 {#prerequisites}

为了成功编译和测试 Drycc 二进制文件以及构建 Drycc 组件的容器镜像，需要以下内容：

- [git][git]
- [Podman][podman]（在非 Linux 环境中，您还需要 [Podman Machine][machine]）
- GNU Make
- 用于部署到开发集群的 [kubectl][] 和 Helm
- 正在处理的组件所需的 Go 或 Python；请使用组件 `go.mod` 或 Dockerfile 中声明的版本

组件构建和测试通常通过仓库 `Makefile` 在共享的 `go-dev` / `python-dev` 容器镜像中运行。运行容器化目标时，请按照组件 `AGENTS.md` 设置 `DEV_REGISTRY` 和 `CODENAME`。

## Fork 仓库 {#fork-the-repository}

从 GitHub 开始，fork 您想要贡献的 Drycc 项目，然后在本地克隆该 fork：

```
$ git clone git@github.com:<username>/<component>.git
$ cd <component>
```

如果您要向您 fork 的上游仓库发出拉取请求，我们建议配置 Git，以便您可以轻松地将代码变基到上游仓库的主分支。最常见的方法是添加一个 `upstream` 远程：

```
$ git remote add upstream https://github.com/drycc/<component>.git
```

### 替代方案：使用 Pushurl Fork {#alternative-forking-with-a-pushurl}

许多 Drycc 贡献者更喜欢直接从 `drycc/<component>` 拉取，但推送到 `<username>/<component>`。如果该工作流程更适合您，您可以这样设置：

```
$ git clone git@github.com:drycc/<component>.git
$ cd <component>
$ git config remote.origin.pushurl git@github.com:<username>/<component>.git
```

在此设置中，获取和拉取代码将直接与上游仓库一起工作，而推送代码将向您的 fork 发送更改。这使得保持最新状态变得容易，同时进行更改然后发出拉取请求。

## 进行更改 {#make-your-changes}

设置好开发环境并 fork 和克隆了您想要处理的代码后，您可以开始进行更改。

## 测试更改 {#test-your-changes}

Drycc 组件每个都包含一套全面的自动化测试。请参阅[测试][]以获取运行测试的说明，包括共享的 `make test-style`、`make test-unit`、`make test` 目标以及组件的 E2E 套件。

## 部署更改 {#deploying-your-changes}

虽然编写和执行测试对于确保代码质量至关重要，但大多数贡献者还希望将更改部署到实时环境中，无论是使用这些更改还是进一步测试它们。本节的其余部分记录了在开发集群中运行官方发布的 Drycc 组件并用您的自定义替换其中任何一个的过程。

### 运行用于开发的 Kubernetes 集群 {#running-a-kubernetes-cluster-for-development}

要在本地或其他地方运行 Kubernetes 集群以支持您的开发活动，请参考 Drycc 安装说明[此处](/topics/zh-cn-quickstart-overview/)。

### 使用开发注册表 {#using-a-development-registry}

为了便于将包含您的更改的容器镜像部署到您的 Kubernetes 集群，您需要一个集群能够从中拉取镜像的容器注册表。导出组件 Makefile 使用的注册表主机和镜像前缀：

```
$ export DRYCC_REGISTRY=<registry host>[:port]
$ export IMAGE_PREFIX=<repository namespace>
```

某些 Makefile 还接受 `DEV_REGISTRY` / `CODENAME` 用于共享的构建/测试镜像。请使用您的 Kubernetes 节点可访问的注册表；[Docker Hub][dh] 或 [quay.io][quay] 等公共注册表和私有注册表都可以。

### 开发/部署工作流程 {#dev-deployment-workflow}

有了功能正常的 Kubernetes 集群和安装在其上的官方发布的 Drycc 组件，通过用包含您的更改的自定义构建镜像替换官方发布的组件，可以促进任何您已更改的 Drycc 组件的部署和进一步测试。大多数 Drycc 组件包括 Makefiles，其中包含专门旨在以最小摩擦促进此工作流程的目标。

一般情况下，此工作流程如下所示：

1. 使用 `git` 更新源代码并提交您的更改
2. 使用 `make build` 构建新的容器镜像
3. 使用 `make deploy` 使用更新的镜像重新启动组件

## 有用的命令 {#useful-commands}

一旦您的自定义 Drycc 组件已部署，以下是一些有用的命令，允许您检查集群并在必要时进行故障排除：

### 查看所有 Drycc Pods {#see-all-drycc-pods}

```
$ kubectl --namespace=drycc get pods
```

### 描述 Pod {#describe-a-pod}

这通常对故障排除处于待处理或崩溃状态的 pod 很有用：

```
$ kubectl --namespace=drycc describe pod <pod 名称>
```

### 尾随日志 {#tail-logs}

```
$ kubectl --namespace=drycc logs -f <pod 名称>
```

### Django Shell {#django-shell}

特定于 [drycc/controller][controller]

```
$ kubectl --namespace=drycc exec -it <pod 名称> -- python manage.py shell
```

有其他 Drycc 贡献者可能觉得有用的命令？给我们发 PR！

## 拉取请求 {#pull-requests}

对您的更改满意？分享它们！

请阅读[提交拉取请求](/topics/zh-cn-contribution-guidelines-submitting-a-pull-request/)。它包含了在提议对任何 Drycc 组件进行更改时应该做的事情的清单。

[easy-fix]: https://github.com/search?q=org%3Adrycc+label%3Aeasy-fix+is%3Aissue+is%3Aopen&type=issues
[git]: https://git-scm.com/
[shellcheck]: https://github.com/koalaman/shellcheck
[podman]: https://podman.io/
[machine]: https://podman.io/docs/installation#macos
[controller]: https://github.com/drycc/controller
[kubectl]: https://kubernetes.io/docs/reference/kubectl/
[测试]: /topics/zh-cn-contribution-guidelines-testing/
[fork]: https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/fork-a-repo
[quay]: https://quay.io/
[dh]: https://hub.docker.com/
