+++
title = "Controller API v2.3"
description = "这是 Controller 的 v2.3 REST API。"
+++

## 新功能 {#what-s-new}

- 应用属于工作空间。客户应用请求按工作空间角色授权，应用创建、转移、归档和配额都与工作空间相关。
- 通过 services、gateways 和 routes 端点管理 Gateway API 资源。
- Addon 类和实例通过 `/v2/addon-classes/` 和 `/v2/apps/{name}/addons/` 端点管理，后端为 Crossplane addon 平台。
- 应用 TLS 遵循平台 `certificateIssuer` 模式（`selfSigned`、`acme` 或 `external`），并暴露 cert-manager 事件。
- `/v2/apps/{name}/logs` 返回 `log data` 等普通字符串，而不是 `b'log data'`。
- 应用级权限端点已移除；请通过工作空间管理访问权限。


## 认证 {#authentication}

### 注册新用户 {#register-a-new-user}

示例请求：

```
POST /v2/auth/register/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json

{
    "username": "test",
    "password": "opensesame",
    "email": "test@example.com"
}
```

可选参数：

```
{
    "first_name": "test",
    "last_name": "testerson"
}
```

示例响应：

```
HTTP/1.1 201 CREATED
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "id": 1,
    "last_login": "2014-10-19T22:01:00.601Z",
    "is_superuser": true,
    "username": "test",
    "first_name": "test",
    "last_name": "testerson",
    "email": "test@example.com",
    "is_staff": true,
    "is_active": true,
    "date_joined": "2014-10-19T22:01:00.601Z",
    "groups": [],
    "user_permissions": []
}
```

### 登录 {#log-in}

示例请求：

```
POST /v2/auth/login/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json

{"username": "test", "password": "opensesame"}
```

示例响应：

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{"token": "abc123"}
```

### 注销账户 {#cancel-account}

示例请求：

```
DELETE /v2/auth/cancel/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 204 NO CONTENT
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
```

### 我是谁 {#who-am-i}

示例请求：

```
GET /v2/auth/whoami/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "id": 1,
    "last_login": "2014-10-19T22:01:00.601Z",
    "is_superuser": true,
    "username": "test",
    "first_name": "test",
    "last_name": "testerson",
    "email": "test@example.com",
    "is_staff": true,
    "is_active": true,
    "date_joined": "2014-10-19T22:01:00.601Z",
    "groups": [],
    "user_permissions": []
}
```

### 重新生成令牌 {#regenerate-token}

> **注意**
>
> 此命令可能需要管理员权限

示例请求：

```
POST /v2/auth/tokens/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

可选参数：

```
{
    "username" : "test"
    "all" : "true"
}
```

示例响应：

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{"token": "abc123"}
```

### 修改密码 {#change-password}

示例请求：

```
POST /v2/auth/passwd/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123

{
    "password": "foo",
    "new_password": "bar"
}
```

可选参数：

```
{"username": "testuser"}
```

> **注意**
>
> 使用 `username` 参数需要管理员权限，并使 `password` 参数可选。

示例响应：

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
```

## 应用 {#applications}

### 列出所有应用 {#list-all-applications}

应用在工作空间内列出。通过查询参数传入工作空间名称。

示例请求：

```
GET /v2/apps?workspace=exampleworkspace HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "count": 1,
    "next": null,
    "previous": null,
    "results": [
        {
            "created": "2014-01-01T00:00:00UTC",
            "id": "example-go",
            "uid": 1,
            "archived": false,
            "workspace": "exampleworkspace",
            "structure": {},
            "updated": "2014-01-01T00:00:00UTC",
            "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75"
        }
    ]
}
```

### 创建应用 {#create-an-application}

示例请求：

```
POST /v2/apps/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123
```

可选参数：

```
{"id": "example-go"}
```

示例响应：

```
HTTP/1.1 201 CREATED
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "created": "2014-01-01T00:00:00UTC",
    "id": "example-go",
    "uid": 1,
    "archived": false,
    "workspace": "exampleworkspace",
    "structure": {},
    "updated": "2014-01-01T00:00:00UTC",
    "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75"
}
```

### 销毁应用 {#destroy-an-application}

示例请求：

```
DELETE /v2/apps/example-go/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 204 NO CONTENT
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
```

### 列出应用详情 {#list-application-details}

示例请求：

