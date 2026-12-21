---
title: Managing App Lifecycle
linkTitle: Managing App Lifecycle
description: Learn how to track changes, roll back releases, archive applications, inspect quotas, and manage application access throughout the lifecycle.
weight: 7
---

## Track Application Changes

Drycc Workflow tracks all changes to your application. Application changes result from either new application code pushed to the platform (via `git push drycc master`), or updates to application configuration (via `drycc config set KEY=VAL`).

Each time a build or configuration change is made to your application, a new [release][] is created. These release numbers increase monotonically.

You can see a record of changes to your application using `drycc releases`:

```
$ drycc releases
OWNER    STATE      VERSION    CREATED                 SUMMARY
dev      succeed    v3         2023-12-04T10:17:46Z    dev deleted PIP_INDEX_URL, DISABLE_COLLECTSTATIC
dev      succeed    v2         2023-12-01T10:20:22Z    dev added IMAGE_PULL_POLICY, PIP_INDEX_URL, PORT, DISABLE_COLLEC[...]
dev      succeed    v1         2023-11-30T17:54:57Z    dev created initial release
```

## Rollback a Release

Drycc Workflow supports rolling back to previous releases. If buggy code or an errant configuration change is pushed to your application, you may roll back to a previously known good release.

{{% alert title="Note" color="info" %}}
All rollbacks create a new, numbered release. The new release references the build/code and configuration from the desired rollback point.
{{% /alert %}}

In this example, the application is currently running release v4. Using `drycc releases rollback v2` tells Workflow to deploy the build and configuration that was used for release v2. This creates a new release named v5 whose contents are the source and configuration from release v2:

```
$ drycc releases
OWNER    STATE      VERSION    CREATED                 SUMMARY
dev      succeed    v3         2023-12-04T10:17:46Z    dev deleted PIP_INDEX_URL, DISABLE_COLLECTSTATIC
dev      succeed    v2         2023-12-01T10:20:22Z    dev added IMAGE_PULL_POLICY, PIP_INDEX_URL, PORT, DISABLE_COLLEC[...]
dev      succeed    v1         2023-11-30T17:54:57Z    dev created initial release

$ drycc releases rollback v2
Rolled back to v2

$ drycc releases
OWNER    STATE      VERSION    CREATED                 SUMMARY
dev      succeed    v4         2023-12-04T10:20:46Z    dev rolled back to v2
dev      succeed    v3         2023-12-04T10:17:46Z    dev deleted PIP_INDEX_URL, DISABLE_COLLECTSTATIC
dev      succeed    v2         2023-12-01T10:20:22Z    dev added IMAGE_PULL_POLICY, PIP_INDEX_URL, PORT, DISABLE_COLLEC[...]
dev      succeed    v1         2023-11-30T17:54:57Z    dev created initial release
```

To roll back only the web process type:

```
$ drycc releases rollback web v3
Rolled back to v3
```

## Run One-off Administration Tasks

Drycc applications [use one-off processes for admin tasks][] like database migrations and other commands that must run against the live application.

Use `drycc run` to execute commands on the deployed application:

```
$ drycc run -- 'ls -l'
Running `ls -l`...

total 28
-rw-r--r-- 1 root root  553 Dec  2 23:59 LICENSE
-rw-r--r-- 1 root root   60 Dec  2 23:59 Procfile
-rw-r--r-- 1 root root   33 Dec  2 23:59 README.md
-rw-r--r-- 1 root root 1622 Dec  2 23:59 pom.xml
-rw-r--r-- 1 root root   25 Dec  2 23:59 system.properties
drwxr-xr-x 3 root root 4096 Dec  2 23:59 src
drwxr-xr-x 6 root root 4096 Dec  3 00:00 target
```

## Manage Access with Workspaces

Applications belong to a workspace. Workspace membership replaces app-level permissions: a user's role in the workspace determines what they can do with every app in that workspace.

| Role | Capabilities |
|------|--------------|
| `admin` | Manage workspace membership, create and transfer apps, archive and unarchive apps, and administer all app resources. |
| `member` | Deploy and manage applications in the workspace. |
| `viewer` | Read-only access to applications in the workspace. |

Use `drycc workspaces invite` to add a user to a workspace, and `drycc workspaces remove` to revoke access:

