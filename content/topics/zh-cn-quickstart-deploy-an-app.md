+++
title = "部署您的第一个应用"
description = "使用 drycc cli 部署应用程序。"
+++

## 确定平台域名和主机名值 {#determine-your-platform-domain-and-hostname-values}

Drycc Workflow 需要一个通配符 DNS 记录来动态映射应用名称到平台网关。

用户应该已经设置了 DNS 指向平台网关。在下面的示例中，`global.platformDomain` 为 `example.com`，因此 Controller 主机名为 `drycc.example.com`，应用主机名为 `proper-barbecue.example.com`。Controller 不会自动创建应用域名；在向应用发送流量之前，请使用 `drycc domains add` 添加域名。

## 登录到 Workflow {#login-to-workflow}

Workflow 使用 passport 组件创建和授权用户。如果您已经有账户，使用 `drycc login` 对 Drycc Workflow API 进行身份验证。在打开的浏览器窗口中完成登录；CLI 会等待授权完成，然后写入客户端配置。

```
$ drycc login https://drycc.example.com
Opening browser to https://drycc.example.com/v2/login/drycc/?key=4ccc81ee2dce4349ad5261ceffe72c71
Waiting for login... .o.Logged in as admin
Configuration file written to /root/.drycc/client.json
```

使用默认自签名平台证书时，请通过 `--ca-cert drycc-ca.crt` 提供平台 CA（参见 [CLI TLS 证书校验](/topics/zh-cn-users-cli/#tls-certificate-verification)），或添加 `--insecure`。ACME 和公共信任的外部证书都不需要这两个参数。

## 部署应用程序 {#deploy-an-application}

Drycc Workflow 支持三种不同类型的应用程序：Buildpacks、Dockerfiles 和容器镜像。我们的第一个应用程序是来自 [drycc/samples][samples] 仓库的简单 buildpack 应用。

请先添加 SSH 密钥（参见[用户和 SSH 密钥](/topics/zh-cn-users-ssh-keys/)），然后克隆示例并创建应用：

```
$ git clone https://github.com/drycc/samples.git
$ cd samples/buildpacks/python
$ drycc create proper-barbecue
Creating application... done, created proper-barbecue
Git remote drycc added
```

推送示例以构建并部署：

```
$ git push drycc main
...
-----> Done, proper-barbecue:v2 deployed to Workflow
```

为 web 进程类型添加主机名：

```
$ drycc domains add proper-barbecue.example.com --ptype=web -a proper-barbecue
Adding proper-barbecue.example.com to proper-barbecue... done
```

然后向应用发送请求。使用自签名平台证书时，可以信任平台 CA（`curl --cacert drycc-ca.crt ...`）或使用 `curl -k`；平台使用 ACME 或公共信任证书时请省略两者：

```
$ curl https://proper-barbecue.example.com
Powered by Drycc
Release v2 on proper-barbecue-v2-web-...
```

<aside class="docs-index-note" role="note">

**注意**

如果看到 404 错误，请确认使用 `--ptype=web` 添加了域名，并且主机名解析到平台网关。

</aside>

Workflow 的网关按主机名路由请求：`proper-barbecue.example.com` 转发到您的应用，而 `drycc.example.com` 转发到 Workflow API 服务。

## 更改应用程序配置 {#change-application-configuration}

接下来，让我们使用 CLI 更改一些配置。我们的示例应用构建为从环境读取配置。通过使用 `drycc config set` 我们可以更改应用程序的行为方式：

```
$ drycc config set POWERED_BY="Container Images + Kubernetes" -a proper-barbecue
Creating config... done
```

在幕后，Workflow 为您的应用程序创建了一个新发布，并使用 Kubernetes 提供零停机滚动部署到新发布！

验证我们的配置更改是否有效：

```
$ curl https://proper-barbecue.example.com
Powered by Container Images + Kubernetes
```

## 扩展您的应用程序 {#scale-your-application}

最后，让我们通过添加更多应用程序进程来扩展我们的应用程序。使用 CLI 您可以轻松添加和删除额外的进程来服务请求：

```
$ drycc scale web=2 -a proper-barbecue
Scaling processes... but first, coffee!
done in 36s

NAME                                RELEASE    STATE    PTYPE       STARTED
proper-barbecue-v18-web-rk644       v18        up       web         2023-12-08T03:09:25UTC
proper-barbecue-v18-web-0ag04       v18        up       web         2023-12-08T03:09:25UTC
```

恭喜！您已使用 Drycc Workflow 部署、配置和扩展了您的第一个应用程序。

## 进一步探索 {#going-further}

Drycc Workflow 可以做更多事情，试试 CLI：

<aside class="docs-index-note" role="alert">

**注意**

为了有权限推送应用，您必须在 Drycc Workflow 上为您的用户添加 SSH 密钥。
有关更多信息，请查看 [用户和 SSH 密钥](/topics/zh-cn-users-ssh-keys/) 和 [故障排除 Workflow](/topics/zh-cn-troubleshooting-workflow/)。

</aside>

* 使用 `drycc releases rollback -a proper-barbecue` 回滚到以前的发布。
* 使用 `drycc logs <pod>` 查看应用日志，或在 Grafana 中搜索日志。
* 尝试我们的其他示例应用程序，如：
    * [drycc/ruby-getting-started](https://github.com/drycc/ruby-getting-started)
    * [drycc/python-getting-started](https://github.com/drycc/python-getting-started)
    * [drycc/php-getting-started](https://github.com/drycc/php-getting-started)
* 阅读关于使用应用程序 [Buildpacks](/topics/zh-cn-applications-using-buildpacks/) 或 [Dockerfiles](/topics/zh-cn-applications-using-dockerfiles/)
* 加入我们的 [GitHub Discussions](https://github.com/orgs/drycc/discussions) 并与团队见面！

[samples]: https://github.com/drycc/samples