```
GET /v2/apps/example-go/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "created": "2014-01-01T00:00:00UTC",
    "id": "example-go",
    "uid": 1,
    "archived": false,
    "workspace": "exampleworkspace",
    "structure": {},
    "updated": "2014-01-01T00:00:00UTC",
    "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75"
}
```

### 将应用转移到其他工作空间 {#transfer-an-application-to-another-workspace}

更新应用现在表示将应用转移到另一个工作空间。调用者必须是两个工作空间的 `admin`。

示例请求：

```
POST /v2/apps/example-go/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{
  "workspace": "targetworkspace"
}
```

示例响应：

```
HTTP/1.1 204 NO CONTENT
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
```

### 获取应用日志 {#retrieve-application-logs}

示例请求：

```
GET /v2/apps/example-go/logs/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

可选 URL 查询参数：

```
?log_lines=
```

示例响应：

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: text/plain

"16:51:14 drycc[api]: test created initial release\n"
```

### 运行一次性命令 {#run-one-off-commands}

```
POST /v2/apps/example-go/run/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{"command": "echo hi"}
```

示例响应：

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{"exit_code": 0, "output": "hi\n"}
```

## 证书 {#certificates}

### 列出所有证书 {#list-all-certificates}

示例请求：

```
GET /v2/certs HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
  "count": 1,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 22,
      "owner": "test",
      "san": [],
      "domains": [],
      "created": "2016-06-22.32.34:20Z",
      "updated": "2016-06-22.32.34:20Z",
      "name": "foo",
      "common_name": "bar.com",
      "fingerprint": "7A:CA:B8:50:FF:8D:EB:03:3D:AC:AD:13:4F:EE:03:D5:5D:EB:5E:37:51:8C:E0:98:F8:1B:36:2B:20:83:0D:C0",
      "expires": "2017-01-14T23:57:57Z",
      "starts": "2016-01-15T23:57:57Z",
      "issuer": "/C=US/ST=CA/L=San Francisco/O=Drycc/OU=Engineering/CN=bar.com/emailAddress=engineering@drycc.dev",
      "subject": "/C=US/ST=CA/L=San Francisco/O=Drycc/OU=Engineering/CN=bar.com/emailAddress=engineering@drycc.dev"
    }
  ]
}
```

### 获取证书详情 {#get-certificate-details}

示例请求：

```
GET /v2/certs/foo HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
  "id": 22,
  "owner": "test",
  "san": [],
  "domains": [],
  "created": "2016-06-22.32.34:20Z",
  "updated": "2016-06-22.32.34:20Z",
  "name": "foo",
  "common_name": "bar.com",
  "fingerprint": "7A:CA:B8:50:FF:8D:EB:03:3D:AC:AD:13:4F:EE:03:D5:5D:EB:5E:37:51:8C:E0:98:F8:1B:36:2B:20:83:0D:C0",
  "expires": "2017-01-14T23:57:57Z",
  "starts": "2016-01-15T23:57:57Z",
  "issuer": "/C=US/ST=CA/L=San Francisco/O=Drycc/OU=Engineering/CN=bar.com/emailAddress=engineering@drycc.dev",
  "subject": "/C=US/ST=CA/L=San Francisco/O=Drycc/OU=Engineering/CN=bar.com/emailAddress=engineering@drycc.dev"
}
```

### 创建证书 {#create-certificate}

示例请求：

```
POST /v2/certs/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{
    "name": "foo"
    "certificate": "-----BEGIN CERTIFICATE-----",
    "key": "-----BEGIN RSA PRIVATE KEY-----"
}
```

示例响应：

```
HTTP/1.1 201 CREATED
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
  "id": 22,
  "owner": "test",
  "san": [],
  "domains": [],
  "created": "2016-06-22.32.34:20Z",
  "updated": "2016-06-22.32.34:20Z",
  "name": "foo",
  "common_name": "bar.com",
  "fingerprint": "7A:CA:B8:50:FF:8D:EB:03:3D:AC:AD:13:4F:EE:03:D5:5D:EB:5E:37:51:8C:E0:98:F8:1B:36:2B:20:83:0D:C0",
  "expires": "2017-01-14T23:57:57Z",
  "starts": "2016-01-15T23:57:57Z",
  "issuer": "/C=US/ST=CA/L=San Francisco/O=Drycc/OU=Engineering/CN=bar.com/emailAddress=engineering@drycc.dev",
  "subject": "/C=US/ST=CA/L=San Francisco/O=Drycc/OU=Engineering/CN=bar.com/emailAddress=engineering@drycc.dev"
}
```

### 销毁证书 {#destroy-a-certificate}

示例请求：

```
DELETE /v2/certs/foo HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 204 NO CONTENT
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
```

### 将域名附加到证书 {#attach-a-domain-to-a-certificate}

示例请求：

```
POST /v2/certs/foo/domain/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123

