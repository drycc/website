+++
title = "Drycc Workflow 客户端 CLI"
description = "如何下载、安装 Drycc CLI 工具。"
+++

## Drycc Workflow 客户端 CLI {#drycc-workflow-client-cli}

Drycc 命令行界面 (CLI) 让您与 Drycc Workflow 交互。
使用 CLI 创建、配置和管理应用程序。

### Linux / macOS {#linux-macos}

使用以下命令为 Linux 或 macOS 安装 `drycc` 客户端：

```
$ curl -sfL https://drycc.dev/install-cli.sh | bash -
```

<aside class="docs-index-note" role="alert">

**注意**

中国大陆用户可以使用以下方法加速安装：

```
$ curl -sfL https://drycc.dev/install-cli.sh | INSTALL_DRYCC_MIRROR=cn bash -
```

</aside>

### Windows {#windows}

在 Windows 上，打开 PowerShell 并运行：

```powershell
> irm https://drycc.dev/install-cli.ps1 | iex
```

<aside class="docs-index-note" role="alert">

**注意**

中国大陆用户可以使用以下方法加速安装：

```powershell
> $env:INSTALL_DRYCC_MIRROR="cn"; irm https://drycc.dev/install-cli.ps1 | iex
```

</aside>

其他人请访问：https://github.com/drycc/workflow-cli/releases

安装程序将 `drycc` 二进制文件放在当前目录中，但您应该将其移动到 $PATH 中的某个位置：

```
$ sudo ln -fs $PWD/drycc /usr/local/bin/drycc
```

*或*：

```
$ sudo mv $PWD/drycc /usr/local/bin/drycc
```

通过运行 `drycc version` 检查您的工作：

```
$ drycc version
v1.10.2
```

将 workflow cli 更新到最新发布。
```
drycc update
```

<aside class="docs-index-note" role="note">

**注意**

请注意，随着新版本的发布，版本号可能会有所不同

</aside>
