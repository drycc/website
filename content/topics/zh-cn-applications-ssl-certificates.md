+++
title = "应用 SSL 证书"
description = "通过上传证书或自动证书管理为 Drycc 应用的自定义域名配置 HTTPS。"
+++

Drycc 的所有平台端点都通过 HTTPS 提供服务。应用 TLS 按应用配置：使用 `drycc tls auto enable` 启用自动证书管理，或为**自定义域名**使用 `drycc certs` 上传并附加证书。

<aside class="docs-index-note" role="note">

**注意**

平台证书由 `global.certificateIssuer` 控制（`selfSigned`、`acme` 或 `external`）。平台侧说明请参阅[系统要求](/topics/zh-cn-installing-workflow-system-requirements/#cert-manager)。本页命令管理应用域名的证书。

</aside>

## 概述 {#overview}

为自定义域名配置 SSL 包括：

1. 从证书颁发机构获取该域名的证书。
2. 使用 `drycc domains add` 将域名路由到应用。
3. 使用 `drycc certs add` 上传证书和私钥。
4. 使用 `drycc certs attach` 将证书附加到域名。

也可以使用 `drycc tls auto enable` 启用自动证书管理，由 Controller 通过 cert-manager 申请和续期证书。

## DNS 和域名配置 {#dns-and-domain-configuration}

将自定义域名添加到应用：

```
$ drycc domains add www.example.com --ptype=web -a foo
Adding www.example.com to foo... done
```

域名的 DNS 记录必须指向平台网关。参见[配置 DNS](/topics/zh-cn-managing-workflow-configuring-dns/)。

## 添加证书 {#add-a-certificate}

上传证书、中间证书和私钥：

```
$ drycc certs add example-com server.crt server.key -a foo
Adding SSL endpoint... done
www.example.com
```

<aside class="docs-index-note" role="note">

**注意**

证书名称只能包含小写字母（a-z）、数字（0-9）和连字符。

</aside>

Drycc 会检查证书并提取通用名称、主题备用名称 (SAN)、指纹和有效期。通配符证书和包含多个 SAN 的证书无需重复上传。

### 添加证书链 {#add-a-certificate-chain}

某些证书需要中间证书来建立信任链。将所有证书打包到一个文件中，站点证书放在最前面：

```
$ cat server.crt server.ca > server.bundle
$ drycc certs add example-com server.bundle server.key -a foo
Adding SSL endpoint... done
www.example.com
```

## 将证书附加到域名 {#attach-a-certificate-to-a-domain}

证书不会自动附加到域名：

```
$ drycc certs attach example-com example.com -a foo
```

每个证书可以附加到多个域名。删除关联：

```
$ drycc certs detach example-com example.com -a foo
```

## 查看证书 {#inspect-certificates}

```
$ drycc certs
NAME           COMMON-NAME    EXPIRES        SAN                 DOMAINS
example-com    example.com    14 Jan 2017    blog.example.com    example.com
```

查看单个证书的详细信息：

```
$ drycc certs info example-com -a foo
=== example-com Certificate
Common Name(s):     example.com
Expires At:         2017-01-14 23:57:57 +0000 UTC
Starts At:          2016-01-15 23:57:57 +0000 UTC
Fingerprint:        7A:CA:B8:50:FF:8D:EB:03:3D:AC:AD:13:4F:EE:03:D5:5D:EB:5E:37:51:8C:E0:98:F8:1B:36:2B:20:83:0D:C0
Subject Alt Name:   blog.example.com
Issuer:             /C=US/ST=CA/L=San Francisco/O=Drycc/OU=Engineering/CN=example.com
Subject:            /C=US/ST=CA/L=San Francisco/O=Drycc/OU=Engineering/CN=example.com

Connected Domains:  example.com
Owner:              admin-user
Created:            2016-01-28 19:07:41 +0000 UTC
Updated:            2016-01-30 00:10:02 +0000 UTC
```

## 自动证书管理 {#automated-certificate-management}

自动证书管理会请求 cert-manager 为应用域名签发和续期证书。平台签发模式必须为 `acme` 或 `selfSigned`；在 `external` 模式下，Controller 不创建 Issuer 或 Certificate，必须使用 `drycc certs` 上传证书。

启用：

```
$ drycc tls auto enable -a foo
Enabling certs-auto requests for foo... done
```

禁用：

```
$ drycc tls auto disable -a foo
Disabling certs-auto requests for foo... done
```

### 配置 ACME Issuer {#configure-the-acme-issuer}

当 `global.certificateIssuer=acme` 时，配置应用使用的 ACME 账户和服务器：

```
$ drycc tls issuer --server https://acme-v02.api.letsencrypt.org/directory \
    --email ops@example.com \
    -a foo
Adding issuer requests for foo... done
```

如果 CA 要求外部账户绑定，请添加 `--key-id` 和 `--key-secret`。默认值为 cert-manager 的 ACME 服务器和 `anonymous@cert-manager.io`。

当 `global.certificateIssuer=selfSigned` 时，Controller 会自动为每个应用创建自签名 Issuer，并忽略 ACME 账户设置。除非信任平台 CA，否则浏览器会告警；该模式适用于私有域名或基于 IP 的域名。

## 在网关上强制 HTTPS {#enforce-https-at-the-gateway}

将应用的所有明文 HTTP 请求重定向到 HTTPS：

```
$ drycc tls force enable -a foo
Enabling https-only requests for foo... done
```

禁用重定向：

```
$ drycc tls force disable -a foo
Disabling https-only requests for foo... done
```

## 查看 TLS 设置和事件 {#inspect-tls-settings-and-events}

```
$ drycc tls info -a foo
UUID:          5f2c1b0e-...
CertsAuto:     true
HTTPSEnforced: true
Issuer:
               Email:  ops@example.com
               Server: https://acme-v02.api.letsencrypt.org/directory
Events:
               Name:   foo
               Kind:   Issuer
               Type:   Ready
               Status: True
```

`Events` 包含 cert-manager 的 Issuer、Certificate 和 CertificateRequest 条件，是排查自动签发失败的首要位置。

## 删除证书 {#remove-a-certificate}

```
$ drycc certs remove example-com -a foo
Removing www.example.com... Done.
```

请先解除证书与域名的关联。删除仍被附加的证书会使这些域名没有可用证书。

## 更换证书 {#swap-certificates}

使用包含到期年份的证书名称，例如 `example-com-2025`。更换证书：

```
$ drycc certs detach example-com-2025 example.com -a foo
$ drycc certs attach example-com-2026 example.com -a foo
```

这样可以在一个域名上验证新证书，再逐步推广到其他应用。

## 故障排除 {#troubleshooting}

### 证书不受信任 {#untrusted-certificate}

如果证书被报告为不受信任，可能是它无法链接到浏览器信任的根 CA。如果证书由受信任的根签发，常见原因是缺少中间证书。请从 CA 下载中间证书，删除原证书，然后重新添加完整证书链。

### 证书未签发 {#certificate-not-issued}

使用 `drycc tls info` 查看 cert-manager 事件。常见原因包括：

- 域名没有解析到平台网关。
- 80 端口无法访问，导致 ACME HTTP-01 验证失败。
- 平台签发模式为 `external`，自动签发被禁用。
- ACME 账户或 EAB 凭据错误。

平台证书本身的问题请检查 `drycc` 命名空间中的 `drycc-tls` Certificate 和 Secret。

[RapidSSL]: https://www.rapidssl.com/
[platform-ssl]: https://gateway-api.sigs.k8s.io/guides/tls/
[root CAs]: https://www.mozilla.org/en-US/about/governance/policies/security-group/certs/included/
[intermediate certificates]: https://en.wikipedia.org/wiki/Intermediate_certificate_authority