{
    "domain": "test.com"
}
```

示例响应：

```
HTTP/1.1 201 CREATED
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
```

### 从证书中移除域名 {#remove-a-domain-from-a-certificate}

示例请求：

```
DELETE /v2/certs/foo/domain/test.com/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 204 NO CONTENT
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
```

### 启用或禁用 TLS {#enable-or-disable-tls}

`POST /v2/apps/{name}/tls/` 接受以下负载之一：

```
{"https_enforced": true}
{"certs_auto_enabled": true}
{"issuer": {"email": "ops@example.com", "server": "https://acme-v02.api.letsencrypt.org/directory", "key_id": "", "key_secret": ""}}
```

示例请求：

```
POST /v2/apps/example-go/tls/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{
  "https_enforced": true
}
```

示例响应：

```
HTTP/1.1 201 CREATED
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "created": "2014-01-01T00:00:00UTC",
    "app": "example-go",
    "https_enforced": true,
    "certs_auto_enabled": false,
    "issuer": {
        "email": "anonymous@cert-manager.io",
        "server": "https://acme-v02.api.letsencrypt.org/directory",
        "key_id": "",
        "key_secret": ""
    },
    "events": [],
    "updated": "2014-01-01T00:00:00UTC",
    "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75"
}
```

### 获取 TLS 状态 {#get-tls-status}

示例请求：

```
GET /v2/apps/example-go/tls/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "created": "2014-01-01T00:00:00UTC",
    "app": "example-go",
    "https_enforced": false,
    "certs_auto_enabled": true,
    "issuer": {
        "email": "ops@example.com",
        "server": "https://acme-v02.api.letsencrypt.org/directory",
        "key_id": "",
        "key_secret": ""
    },
    "events": [
        {
            "name": "example-go",
            "kind": "Issuer",
            "time": "2025-01-10T09:00:00Z",
            "type": "Ready",
            "status": "True",
            "message": "The ACME account was registered with the ACME server"
        }
    ],
    "updated": "2014-01-01T00:00:00UTC",
    "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75"
}
```

## Pods {#pods}

### 列出所有 Pods {#list-all-pods}

示例请求：

```
GET /v2/apps/example-go/pods/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "count": 1,
    "results": [
        {
            "name": "go-v2-web-e7dej",
            "release": "v2",
            "started": "2014-01-01T00:00:00Z",
            "state": "up",
            "type": "web"
        }
    ]
}
```

### 按类型列出所有 Pods {#list-all-pods-by-type}

示例请求：

```
GET /v2/apps/example-go/pods/web/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "count": 1,
    "results": [
        {
            "name": "go-v2-web-e7dej",
            "release": "v2",
            "started": "2014-01-01T00:00:00Z",
            "state": "up",
            "type": "web"
        }
    ]
}
```

### 重启所有 Pods {#restart-all-pods}

示例请求：

```
POST /v2/apps/example-go/pods/restart/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

[
    {
        "name": "go-v2-web-atots",
        "release": "v2",
        "started": "2016-04-11T21:07:54Z",
        "state": "up",
        "type": "web"
    }
]
```

### 按类型重启 Pods {#restart-pods-by-type}

示例请求：

```
POST /v2/apps/example-go/pods/web/restart/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

[
    {
        "name": "go-v2-web-atots",
        "release": "v2",
        "started": "2016-04-11T21:07:54Z",
        "state": "up",
        "type": "web"
    }
]
```

### 按类型和名称重启 Pods {#restart-pods-by-type-and-name}

示例请求：

```
POST /v2/apps/example-go/pods/go-v2-web-atots/restart/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

