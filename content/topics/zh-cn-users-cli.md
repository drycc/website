+++
title = "Drycc Workflow 命令行界面"
description = "如何下载、安装和开始使用 Drycc CLI。Drycc CLI 曾经是 Drycc Toolbelt 的一部分。"
+++

Drycc Workflow 命令行界面 (CLI) 或客户端允许您与 Drycc Workflow 进行交互。

## 安装 {#installation}

使用以下命令为 Linux 或 Mac OS X 安装最新的 `drycc` 客户端：
    $ curl -sfL https://drycc.dev/install-cli.sh | bash -

安装程序将 `drycc` 放在当前目录中，但您应该将其移动到 $PATH 中的某个位置：

```
$ ln -fs $PWD/drycc /usr/local/bin/drycc
```

## 获取帮助 {#getting-help}

Drycc 客户端为每个命令提供了全面的文档。使用 `drycc help` 来探索可用的命令：

```
$ drycc help
The Drycc command-line client issues API calls to a Drycc controller

Usage:
  drycc [command]

Shortcut Commands:
  login        Authenticate against a controller
  logout       Clear the current user session
  whoami       Display the current user
  create       Create a new application
  destroy      Destroy an application
  info         View info about an application
  open         Open the application in a browser
  run          Run a command in an ephemeral app container
  ...

Additional Commands:
  apps         Manage applications used to provide services
  addons       Manage addons for your applications
  auth         Manage authentication
  config       Manage environment variables that define app config
  ...

Flags:
  -c, --config string       Path to configuration file (default "~/.drycc/client.json")
  -h, --help[=true|false]   Display help information

Use "drycc [command] --help" for more information about a command.
```

要获取子命令的帮助，请使用 `drycc help [subcommand]`：

```
$ drycc help apps
Manage applications used to provide services

Usage:
  drycc apps [flags]
  drycc apps [command]

Available Commands:
  create      Create a new application
  list        List accessible applications
  info        View info about an application
  quota       View resource quota for an application
  open        Open the application in a browser
  run         Run a command in an ephemeral app container
  archive     Archive an application
  unarchive   Unarchive an application
  destroy     Destroy an application
  transfer    Transfer app to another workspace

Flags:
  -l, --limit int   Maximum number of results to display

Global Flags:
  -c, --config string       Path to configuration file (default "~/.drycc/client.json")
  -h, --help[=true|false]   Display help information

Use "drycc apps [command] --help" for more information about a command.
```

## Workspace commands {#workspace-commands}

Drycc 使用基于工作空间的协作。使用 `drycc help workspaces` 管理工作空间成员、邀请和角色。角色、邀请和应用数量限制请参阅[工作空间与访问控制](/topics/zh-cn-users-workspaces/)。



```
$ drycc help workspaces
Manage workspaces

Usage:
  drycc workspaces [flags]
  drycc workspaces [command]

Available Commands:
  list        Lists workspaces for current user
  create      Create a workspace
  info        Print information about a workspace
  delete      Delete a workspace
  invite      Invite a user to a workspace
  remove      Remove a user from a workspace
  switch      Switch the default workspace
  update      Update a member's role and/or alerts in a workspace

Use "drycc workspaces [command] --help" for more information about a command.
```

## 命令参考 {#command-reference}

命令按管理的资源分组。每个命令都支持 `--help`，大多数应用命令支持 `--app` / `-a`。

| 分组 | 命令 | 文档 |
|------|------|------|
| 应用 | `apps`、`builds`、`releases`、`ps`、`pts`、`scale`、`git` | [部署应用](/topics/zh-cn-applications-deploying-apps/)、[管理应用进程](/topics/zh-cn-applications-managing-app-processes/) |
| 配置 | `config`、`limits`、`labels`、`tags`、`timeouts`、`lifecycles`、`healthchecks`、`autodeploy`、`autorollback`、`autoscale` | [配置应用](/topics/zh-cn-applications-managing-app-configuration/)、[管理应用元数据和钩子](/topics/zh-cn-applications-managing-app-metadata/) |
| 网络 | `domains`、`certs`、`tls`、`routing`、`gateways`、`services`、`routes` | [域名和路由](/topics/zh-cn-applications-domains-and-routing/)、[SSL 证书](/topics/zh-cn-applications-ssl-certificates/)、[管理应用网关](/topics/zh-cn-applications-managing-app-gateway/) |
| 存储和服务 | `volumes`、`addons`、`registry` | [管理应用卷](/topics/zh-cn-applications-managing-app-volumes/)、[管理应用 addon](/topics/zh-cn-applications-managing-app-resources/) |
| 协作 | `workspaces`、`tokens`、`keys` | [工作空间与访问控制](/topics/zh-cn-users-workspaces/)、[SSH 密钥](/topics/zh-cn-users-ssh-keys/) |

## Token 命令 {#token-commands}

API token 用于认证 Prometheus、CI 任务等非交互式客户端。创建 token：

```
$ drycc tokens add prometheus
```

token 值只显示一次，请立即复制。列出当前 Controller 可见的 token，并按 UUID 删除：

```
$ drycc tokens list
UUID                                    OWNER    ALIAS        KEY    CREATE                 UPDATED
34103c3b-077e-4e37-a9ad-29ba4324ad8b    admin    prometheus   ...    2025-01-10T09:00:00Z   2025-01-10T09:00:00Z

$ drycc tokens remove 34103c3b-077e-4e37-a9ad-29ba4324ad8b
```

非交互式 CLI 会话可通过 `DRYCC_TOKEN` 和 `DRYCC_ENDPOINT` 使用 token。Prometheus 抓取示例请参阅[管理应用指标](/topics/zh-cn-applications-managing-app-metrics/)。

