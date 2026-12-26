+++
title = "PostgreSQL 大版本升级"
description = "使用离线 pg_upgrade 流程升级 Drycc 数据库 PostgreSQL 集群的大版本。"
+++

<aside class="docs-index-note" role="alert">

**需要停机**

PostgreSQL 大版本升级是离线操作。升级主库数据目录期间，所有数据库 Pod 都会停止；
新主库启动后，副本会重新构建。

</aside>

Drycc 数据库镜像在 `PG_MAJOR` 中声明 PostgreSQL 大版本。数据目录在
`/data/<major>/PG_VERSION` 中声明自己的大版本。当镜像大版本高于唯一存在的旧数据目录时，
entrypoint 会拒绝启动数据库，避免 Patroni 在新版本上创建空集群。

## 升级前 {#before-you-begin}

- 为数据库 chart 启用持久化存储。
- 执行 WAL-G 全量备份，并验证备份可以恢复。
- 新旧镜像使用相同的操作系统 codename。
- 确认集群使用的所有扩展都支持目标大版本。
- 升级 Job 必须能访问 Drycc stack 下载地址。
- 关闭 WAL-G restore 模式；升级期间 chart 会自动暂停备份 CronJob。

## 升级步骤 {#upgrade-procedure}

1. 将 Patroni leader 切换到 ordinal 0 的 Pod：

   ```bash
   kubectl -n drycc exec <current-leader-pod> -- \
     patronictl switchover drycc-database \
     --candidate drycc-database-0 --force
   ```

2. 逐个将数据库 StatefulSet 缩容到 0。

3. 使用目标镜像启动升级 Job：

   ```bash
   helm upgrade drycc-database drycc/database \
     --namespace drycc \
     --set imageTag=<target-image-tag> \
     --set postgres.majorVersion=19 \
     --set upgrade.enabled=true \
     --set upgrade.sourceMinor=6 \
     --set upgrade.primaryPVC=database-data-drycc-database-0
   ```

   chart 会保持 StatefulSet 副本数为 0，并创建一个在主库 PVC 上运行
   `pg_upgrade --link` 的 Job。`upgrade.sourceMinor` 是源镜像 PostgreSQL 的
   minor 版本（例如 18.6 填 `6`）；数据目录只记录 major 版本。

4. Job 成功后，使用 `patronictl -c /data/patroni.yaml remove drycc-database`
   清理 Patroni DCS 的 initialize 状态（需要对 DCS 的临时管理员权限），然后删除副本
   PVC，让副本从升级后的主库重新 clone：

   ```bash
   kubectl -n drycc delete pvc \
     database-data-drycc-database-1 \
     database-data-drycc-database-2
   ```

5. 启动新大版本：

   ```bash
   helm upgrade drycc-database drycc/database \
     --namespace drycc \
     --set imageTag=<target-image-tag> \
     --set postgres.majorVersion=19 \
     --set upgrade.enabled=false
   ```

6. 验证服务器版本、业务数据、复制状态和新的 WAL-G 备份。
   执行 `ANALYZE`，并应用 `pg_upgrade` 生成的 `update_extensions.sql`。

## 回滚 {#rollback}

新主库启动前，旧数据目录仍然存在，可以回退镜像。新主库启动后，`--link`
会让旧目录不再安全，此时应使用升级前的备份恢复。如果需要在启动后仍能回滚，
可以使用 `upgrade.method=copy` 或 `clone`。

完整运维手册维护在
[数据库仓库](https://github.com/drycc/database/blob/main/docs/postgres-major-upgrade.md)。