[
    {
        "name": "go-v2-web-atots",
        "release": "v2",
        "started": "2016-04-11T21:07:54Z",
        "state": "up",
        "type": "web"
    }
]
```

### 缩放 Pods {#scale-pods}

示例请求：

```
POST /v2/apps/example-go/scale/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{"web": 3}
```

示例响应：

```
HTTP/1.1 204 NO CONTENT
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
```

## 配置 {#configuration}

### 列出应用配置 {#list-application-configuration}

示例请求：

```
GET /v2/apps/example-go/config/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "owner": "test",
    "app": "example-go",
    "values": {
      "PLATFORM": "drycc"
    },
    "memory": {},
    "cpu": {},
    "tags": {},
    "healthcheck": {},
    "created": "2014-01-01T00:00:00UTC",
    "updated": "2014-01-01T00:00:00UTC",
    "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75"
}
```

### 创建新配置 {#create-new-config}

示例请求：

```
POST /v2/apps/example-go/config/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{"values": {"HELLO": "world", "PLATFORM": "drycc"}}
```

示例响应：

```
HTTP/1.1 201 CREATED
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "owner": "test",
    "app": "example-go",
    "values": {
        "DRYCC_APP": "example-go",
        "DRYCC_RELEASE": "v3",
        "HELLO": "world",
        "PLATFORM": "drycc"

    },
    "memory": {},
    "cpu": {},
    "tags": {},
    "healthcheck": {},
    "created": "2014-01-01T00:00:00UTC",
    "updated": "2014-01-01T00:00:00UTC",
    "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75"
}
```

### 取消设置配置变量 {#unset-config-variable}

示例请求：

```
POST /v2/apps/example-go/config/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{"values": {"HELLO": null}}
```

示例响应：

```
HTTP/1.1 201 CREATED
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "owner": "test",
    "app": "example-go",
    "values": {
        "DRYCC_APP": "example-go",
        "DRYCC_RELEASE": "v4",
        "PLATFORM": "drycc"
   },
    "memory": {},
    "cpu": {},
    "tags": {},
    "healthcheck": {},
    "created": "2014-01-01T00:00:00UTC",
    "updated": "2014-01-01T00:00:00UTC",
    "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75"
}
```

## 域名 {#domains}

### 列出应用域名 {#list-application-domains}

示例请求：

```
GET /v2/apps/example-go/domains/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "count": 1,
    "next": null,
    "previous": null,
    "results": [
        {
            "app": "example-go",
            "created": "2014-01-01T00:00:00UTC",
            "domain": "example.example.com",
            "owner": "test",
            "updated": "2014-01-01T00:00:00UTC"
        }
    ]
}
```

### 添加域名 {#add-domain}

示例请求：

```
POST /v2/apps/example-go/domains/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123