```
$ drycc workspaces invite myworkspace user@example.com
Inviting user@example.com to myworkspace... done
```

Use `drycc workspaces update` to change a member's role or alert settings, and `drycc workspaces info` to inspect workspace membership and permissions:

```
$ drycc workspaces update myworkspace user@example.com --role=admin --alerts=true
Updating user@example.com in myworkspace... done, user@example.com is now role=admin alerts=true in myworkspace
```

To move an app between workspaces, use `drycc apps transfer`. You must be an admin of both the current workspace and the target workspace:

```
$ drycc apps transfer targetworkspace -a peachy-waxworks
Transferring peachy-waxworks to targetworkspace... done
```

See [Workspaces and Access](../users/workspaces.md) for the complete workspace lifecycle, roles, and invitation flow.

## Archive and Restore an Application

Archiving stops all workloads in an application namespace while preserving its builds, releases, configuration, volumes, and data. Use it for applications that should stay provisioned but must not consume compute resources.

```
$ drycc apps archive -a peachy-waxworks
Archiving peachy-waxworks... done
```

Restore the application with `drycc apps unarchive`:

```
$ drycc apps unarchive -a peachy-waxworks
Unarchiving peachy-waxworks... done
```

Both commands require the `admin` role in the application's workspace. Archiving sets the selected process types to zero replicas and disables autoscaling scale-up; unarchiving restores the replica counts and autoscaling behavior that were recorded before the archive.

## Inspect Application Resource Quota

When automatic quota provisioning is enabled, each application namespace has a managed `ResourceQuota` named `drycc-app`. View its hard limits and current usage with `drycc apps quota`:

```
$ drycc apps quota -a peachy-waxworks
Name: drycc-app

RESOURCE                    HARD    USED
count/deployments.apps      20      3
limits.cpu                  32      2
limits.memory               64Gi    4Gi
pods                        20      3
requests.storage            1Ti     200M
services                    20      4
```

The quota bounds the aggregate resources that all process types in the app can consume. A deployment that would exceed a hard limit is rejected by Kubernetes; scale down or remove unused resources before deploying again. Operators configure the default quota template with `config.resourceQuotaTemplate`; see [Tuning Component Settings](../managing-workflow/tuning-component-settings.md).

## Application Troubleshooting

Applications deployed on Drycc Workflow [treat logs as event streams][]. Drycc Workflow aggregates `stdout` and `stderr` from every [Container][] making it easy to troubleshoot problems with your application.

List the application's pods, then stream logs from the pod you want to inspect:

```
$ drycc ps
NAME                                RELEASE    STATE    PTYPE    STARTED
peachy-waxworks-v5-web-7d8f9c        v5         up       web      2023-12-04T10:20:46Z

$ drycc logs peachy-waxworks-v5-web-7d8f9c --follow
Dec  3 00:30:31 ip-10-250-15-201 peachy-waxworks[web.5]: INFO:oejsh.ContextHandler:started o.e.j.s.ServletContextHandler{/,null}
Dec  3 00:30:31 ip-10-250-15-201 peachy-waxworks[web.5]: INFO:oejs.Server:jetty-7.6.0.v20120127
Dec  3 00:30:31 ip-10-250-15-201 peachy-waxworks[web.5]: INFO:oejs.AbstractConnector:Started SelectChannelConnector@0.0.0.0:10005
```

Platform-wide log search is available in Grafana through Quickwit; see [Platform Logging](../managing-workflow/platform-logging.md).

## Deploy All Process Types Manually

Configuration, limits, and health check changes trigger automatic deployment when autodeploy is enabled. To deploy the latest release manually for every process type:

```
$ drycc releases deploy
```

Deploy only selected process types, optionally forcing a redeploy:

```
$ drycc releases deploy web worker --force
```

See [Managing App Configuration](managing-app-configuration.md#autodeploy) for `drycc autodeploy` and `drycc autorollback`.

[application]: ../reference-guide/terms.md#application
[container]: ../reference-guide/terms.md#container
[release]: ../reference-guide/terms.md#release
[treat logs as event streams]: http://12factor.net/logs
[use one-off processes for admin tasks]: http://12factor.net/admin-processes
[Procfile]: http://ddollar.github.io/foreman/#PROCFILE