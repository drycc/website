+++
title = "平台日志"
description = "日志是从您的应用程序所有运行进程的输出流中聚合的时间戳事件流。检索、过滤或使用 syslog drains。"
+++

平台使用 Fluent Bit 收集容器日志，并存储在 Quickwit 中，通过 Grafana 进行搜索。Quickwit 日志索引保留时间由 `quickwit.logIndexRetention` 控制（默认 `30 days`）。

## 架构图 {#architecture-diagram}

```
┌───────────┐                   ┌───────────┐
│ Container │                   │  Grafana  │
└───────────┘                   └───────────┘
      │                               ^
     log                              |
      │                               |
      ˅                               │
┌───────────┐                   ┌───────────┐
│ Fluentbit │─────otel/grpc────>│  Quickwit │
└───────────┘                   └───────────┘

```

## 默认配置 {#default-configuration}

Fluent Bit 基于可插拔架构，其中不同的插件在数据管道中发挥主要作用，有 70 多个内置插件可用。
请参考 charts [values.yaml](https://github.com/drycc/fluentbit/blob/main/charts/fluentbit/values.yaml) 以获取特定配置。