{'domain': 'example.example.com'}
```

示例响应：

```
HTTP/1.1 201 CREATED
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "app": "example-go",
    "created": "2014-01-01T00:00:00UTC",
    "domain": "example.example.com",
    "owner": "test",
    "updated": "2014-01-01T00:00:00UTC"
}
```

### 移除域名 {#remove-domain}

示例请求：

```
DELETE /v2/apps/example-go/domains/example.example.com HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 204 NO CONTENT
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
```

## 构建 {#builds}

### 列出应用构建 {#list-application-builds}

示例请求：

```
GET /v2/apps/example-go/build/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "app": "example-go",
    "created": "2014-01-01T00:00:00UTC",
    "dockerfile": "FROM drycc/slugrunner RUN mkdir -p /app WORKDIR /app ENTRYPOINT [\"/runner/init\"] ADD slug.tgz /app ENV GIT_SHA 060da68f654e75fac06dbedd1995d5f8ad9084db",
    "image": "example-go",
    "owner": "test",
    "procfile": {
        "web": "example-go"
    },
    "sha": "060da68f",
    "updated": "2014-01-01T00:00:00UTC",
    "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75"
}
```

### 创建应用构建 {#create-application-build}

示例请求：

```
POST /v2/apps/example-go/build/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{"image": "drycc/example-go:latest"}
```

可选参数：

```
{
    "procfile": {
      "web": "./cmd"
    }
}
```

示例响应：

```
HTTP/1.1 201 CREATED
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "app": "example-go",
    "created": "2014-01-01T00:00:00UTC",
    "dockerfile": "",
    "image": "drycc/example-go:latest",
    "owner": "test",
    "procfile": {},
    "sha": "",
    "updated": "2014-01-01T00:00:00UTC",
    "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75"
}
```

## 发布 {#releases}

### 列出应用发布 {#list-application-releases}

示例请求：

```
GET /v2/apps/example-go/releases/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "count": 3,
    "next": null,
    "previous": null,
    "results": [
        {
            "app": "example-go",
            "build": "2.3d8e4b-600e-4425-a85c-ffc7ea607f61",
            "config": "ed637ceb-5d32-44bd-9406-d326a777a513",
            "created": "2014-01-01T00:00:00UTC",
            "owner": "test",
            "summary": "test changed nothing",
            "updated": "2014-01-01T00:00:00UTC",
            "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75",
            "version": 3
        },
        {
            "app": "example-go",
            "build": "2.3d8e4b-600e-4425-a85c-ffc7ea607f61",
            "config": "95bd6dea-1685-4f78-a03d-fd7270b058d1",
            "created": "2014-01-01T00:00:00UTC",
            "owner": "test",
            "summary": "test deployed 060da68",
            "updated": "2014-01-01T00:00:00UTC",
            "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75",
            "version": 2
        },
        {
            "app": "example-go",
            "build": null,
            "config": "95bd6dea-1685-4f78-a03d-fd7270b058d1",
            "created": "2014-01-01T00:00:00UTC",
            "owner": "test",
            "summary": "test created initial release",
            "updated": "2014-01-01T00:00:00UTC",
            "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75",
            "version": 1
        }
    ]
}
```

### 列出发布详情 {#list-release-details}

示例请求：

```
GET /v2/apps/example-go/releases/v2/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "app": "example-go",
    "build": null,
    "config": "95bd6dea-1685-4f78-a03d-fd7270b058d1",
    "created": "2014-01-01T00:00:00UTC",
    "owner": "test",
    "summary": "test created initial release",
    "updated": "2014-01-01T00:00:00UTC",
    "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75",
    "version": 1
}
```

### 回滚发布 {#rollback-release}

示例请求：

```
POST /v2/apps/example-go/releases/rollback/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{"version": 1}
```

示例响应：

```
HTTP/1.1 201 CREATED
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{"version": 5}
```

## 密钥 {#keys}

### 列出密钥 {#list-keys}

示例请求：

```
GET /v2/keys/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 201 CREATED
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "count": 1,
    "next": null,
    "previous": null,
    "results": [
        {
            "created": "2014-01-01T00:00:00UTC",
            "id": "test@example.com",
            "owner": "test",
            "public": "ssh-rsa <...>",
            "updated": "2014-01-01T00:00:00UTC",
            "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75"
        }
    ]
}
```

### 向用户添加密钥 {#add-key-to-user}

示例请求：

```
POST /v2/keys/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123

