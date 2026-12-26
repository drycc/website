+++
title = "管理应用指标"
description = "指标支持 Pod 的基本监控功能，提供 CPU、内存、磁盘、网络等各种监控指标，以满足 Pod 资源的基本监控需求。"
+++

## 创建认证令牌 {#create-an-authentication-token}

使用 drycc 客户端创建认证令牌。确认后，在打开的浏览器窗口中完成授权：

```
$ drycc tokens add prometheus
 !    WARNING: Make sure to copy your token now.
 !    You won't be able to see it again, please confirm whether to continue.
 !    To proceed, type "yes" !

> yes
Opening browser to https://drycc.example.com/v2/login/drycc/?key=4ccc81ee2dce4349ad5261ceffe72c71
Waiting for login...
USERNAME    TOKEN
admin       1F2c7A802aF640fd9F31dD846AdDf56BcMsay
```

令牌仅显示一次，请立即复制并安全保存。在下面的 Prometheus 配置中，将令牌的原始值直接用作 `credentials`；`type: Token` 会提供认证方案。

## 为 prometheus 添加抓取配置 {#add-scrape-configurations-for-prometheus}

全局配置指定在所有其他配置上下文中有效的参数。它们还作为其他配置部分的默认值。

```
global:
  scrape_interval:   60s
  evaluation_interval: 60s
scrape_configs:
- job_name: 'drycc'
  scheme: https
  metrics_path: /v2/apps/<appname>/metrics
  authorization:
    type: Token
    credentials: 1F2c7A802aF640fd9F31dD846AdDf56BcMsay
  static_configs:
  - targets: ['drycc.domain.com']
```