## 支持多个配置文件 {#support-for-multiple-profiles}

CLI 从默认的 `client` 配置文件读取，该文件位于您工作站上的 `$HOME/.drycc/client.json`。

通过设置 `$DRYCC_PROFILE` 环境变量或使用 `-c` 标志，可以轻松在多个 Drycc Workflow 安装或用户之间切换。

设置 `$DRYCC_PROFILE` 选项有两种方法。

1. json 配置文件的路径。
2. 配置文件名称。如果您将配置文件设置为仅名称，它将与默认配置文件一起保存，在 `$HOME/.drycc/<name>.json` 中。

如果平台使用默认的自签名证书，请使用 `--ca-cert` 信任平台证书（推荐），或加上 `--insecure` 并在浏览器中接受证书警告。使用 ACME 或公共信任的 external 证书的集群不需要这两个操作。参见 [TLS 证书校验](#tls-certificate-verification)。

示例：

```
$ DRYCC_PROFILE=production drycc login https://drycc.production.com
...
Opening browser to https://drycc.production.com/v2/login/drycc/?key=4ccc81ee2dce4349ad5261ceffe72c71
Waiting for login... .o.Logged in as drycc
Configuration file written to /home/testuser/.drycc/production.json
$ DRYCC_PROFILE=~/config.json drycc login https://drycc.example.com --insecure
...
Opening browser to https://drycc.example.com/v2/login/drycc/?key=4ccc81ee2dce4349ad5261ceffe72c71
Waiting for login... .o.Logged in as drycc
Configuration file written to /home/testuser/config.json
```

配置标志的工作方式与 `$DRYCC_PROFILE` 相同并覆盖它：

```
$ drycc whoami -c ~/config.json
You are drycc at https://drycc.example.com
```

## TLS 证书校验 {#tls-certificate-verification}

平台始终提供 HTTPS。未写协议的 Controller URL 默认使用 `https://`，旧配置或 `DRYCC_ENDPOINT` 中的 `http://` 会自动升级。当 `CERTIFICATE_ISSUER` 为 `selfSigned`（私有集群默认值）时，应信任平台证书而不是关闭校验：

{% raw %}
```
$ kubectl -n drycc get secret drycc-tls \
    -o go-template='{{index .data "tls.crt" | base64decode}}' > drycc-ca.crt
$ drycc login https://drycc.<your-domain> --ca-cert drycc-ca.crt
```
{% endraw %}

`--ca-cert` 会保持证书校验，并把 CA 路径写入客户端配置，后续命令自动使用。CI 或环境变量模式可设置 `DRYCC_CA_CERT` 指向同一文件。

如果无法获取证书，可用 `--insecure` 跳过校验（配置中记录 `ssl_verify: false`）：

```
$ drycc login https://drycc.<your-domain> --insecure
```

优先使用 `--ca-cert`：`--insecure` 会失去对中间人攻击的防护。ACME（`CERTIFICATE_ISSUER=acme`）和公共信任的外部证书都不需要这两个参数。

## 环境变量 {#environment-variables}

| 变量 | 用途 |
| --- | --- |
| `DRYCC_PROFILE` | 客户端配置文件的路径或名称。 |
| `DRYCC_TOKEN` | 非交互使用的原始 Controller token，需同时设置 `DRYCC_ENDPOINT`。 |
| `DRYCC_ENDPOINT` | 非交互使用的 Controller URL，需同时设置 `DRYCC_TOKEN`。 |
| `DRYCC_WORKSPACE` | 非交互使用的默认工作空间。 |
| `DRYCC_SSL_VERIFY` | `true`/`false`；`false` 跳过 TLS 校验（等价于 `--insecure`）。 |
| `DRYCC_CA_CERT` | 用于校验控制器的 PEM CA 文件路径。 |
| `DRYCC_RESPONSE_LIMIT` | 列表命令的默认结果数量。 |
| `DRYCC_USER` | 非交互模式下 `drycc whoami` 显示的用户名。 |

`DRYCC_TOKEN` 与 `DRYCC_ENDPOINT` 只要设置了其中一个，另一个也必须设置；环境变量设置优先于配置文件且为只读。

## 语言 {#language}

命令帮助和运行期输出支持英文（en_US）和简体中文（zh_CN）。CLI 遵循标准 locale 变量（`LC_ALL`、`LC_MESSAGES`、`LANG`），不支持的语言会回退到英文：

```
$ LANG=zh_CN.UTF-8 drycc apps list --help
$ LANG=zh_CN.UTF-8 drycc login https://drycc.<your-domain> --insecure
```

## 代理支持 {#proxy-support}

如果您的工作站使用代理来访问集群所在的网络，请设置 `http_proxy` 或 `https_proxy` 环境变量以启用代理支持：

```
$ export http_proxy="http://proxyip:port"
$ export https_proxy="http://proxyip:port"
```

<aside class="docs-index-note" role="note">

**注意**

对于本地 Minikube 集群，通常不需要配置代理。

</aside>

## CLI 插件 {#cli-plugins}

插件允许开发人员扩展 Drycc 客户端的功能，添加新命令或功能。

如果指定了未知命令，客户端将尝试将命令作为破折号分隔的命令执行。在这种情况下，`drycc resource:command` 将执行 `drycc-resource` 并使用参数列表 `command`。完整形式：

```
$ # 以下两个命令相同
$ drycc accounts list
$ drycc-accounts list
```

命令后的任何标志也将作为参数发送到插件：

```
$ # 以下两个命令相同
$ drycc accounts list --debug
$ drycc-accounts list --debug
```

但命令前的标志不会：

```
$ # 以下两个命令相同
$ drycc --debug accounts list
$ drycc-accounts list
```