{
    "id": "example",
    "public": "ssh-rsa <...>"
}
```

示例响应：

```
HTTP/1.1 201 CREATED
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "created": "2014-01-01T00:00:00UTC",
    "id": "example",
    "owner": "example",
    "public": "ssh-rsa <...>",
    "updated": "2014-01-01T00:00:00UTC",
    "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75"
}
```

### 从用户移除密钥 {#remove-key-from-user}

示例请求：

```
DELETE /v2/keys/example HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 204 NO CONTENT
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
```

## 工作空间 {#workspaces}

应用属于工作空间，工作空间成员身份是访问控制的边界。对应用及其子资源的请求会根据调用者在应用所在工作空间中的角色进行授权：

| 请求方法 | 所需角色 |
|----------|----------|
| `GET`、`HEAD`、`OPTIONS` | `viewer`、`member` 或 `admin` |
| `POST`、`PUT`、`PATCH` | `member` 或 `admin` |
| `DELETE` | `admin` |

应用转移、归档和恢复还要求源工作空间的 `admin` 角色；转移还要求目标工作空间的 `admin` 角色。

### 列出工作空间 {#list-workspaces}

示例请求：

```
GET /v2/workspaces/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "count": 1,
    "next": null,
    "previous": null,
    "results": [
        {
            "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75",
            "id": "exampleworkspace",
            "uid": 1,
            "email": "team@example.com",
            "created": "2025-01-10T09:00:00Z",
            "updated": "2025-01-10T09:00:00Z"
        }
    ]
}
```

### 创建工作空间 {#create-a-workspace}

示例请求：

```
POST /v2/workspaces/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{
    "id": "exampleworkspace",
    "email": "team@example.com"
}
```

示例响应：

```
HTTP/1.1 201 CREATED
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75",
    "id": "exampleworkspace",
    "uid": 1,
    "email": "team@example.com",
    "created": "2025-01-10T09:00:00Z",
    "updated": "2025-01-10T09:00:00Z"
}
```

创建者会成为工作空间的第一个 `admin`。只有 `admin` 可以更新或删除工作空间，且只有单个成员的工作空间可以删除。

### 列出工作空间成员 {#list-workspace-members}

```
GET /v2/workspaces/exampleworkspace/members/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "count": 1,
    "results": [
        {
            "id": 1,
            "user": "admin",
            "email": "admin@example.com",
            "role": "admin",
            "alerts": true,
            "workspace": "exampleworkspace",
            "created": "2025-01-10T09:00:00Z",
            "updated": "2025-01-10T09:00:00Z"
        }
    ]
}
```

### 更新工作空间成员 {#update-a-workspace-member}

```
PATCH /v2/workspaces/exampleworkspace/members/admin/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{
    "role": "member",
    "alerts": false
}
```

有效角色为 `admin`、`member` 和 `viewer`。非管理员成员只能修改自己的 `alerts` 字段；修改角色需要 `admin`。

### 移除工作空间成员 {#remove-a-workspace-member}

```
DELETE /v2/workspaces/exampleworkspace/members/admin/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 204 NO CONTENT
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
```

### 邀请用户 {#invite-a-user}

```
POST /v2/workspaces/exampleworkspace/invitations/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{
    "email": "user@example.com"
}
```

响应包含邀请 `token`。访问 `GET /v2/workspaces/{id}/invitations/{token}/` 即接受邀请；配置邮件发送时，邀请邮件中包含该链接。

## 应用配额 {#application-quota}

Controller 在每个应用命名空间中创建名为 `drycc-app` 的 `ResourceQuota`，并暴露硬限制和当前用量。

示例请求：

```
GET /v2/apps/example-go/quota/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "name": "drycc-app",
    "hard": {
        "pods": "20",
        "limits.cpu": "32",
        "limits.memory": "64Gi",
        "services": "20",
        "requests.storage": "1Ti"
    },
    "used": {
        "pods": "3",
        "limits.cpu": "2",
        "limits.memory": "4Gi",
        "services": "4",
        "requests.storage": "200M"
    }
}
```

配额不存在时返回 `404`；Kubernetes 故障时返回 `503`。

## 归档和恢复应用 {#archive-and-unarchive-an-application}

```
POST /v2/apps/example-go/archive/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

```
HTTP/1.1 204 NO CONTENT
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
```

归档会把应用命名空间中的所有 Deployment 和 StatefulSet 副本数设置为零，并禁用自动扩缩容的扩容。`POST /v2/apps/example-go/unarchive/` 会恢复记录的副本数和自动扩缩容行为。这两个操作都需要 `admin` 角色。已归档应用的其他操作返回 `409 Conflict`；只允许 `unarchive`。

## 应用服务 {#application-services}

Service 按进程类型选择 Pod，并暴露稳定的集群内名称。Service 的 `name` 同时也是 Route `backend_refs` 使用的 Kubernetes Service 名称。

### 列出 Service {#list-services}

```
GET /v2/apps/example-go/services/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "count": 1,
    "results": [
        {
            "app": "example-go",
            "name": "example-go",
            "ptype": "web",
            "domain": "example-go.example-go.svc",
            "ports": [
                {"name": "http-80-tcp", "port": 80, "protocol": "TCP", "target_port": 8000}
            ],
            "created": "2025-01-10T09:00:00Z",
            "updated": "2025-01-10T09:00:00Z"
        }
    ]
}
```

### 创建或更新 Service {#create-or-update-a-service}

```
PUT /v2/apps/example-go/services/public-web/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{
    "name": "public-web",
    "ptype": "web",
    "ports": [
        {"port": 80, "protocol": "TCP", "target_port": 5000}
    ]
}
```

应用 Service 会替换其端口列表，但保持名称稳定。Service 名称创建后不能更改。

### 删除 Service {#remove-a-service}

