+++
title = "域名和路由"
description = "通过域名使您的应用可访问。"
+++

应用不会自动获得默认域名。使用 `drycc domains` 将主机名添加到应提供流量的进程类型（通常是 `web`）：

```
$ drycc domains add proper-barbecue.example.com --ptype=web -a proper-barbecue
Adding proper-barbecue.example.com to proper-barbecue... done
```

该主机名通过按域名的监听器附加到应用的 Gateway，Controller 使用应用证书或自动签发的证书提供 HTTPS。自动证书管理和上传证书请参阅 [SSL 证书](/topics/zh-cn-applications-ssl-certificates/)。

## 配置 DNS {#configure-dns}

将域名指向平台网关。如果域名是平台域名的子域名，通配符 `*.<platformDomain>` 记录已经覆盖它。对于自定义域名，请创建指向网关主机名的 `CNAME` 记录或指向网关地址的 `A` 记录：

```
$ dig proper-barbecue.example.com
[...]
;; ANSWER SECTION:
proper-barbecue.example.com.    300    IN    A    203.0.113.10
```

负载均衡器和节点 IP 选项请参阅[配置 DNS](/topics/zh-cn-managing-workflow-configuring-dns/)。

<aside class="docs-index-note" role="note">

**注意**

为根域名设置 CNAME 可能会导致问题。将 @ 记录设置为 CNAME 会导致所有流量都转到其他域名，包括邮件和 SOA（"start-of-authority"）记录。强烈建议您将子域名绑定到应用程序，但是您可以通过将 @ 记录指向负载均衡器（如果有）的地址来解决这个问题。

</aside>

## 管理路由 {#manage-routing}

使用 `drycc routing` 通过平台网关控制应用程序的可访问性：

禁用路由使应用程序无法从外部访问（但仍可通过 Kubernetes Service 在内部访问）：

```
$ drycc routing disable -a proper-barbecue
Disabling routing for proper-barbecue... done
```

重新启用路由以恢复外部访问：

```
$ drycc routing enable -a proper-barbecue
Enabling routing for proper-barbecue... done
```

[gateway]: /topics/zh-cn-understanding-workflow-components/#gateway
[service]: /topics/zh-cn-reference-guide-terms/#service
