+++
title = "Managing App Volumes"
description = "Learn how to create, mount, expand, and remove persistent volumes for Drycc applications, including CSI, NFS, and object storage volume types."
+++

Volumes give an application persistent storage that survives releases and pod restarts. The default `csi` volume type uses the platform's JuiceFS StorageClass, a shared POSIX filesystem backed by object storage. NFS and object storage (OSS) volumes are also supported.

Drycc mounts volumes with the [ReadWriteMany](https://kubernetes.io/docs/concepts/storage/persistent-volumes/#access-modes) access mode, so the StorageClass must support it. The platform default is set with `controller.appStorageClass` (`juicefs` in the Workflow chart). Installing the default JuiceFS backend requires Kubernetes 1.30 or later; see [Installing Workflow](/topics/quickstart-install-workflow/#install).

Use `drycc volumes` to manage a deployed application's volumes:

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

## Create a Volume

Create a `csi` volume. Sizes use a whole number followed by `G`, for example `2G` or `500G`:

```
$ drycc volumes add myvolume 2G
Creating myvolume to scenic-icehouse... done
```

Use an existing NFS export:

```
$ drycc volumes add mynfsvolume 2G -t nfs \
    --nfs-server=nfs.drycc.com --nfs-path=/
Creating mynfsvolume to scenic-icehouse... done
```

Use an existing S3-compatible object storage bucket:

```
$ drycc volumes add myossvolume 2G -t oss \
    --oss-server=oss.drycc.com \
    --oss-bucket=vbucket \
    --oss-access-key=ak \
    --oss-secret-key=sk
Creating myossvolume to scenic-icehouse... done
```

`--oss-path-style` forces path-style bucket addressing. `--oss-backend` selects the FUSE backend, `mountpoint` (default) or `geesefs`.

## List Volumes

```
$ drycc volumes list
NAME          TYPE    PTYPE    PATH         SIZE
myvolume      csi                        2G
mynfsvolume   nfs                        2G
myossvolume   oss                        2G
```

Volumes that are mounted show one row per process type and path.

## Inspect a Volume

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

## Mount a Volume

Mount a volume to one or more process types with `ptype=/path` arguments. Mounting creates and deploys a new release automatically:

```
$ drycc volumes mount myvolume web=/data/web
Mounting volume... done
```

```
$ drycc volumes list
NAME        TYPE    PTYPE    PATH         SIZE
myvolume    csi     web      /data/web    2G
```

Mount several process types at once:

```
$ drycc volumes mount myvolume web=/data/web worker=/data/worker
```

## Expand a Volume

Only `csi` volumes can be expanded, and a volume cannot be shrunk:

```
$ drycc volumes expand myvolume 10G
Expanding volume... done
```

The underlying StorageClass must allow volume expansion.

## Unmount and Remove a Volume

Unmount a volume from a process type:

```
$ drycc volumes unmount myvolume web
Unmounting volume... done
```

A volume must be unmounted before it can be deleted:

```
$ drycc volumes remove myvolume
Deleting myvolume from scenic-icehouse... done
```

## Access Files over WebDAV

`drycc volumes serve` starts a local WebDAV proxy for a volume, so you can browse or copy files with rclone, Cyberduck, or any WebDAV client:

```
$ drycc volumes serve myvolume
Starting WebDAV file access service ...

Endpoint:    https://drycc.example.com/v2/apps/demo1/volumes/ss1/filer/webdav/
Username:    gngqlaqvfeljwcimjjbxfcoqajpedtjh
Password:    xhstamwcoavncidkfxmvxefuiikwkgmc

WebDAV service for volume ss1 is running. Press Ctrl+C to stop.
```

The command prints the endpoint and temporary credentials, then proxies requests until you press Ctrl+C.

## Related Topics

- [Installing Workflow](/topics/quickstart-install-workflow/) for `JUICEFS_CONFIG_FILE`, `JUICEFS_BUCKET`, and `controller.appStorageClass`.
- [Managing App Lifecycle](/topics/applications-managing-app-lifecycle/) for archived applications and volumes.
- [Managing Resource Limits](/topics/applications-managing-resource-limits/) for CPU and memory limits.
