+++
title = "为应用挂载卷"
description = "了解如何为 Drycc 应用创建、挂载、扩容和删除持久卷，包括 CSI、NFS 和对象存储卷类型。"
+++

卷为应用提供持久化存储，在发布和 Pod 重启后仍然保留。默认的 `csi` 卷类型使用平台的 JuiceFS StorageClass，这是一个由对象存储支撑的共享 POSIX 文件系统。同时支持 NFS 和对象存储（OSS）卷。

Drycc 以 [ReadWriteMany](https://kubernetes.io/docs/concepts/storage/persistent-volumes/#access-modes) 访问模式挂载卷，因此 StorageClass 必须支持该模式。平台默认值由 `controller.appStorageClass` 设置（Workflow chart 中为 `juicefs`）。安装默认 JuiceFS 后端要求 Kubernetes 1.30 或更高版本，参见[安装 Workflow](/topics/zh-cn-quickstart-install-workflow/#install)。

使用 `drycc volumes` 管理已部署应用的卷：

```
$ drycc help volumes
Manage volumes for your applications

Usage:
  drycc volumes [flags]
  drycc volumes [command]

Available Commands:
  list        List volumes in the application
  add         Create a volume for the application
  expand      Expand a volume capacity for the application
  info        Print information about a volume
  remove      Delete a volume from the application
  serve       Serve a WebDAV service for the volume
  mount       Mount a volume to process of the application
  unmount     Unmount a volume from process of the application

Flags:
  -a, --app string   The uniquely identifiable name for the application
  -l, --limit int    The maximum number of results to display

Global Flags:
  -c, --config string       Path to configuration file (default "~/.drycc/client.json")
  -h, --help[=true|false]   Display help information

Use "drycc volumes [command] --help" for more information about a command.
```

## 创建卷 {#create-a-volume}

创建一个 `csi` 卷。容量使用整数加 `G` 表示，例如 `2G` 或 `500G`：

```
$ drycc volumes add myvolume 2G
Creating myvolume to scenic-icehouse... done
```

使用现有 NFS 导出：

```
$ drycc volumes add mynfsvolume 2G -t nfs \
    --nfs-server=nfs.drycc.com --nfs-path=/
Creating mynfsvolume to scenic-icehouse... done
```

使用现有 S3 兼容对象存储桶：

```
$ drycc volumes add myossvolume 2G -t oss \
    --oss-server=oss.drycc.com \
    --oss-bucket=vbucket \
    --oss-access-key=ak \
    --oss-secret-key=sk
Creating myossvolume to scenic-icehouse... done
```

`--oss-path-style` 强制使用路径风格的桶地址。`--oss-backend` 选择 FUSE 后端，可选 `mountpoint`（默认）或 `geesefs`。

## 列出卷 {#list-volumes}

```
$ drycc volumes list
NAME          TYPE    PTYPE    PATH         SIZE
myvolume      csi                        2G
mynfsvolume   nfs                        2G
myossvolume   oss                        2G
```

已挂载的卷会按进程类型和路径显示多行。

## 查看卷详情 {#inspect-a-volume}

```
$ drycc volumes info myvolume
UUID:       5f2c1b0e-...
Name:       myvolume
Type:       csi
Path:

Parameters:
{}

Created:    2025-01-10T09:00:00Z
Updated:    2025-01-10T09:00:00Z
```

## 挂载卷 {#mount-a-volume}

使用 `ptype=/path` 参数将卷挂载到一个或多个进程类型。挂载会自动创建并部署新发布：

```
$ drycc volumes mount myvolume web=/data/web
Mounting volume... done
```

```
$ drycc volumes list
NAME        TYPE    PTYPE    PATH         SIZE
myvolume    csi     web      /data/web    2G
```

一次挂载多个进程类型：

```
$ drycc volumes mount myvolume web=/data/web worker=/data/worker
```

## 扩容卷 {#expand-a-volume}

只有 `csi` 卷可以扩容，且不支持缩容：

```
$ drycc volumes expand myvolume 10G
Expanding volume... done
```

底层 StorageClass 必须允许卷扩容。

## 卸载和删除卷 {#unmount-and-remove-a-volume}

从进程类型卸载卷：

```
$ drycc volumes unmount myvolume web
Unmounting volume... done
```

删除卷之前必须先卸载：

```
$ drycc volumes remove myvolume
Deleting myvolume from scenic-icehouse... done
```

## 通过 WebDAV 访问文件 {#access-files-over-webdav}

`drycc volumes serve` 会为卷启动本地 WebDAV 代理，可以使用 rclone、Cyberduck 或任何 WebDAV 客户端浏览和复制文件：

```
$ drycc volumes serve myvolume
Starting WebDAV file access service ...

Endpoint:    https://drycc.example.com/v2/apps/demo1/volumes/ss1/filer/webdav/
Username:    gngqlaqvfeljwcimjjbxfcoqajpedtjh
Password:    xhstamwcoavncidkfxmvxefuiikwkgmc

WebDAV service for volume ss1 is running. Press Ctrl+C to stop.
```

命令会打印端点和临时凭据，然后持续代理请求，直到按下 Ctrl+C。

## 相关主题 {#related-topics}

- [安装 Workflow](/topics/zh-cn-quickstart-install-workflow/)：`JUICEFS_CONFIG_FILE`、`JUICEFS_BUCKET` 和 `controller.appStorageClass`。
- [管理应用生命周期](/topics/zh-cn-applications-managing-app-lifecycle/)：已归档应用和卷。
- [管理资源限制](/topics/zh-cn-applications-managing-resource-limits/)：CPU 和内存限制。