```
DELETE /v2/apps/example-go/services/public-web/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

## 应用网关 {#application-gateways}

### 列出 Gateway {#list-gateways}

```
GET /v2/apps/example-go/gateways/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "count": 1,
    "results": [
        {
            "app": "example-go",
            "name": "example-go",
            "ports": [{"port": 80, "protocol": "HTTP"}],
            "addresses": [{"type": "IPAddress", "value": "203.0.113.10"}],
            "created": "2025-01-10T09:00:00Z",
            "updated": "2025-01-10T09:00:00Z"
        }
    ]
}
```

### 创建或更新 Gateway {#create-or-update-a-gateway}

```
PUT /v2/apps/example-go/gateways/example-go/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{
    "name": "example-go",
    "ports": [
        {"port": 80, "protocol": "HTTP"},
        {"port": 443, "protocol": "HTTPS"}
    ]
}
```

端口协议为 `HTTP`、`HTTPS`、`TCP`、`UDP` 和 `TLS`。应用 Gateway 会替换其端口列表。

### 删除 Gateway {#remove-a-gateway}

```
DELETE /v2/apps/example-go/gateways/example-go/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

## 应用路由 {#application-routes}

### 列出 Route {#list-routes}

```
GET /v2/apps/example-go/routes/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "count": 1,
    "results": [
        {
            "app": "example-go",
            "name": "example-go",
            "kind": "HTTPRoute",
            "routable": true,
            "parent_refs": [{"name": "example-go", "port": 80}],
            "rules": [
                {
                    "backend_refs": [
                        {"kind": "Service", "name": "example-go", "port": 80, "weight": 100}
                    ]
                }
            ],
            "created": "2025-01-10T09:00:00Z",
            "updated": "2025-01-10T09:00:00Z"
        }
    ]
}
```

### 创建或更新 Route {#create-or-update-a-route}

```
PUT /v2/apps/example-go/routes/example-go/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{
    "name": "example-go",
    "kind": "HTTPRoute",
    "parent_refs": [{"name": "example-go", "port": 80}],
    "rules": [
        {
            "matches": [{"path": {"type": "PathPrefix", "value": "/"}}],
            "backend_refs": [{"kind": "Service", "name": "example-go", "port": 80, "weight": 100}]
        }
    ]
}
```

支持的 kind 为 `HTTPRoute`、`GRPCRoute`、`TCPRoute`、`UDPRoute` 和 `TLSRoute`。创建后不能更改 kind。

### 删除 Route {#remove-a-route}

```
DELETE /v2/apps/example-go/routes/example-go/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

## Addon 类和 Addon {#addon-classes-and-addons}

### 列出 Addon 类 {#list-addon-classes}

```
GET /v2/addon-classes/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "count": 1,
    "results": [
        {
            "name": "valkey",
            "description": "Valkey in-memory data store",
            "kind": "Valkey",
            "storage_model": "bundle",
            "plans": [
                {"name": "micro", "description": "1 GB per node, Standalone"}
            ]
        }
    ]
}
```

`GET /v2/addon-classes/valkey/` 返回调用者可见的单个类及其计划。

### 列出应用已附加的 Addon {#list-addons-attached-to-an-application}

```
GET /v2/apps/example-go/addons/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "count": 1,
    "results": [
        {
            "name": "my-valkey",
            "app": "example-go",
            "kind": "Valkey",
            "plan": "micro",
            "multiplier": 1,
            "parameters": {},
            "created": "2025-01-10T09:00:00Z",
            "updated": "2025-01-10T09:00:00Z"
        }
    ]
}
```

### 创建或更新 Addon {#create-or-update-an-addon}

```
PUT /v2/apps/example-go/addons/my-valkey/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{
    "kind": "valkey",
    "plan": "micro",
    "parameters": {}
}
```

`kind` 选择 addon 类；`plan` 选择其中一个计划。创建后不能更改 addon 的 kind。Controller 在应用命名空间中创建 `addons.drycc.dev/v1` 复合资源；配置的 provider（例如 `provider-helm`）负责提供后端服务并发布连接 Secret。

### 获取 Addon 连接详情 {#get-addon-connection-details}

```
GET /v2/apps/example-go/addons/my-valkey/connection/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

响应是解码后的连接 Secret，例如 `{"host": "valkey-my-valkey.example-go.svc", "port": "6379"}`。

### 删除 Addon {#remove-an-addon}

```
DELETE /v2/apps/example-go/addons/my-valkey/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

示例响应：

```
HTTP/1.1 204 NO CONTENT
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
```
