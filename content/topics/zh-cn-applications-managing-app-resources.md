+++
title = "管理应用 addon"
description = "了解如何查看 addon 目录、通过 TOML 创建 addon、读取连接凭据以及从 Drycc 应用中移除 addon。"
+++

**addon** 是 Drycc 为应用提供的托管后端服务，例如数据库、缓存或消息队列。addon 通过基于 Crossplane 的 addon 平台和 provider（例如 [drycc-addons/provider-helm](https://github.com/drycc-addons/provider-helm)）按应用管理：Controller 为每个实例创建一个命名空间级复合资源，provider 负责提供后端服务并发布连接 Secret。

## 浏览 addon 目录 {#browse-the-addon-catalog}

列出平台目录中可用的 addon 类：

```
$ drycc addons classes
NAME       KIND       DESCRIPTION
generic    Generic    Generic application workload — deploy any container image with platform-enforced resource limits and optional persistent storage
valkey     Valkey     Valkey high-performance in-memory data structure store
```

查看某个类的计划和可配置字段：

```
$ drycc addons classes valkey
```

详细输出是一个 TOML 文档，包含类的 `name`、`description`、`kind`、`storage_model` 以及 `plans` 列表。每个计划列出默认值、覆盖值以及创建或更新时允许设置的参数路径。

## 列出应用已附加的 addon {#list-addons-attached-to-an-application}

```
$ drycc addons list -a peachy-waxworks
NAME          KIND       PLAN
my-valkey     Valkey     micro
```

直接运行 `drycc addons` 与使用 `list` 子命令效果相同。

## 创建或更新 addon {#create-or-update-an-addon}

addon 通过应用 TOML 文件创建和更新。文件包含实例名称和原始 Controller API 负载：

```toml
name = "my-valkey"
kind = "valkey"
plan = "micro"

[parameters]
```

应用该文件：

```
$ drycc addons apply addon.toml -a peachy-waxworks
Applying addon my-valkey to peachy-waxworks... done
```

- `name` 是 addon 实例名称，在同一应用内必须唯一。
- `kind` 从 `drycc addons classes` 中选择一个 addon 类。
- `plan` 选择该类的一个计划。
- `parameters` 包含计划相关设置，只接受所选计划允许的字段。

对已存在的实例再次应用文件会更新该实例。addon 的 kind 在创建后不能更改。

## 查看 addon 详情 {#view-addon-details}

```
$ drycc addons info my-valkey -a peachy-waxworks
name = "my-valkey"
kind = "Valkey"
plan = "micro"
multiplier = 1

[parameters]
```

输出是有效的 TOML，可以保存、编辑后再次应用。`multiplier`、`created` 和 `updated` 等只读字段会被 `apply` 忽略。

## 读取连接凭据 {#read-connection-credentials}

```
$ drycc addons conn my-valkey -a peachy-waxworks
KEY          VALUE
host         valkey-my-valkey.peachy-waxworks.svc
port         6379
```

连接值来自 addon 生成的 Secret。可通过 `drycc config set` 将其注入应用，例如：

```
$ drycc config set VALKEY_URL=redis://valkey-my-valkey.peachy-waxworks.svc:6379 -a peachy-waxworks
```

## 移除 addon {#remove-an-addon}

```
$ drycc addons remove my-valkey -a peachy-waxworks
Removing addon my-valkey from peachy-waxworks... done
```

移除 addon 会删除其自定义资源及其拥有的资源，包括连接 Secret。请先取消引用该 addon 的应用配置。

## 相关主题 {#related-topics}

- [配置应用](/topics/zh-cn-applications-managing-app-configuration/)：将连接值注入为环境变量。
- [应用间通信](/topics/zh-cn-applications-inter-app-communication/)：直接访问集群内 Service。
- [管理应用卷](/topics/zh-cn-applications-managing-app-volumes/)：持久化文件存储。
