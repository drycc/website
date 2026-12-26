+++
title = "Managing App Metadata and Hooks"
description = "Configure application labels, scheduler tags, termination grace periods, lifecycle hooks, routability, git remotes, and private registry credentials."
+++

Applications support metadata and runtime settings beyond configuration variables and resource limits. This page covers the `drycc labels`, `drycc tags`, `drycc timeouts`, `drycc lifecycles`, `drycc routing`, `drycc git`, and `drycc registry` commands.

## Labels

Labels are free-form key/value pairs attached to the application record. They are intended for administration and maintenance information, such as the owning team or source repository, and are not sent to the Kubernetes scheduler.

```
$ drycc labels set git_repo=https://github.com/drycc/workflow team=platform -a peachy-waxworks
Applying labels on peachy-waxworks... done

$ drycc labels list -a peachy-waxworks
KEY        VALUE
git_repo   https://github.com/drycc/workflow
team       platform
```

Remove labels with `drycc labels unset git_repo team -a peachy-waxworks`. Labels are also shown by `drycc apps info`.

## Tags

Tags are key/value pairs added to the pod `nodeSelector` of a process type. Use them to restrict workloads to nodes with matching scheduler metadata:

```
$ drycc tags set environ=prod rack=1 --ptype=web -a peachy-waxworks
Applying tags... done

$ drycc tags list -a peachy-waxworks
PTYPE    KEY        VALUE
web      environ    prod
web      rack       1
```

Remove a tag with `drycc tags unset environ --ptype=web -a peachy-waxworks`. If no node matches the selector, the process type cannot be scheduled.

## Termination Grace Period

The termination grace period is the time Kubernetes waits after sending a stop signal before forcefully killing a container. Set it per process type, in seconds:

```
$ drycc timeouts set web=30 worker=60 -a peachy-waxworks
Applying timeouts... done

$ drycc timeouts list -a peachy-waxworks
PTYPE    TIMEOUT
web      30
worker   60
```

Remove a process type's override with `drycc timeouts unset web -a peachy-waxworks`. When no timeout is set, the default is 30 seconds, or the value controlled by the Controller (`KUBERNETES_POD_TERMINATION_GRACE_PERIOD_SECONDS`).

## Lifecycle Hooks

Lifecycle hooks run commands at defined points in a container's life. Drycc supports two handlers:

| Handler | When it runs | Failure behavior |
|---------|--------------|------------------|
| `post_start` | Immediately after the container is created | The container is terminated and restarted according to its restart policy. |
| `pre_stop` | Immediately before the container is terminated | The handler must complete before the stop signal is sent; otherwise the container enters its termination grace period and is then forcefully terminated. |

Each handler supports four action types:

| Action | Behavior |
|--------|----------|
| `http_get` | Sends an HTTP GET; status codes 200–399 succeed. Requires a port, and accepts `--path` and `--headers`. |
| `exec` | Runs a command in the container; exit code 0 succeeds. |
| `tcp_socket` | Opens a TCP connection; a successful connection succeeds. Requires a port. |
| `sleep` | Waits for the given number of seconds. |

Examples:

```
# HTTP GET after start
$ drycc lifecycles set post_start http_get --path=/health -- 8000 -a peachy-waxworks

# Run a command before stop
$ drycc lifecycles set pre_stop exec -- /bin/sh -c "sleep 5" -a peachy-waxworks

# Send a different stop signal
$ drycc lifecycles set pre_stop exec --stop-signal=SIGQUIT -- /bin/cleanup -a peachy-waxworks
```

List hooks:

```
$ drycc lifecycles list -a peachy-waxworks
```

Remove a handler with `drycc lifecycles unset post_start -a peachy-waxworks`. Hooks apply to the process type selected with `--ptype` (default `web`).

## Routability

Routing is enabled by default, which makes the application reachable through its gateway routes. Disable it to keep the application running without serving external traffic:

```
$ drycc routing disable -a peachy-waxworks
Disabling routing for peachy-waxworks... done

$ drycc routing info -a peachy-waxworks
Routing is disabled.
```

Enable it again with `drycc routing enable -a peachy-waxworks`.

## Git Remotes

Add a `drycc` git remote to the current repository:

```
$ drycc git remote -a peachy-waxworks
Git remote drycc successfully created for app peachy-waxworks.
```

Remove all Drycc remotes for an application:

```
$ drycc git remove -a peachy-waxworks
Git remotes for app peachy-waxworks removed.
```

`drycc create` adds the remote automatically unless `--no-remote` is passed. Use `--force` to replace a remote that points at a different application.

## Private Registry Credentials

When an application's image comes from a private registry, store the registry credentials on the application:

```
$ drycc registry set _json_key "$(cat google_cloud_cred.json | jq -c .)" -a peachy-waxworks
Applying registry information... done

PTYPE    USERNAME    PASSWORD
web      _json_key   {...}
```

Remove the credentials with `drycc registry unset -p web -a peachy-waxworks`. See [Using Docker Images](/topics/applications-using-container-images/#private-registry) for the full private registry workflow.

## Related Topics

- [Configuring an Application](/topics/applications-managing-app-configuration/) for environment variables, health checks, autodeploy, and autorollback.
- [Managing Resource Limits](/topics/applications-managing-resource-limits/) for CPU and memory plans.
- [Managing App Processes](/topics/applications-managing-app-processes/) for scaling and process types.
