+++
title = "用户和注册"
description = "立即开始使用 Drycc"
+++

Workflow 使用 passport 组件来创建和授权用户。它可以配置 LDAP 认证；新账户通过 `https://drycc-passport.<platformDomain>` 上的 Passport Web 界面管理。

## 创建第一个管理员 {#create-the-first-administrator}

Workflow 安装程序使用 `passport.adminUsername` 和 `passport.adminPassword` 创建初始管理员。密码为空时，chart 会在首次安装时生成随机密码；请从 `drycc` 命名空间中的 `passport-creds` Secret（`admin-username` / `admin-password`）读取，或显式设置这两个值以便可重复安装。

默认注册模式为 `admin_only`（`controller.registrationMode`）。在此模式下，只有管理员添加时才会创建新账户；打开 `https://drycc-passport.<platformDomain>` 管理账户，或将注册模式设置为 `enabled` 以允许开放注册。参见[调整组件设置](/topics/zh-cn-managing-workflow-tuning-component-settings/#customizing-the-controller)。

## 登录到 Workflow {#login-to-workflow}

如果您已经有账户，请使用 `drycc login` 来针对 Drycc Workflow API 进行认证。在打开的浏览器窗口中完成登录；CLI 会等待授权完成，然后写入客户端配置。使用默认自签名平台证书时，请在 `drycc login` 时传入 `--ca-cert drycc-ca.crt` 或 `--insecure`（参见 [CLI TLS 证书校验](/topics/zh-cn-users-cli/#tls-certificate-verification)）。

```
$ drycc login https://drycc.example.com
Opening browser to https://drycc.example.com/v2/login/drycc/?key=4ccc81ee2dce4349ad5261ceffe72c71
Waiting for login... .o.Logged in as drycc
Configuration file written to /root/.drycc/client.json
```

## 从 Workflow 注销 {#logout-from-workflow}

使用 `drycc logout` 从现有控制器会话注销。

```
$ drycc logout
Logged out as drycc
```

## 验证您的会话 {#verify-your-session}

您可以通过运行 `drycc whoami` 来验证您的客户端配置。

```
$ drycc whoami
You are drycc at https://drycc.example.com
```

<aside class="docs-index-note" role="note">

**注意**

会话和客户端配置存储在 `~/.drycc/client.json` 文件中。

</aside>

[controller]: /topics/zh-cn-understanding-workflow-components/#controller
