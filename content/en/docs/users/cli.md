---
title: Drycc Workflow  CLI
linkTitle: Command Line Interface
description: How to download, install, and start using the Drycc CLI. The Drycc CLI used to be part of the Drycc Toolbelt.
weight: 1
---

The Drycc Workflow command-line interface (CLI), or client, allows you to interact
with Drycc Workflow.

## Installation

Install the latest `drycc` client for Linux or Mac OS X with:
    $ curl -sfL https://www.drycc.cc/install-cli.sh | bash -

The installer puts `drycc` in your current directory, but you should move it
somewhere in your $PATH:

    $ ln -fs $PWD/drycc /usr/local/bin/drycc

## Getting Help

The Drycc client comes with comprehensive documentation for every command.
Use `drycc help` to explore the commands available to you:

    $ drycc help
    The Drycc command-line client issues API calls to a Drycc controller

    Usage:
      drycc [command]

    Shortcut Commands:
      login        Authenticate against a controller
      logout       Clear the current user session
      whoami       Display the current user
      create       Create a new application
      destroy      Destroy an application
      info         View info about an application
      open         Open the application in a browser
      run          Run a command in an ephemeral app container
      exec         Execute a command in a container
      logs         Print the logs for a container
      pull         imports an image and deploys as a new release
      scale        Scale process types of replicas

    Additional Commands:
      apps         Manage applications used to provide services
      addons       Manage addons for your applications
      auth         Manage authentication
      autodeploy   Manage autodeploy if or not for applications
      autorollback Manage autorollback if or not for application
      autoscale    Manage autoscale for applications
      builds       Manage builds created using 'git push'
      certs        Manage SSL endpoints for an app
      config       Manage environment variables that define app config
      domains      Manage and assign domain names to your applications
      gateways     Manage gateways for your applications
      git          Manage git for applications
      lifecycles   Manage application lifecycles
      healthchecks Manage application healthchecks
      keys         Manage ssh keys used for 'git push' deployments
      labels       Manage labels of application
      limits       Manage resource limits for your application
      workspaces   Manage workspaces
      ps           Manage processes inside an app
      pts          Manage process types inside an app
      plugins      Provides utilities for interacting with plugins
      registry     Manage private registry information for your application
      releases     Manage releases of an application
      routes       Manage routes for your applications
      routing      Manage routability of an application
      services     Manage services for your applications
      tags         Manage tags for application containers
      timeouts     Manage pods termination grace period
      tls          Manage TLS/SSL settings for applications
      tokens       Manage user tokens
      update       Update workflow cli to latest release
      volumes      Manage volumes for your applications
      version      Display client version
      help         Help about any command
      completion   Generate the autocompletion script for the specified shell

    Flags:
      -c, --config string       Path to configuration file (default "~/.drycc/client.json")
      -h, --help[=true|false]   Display help information

    Use "drycc [command] --help" for more information about a command.

To get help on subcommands, use `drycc help [subcommand]`:

    $ drycc help apps
    Manage applications used to provide services

    Usage:
      drycc apps [flags]
      drycc apps [command]

    Available Commands:
      create      Create a new application
      list        List accessible applications
      info        View info about an application
      quota       View resource quota for an application
      open        Open the application in a browser
      run         Run a command in an ephemeral app container
      archive     Archive an application
      unarchive   Unarchive an application
      destroy     Destroy an application
      transfer    Transfer app to another workspace

    Flags:
      -l, --limit int   Maximum number of results to display

    Global Flags:
      -c, --config string       Path to configuration file (default "~/.drycc/client.json")
      -h, --help[=true|false]   Display help information

    Use "drycc apps [command] --help" for more information about a command.

## Workspace commands

Drycc uses workspace-based collaboration. Use `drycc help workspaces` to manage workspace membership, invitations, and roles. See [Workspaces and Access](workspaces.md) for roles, invitations, and app limits.



    $ drycc help workspaces
    Manage workspaces

    Usage:
      drycc workspaces [flags]
      drycc workspaces [command]

    Available Commands:
      list        Lists workspaces for current user
      create      Create a workspace
      info        Print information about a workspace
      delete      Delete a workspace
      invite      Invite a user to a workspace
      remove      Remove a user from a workspace
      switch      Switch the default workspace
      update      Update a member's role and/or alerts in a workspace

    Flags:
      -l, --limit int   Maximum number of results to display

    Global Flags:
      -c, --config string       Path to configuration file (default "~/.drycc/client.json")
      -h, --help[=true|false]   Display help information

    Use "drycc workspaces [command] --help" for more information about a command.

## Command reference

Commands are grouped by the resource they manage. Every command accepts `--help`, and most application commands accept `--app` / `-a`.

| Group | Commands | Documentation |
|-------|----------|---------------|
| Applications | `apps`, `builds`, `releases`, `ps`, `pts`, `scale`, `git` | [Deploying an Application](../applications/deploying-apps.md), [Managing App Processes](../applications/managing-app-processes.md) |
| Configuration | `config`, `limits`, `labels`, `tags`, `timeouts`, `lifecycles`, `healthchecks`, `autodeploy`, `autorollback`, `autoscale` | [Configuring an Application](../applications/managing-app-configuration.md), [Managing App Metadata and Hooks](../applications/managing-app-metadata.md) |
| Networking | `domains`, `certs`, `tls`, `routing`, `gateways`, `services`, `routes` | [Domains and Routing](../applications/domains-and-routing.md), [SSL Certificates](../applications/ssl-certificates.md), [Managing App Gateway](../applications/managing-app-gateway.md) |
| Storage and services | `volumes`, `addons`, `registry` | [Managing App Volumes](../applications/managing-app-volumes.md), [Managing App Addons](../applications/managing-app-resources.md) |
| Collaboration | `workspaces`, `tokens`, `keys` | [Workspaces and Access](workspaces.md), [SSH Keys](ssh-keys.md) |

## Token commands

API tokens authenticate non-interactive clients such as Prometheus and CI jobs. Create one with:

```
$ drycc tokens add prometheus
```

The token value is printed once; copy it immediately. List the tokens visible to the current Controller and remove one by alias:

```
$ drycc tokens list
UUID                                    OWNER    ALIAS        KEY    CREATE                 UPDATED
34103c3b-077e-4e37-a9ad-29ba4324ad8b    admin    prometheus   ...    2025-01-10T09:00:00Z   2025-01-10T09:00:00Z

$ drycc tokens remove 34103c3b-077e-4e37-a9ad-29ba4324ad8b
```

Use the token with `DRYCC_TOKEN` and `DRYCC_ENDPOINT` for non-interactive CLI sessions. See [Managing App Metrics](../applications/managing-app-metrics.md) for a Prometheus scrape example.

## Support for Multiple Profiles

The CLI reads from the default `client` profile, which is located on your
workstation at `$HOME/.drycc/client.json`.

Easily switch between multiple Drycc Workflow installations or users by setting
the `$DRYCC_PROFILE` environment variable or by using the `-c` flag.

There are two ways to set the `$DRYCC_PROFILE` option.

1. Path to a json configuration file.
2. Profile name. If you set profile to just a name, it will be saved alongside the default profile,
   in `$HOME/.drycc/<name>.json`.

If the platform uses the default self-signed certificate, trust it with
`--ca-cert` (recommended), or add `--insecure` and accept the browser
certificate warning. Clusters using ACME or a publicly trusted external
certificate need neither. See
[TLS certificate verification](#tls-certificate-verification).

Examples:

    $ DRYCC_PROFILE=production drycc login https://drycc.production.com
    ...
    Opening browser to https://drycc.production.com/v2/login/drycc/?key=4ccc81ee2dce4349ad5261ceffe72c71
    Waiting for login... .o.Logged in as drycc
    Configuration file written to /home/testuser/.drycc/production.json
    $ DRYCC_PROFILE=~/config.json drycc login https://drycc.example.com --insecure
    ...
    Opening browser to https://drycc.example.com/v2/login/drycc/?key=4ccc81ee2dce4349ad5261ceffe72c71
    Waiting for login... .o.Logged in as drycc
    Configuration file written to /home/testuser/config.json

The configuration flag works identically to and overrides `$DRYCC_PROFILE`:

    $ drycc whoami -c ~/config.json
    You are drycc at https://drycc.example.com

## TLS certificate verification

The platform always serves HTTPS. Controller URLs without a scheme default to
`https://`, and `http://` URLs in older profiles or `DRYCC_ENDPOINT` are
upgraded automatically. When `CERTIFICATE_ISSUER` is `selfSigned` (the default
for private clusters), trust the platform certificate instead of disabling
verification:

    $ kubectl -n drycc get secret drycc-tls \
        -o go-template='{{index .data "tls.crt" | base64decode}}' > drycc-ca.crt
    $ drycc login https://drycc.<your-domain> --ca-cert drycc-ca.crt

`--ca-cert` keeps certificate verification enabled and stores the CA path in the
client profile, so later commands reuse it. For CI or environment-based
settings, set `DRYCC_CA_CERT` to the same file.

If the certificate cannot be obtained, `--insecure` skips verification (the
profile stores `ssl_verify: false`):

    $ drycc login https://drycc.<your-domain> --insecure

Prefer `--ca-cert`: `--insecure` removes protection against man-in-the-middle
attacks. ACME (`CERTIFICATE_ISSUER=acme`) and publicly trusted external
certificates need neither flag.

## Environment variables

| Variable | Purpose |
| --- | --- |
| `DRYCC_PROFILE` | Path to, or name of, the client profile. |
| `DRYCC_TOKEN` | Raw Controller token for non-interactive use. Requires `DRYCC_ENDPOINT`. |
| `DRYCC_ENDPOINT` | Controller URL for non-interactive use. Requires `DRYCC_TOKEN`. |
| `DRYCC_WORKSPACE` | Default workspace for non-interactive use. |
| `DRYCC_SSL_VERIFY` | `true`/`false`; `false` skips TLS verification (equivalent to `--insecure`). |
| `DRYCC_CA_CERT` | Path to a PEM CA file used to verify the controller. |
| `DRYCC_RESPONSE_LIMIT` | Default result limit for list commands. |
| `DRYCC_USER` | Username shown by `drycc whoami` in non-interactive mode. |

When either `DRYCC_TOKEN` or `DRYCC_ENDPOINT` is set, both must be set; these
environment settings take precedence over the profile and are read-only.

## Language

Command help and runtime output are available in English (`en_US`) and
Simplified Chinese (`zh_CN`). The CLI follows the standard locale variables
(`LC_ALL`, `LC_MESSAGES`, `LANG`) and falls back to English for unsupported
locales:

    $ LANG=zh_CN.UTF-8 drycc apps list --help
    $ LANG=zh_CN.UTF-8 drycc login https://drycc.<your-domain> --insecure

## Proxy Support

If your workstation uses a proxy to reach the network where the cluster lies,
set the `http_proxy` or `https_proxy` environment variable to enable proxy support:

    $ export http_proxy="http://proxyip:port"
    $ export https_proxy="http://proxyip:port"

{{% alert title="Note" color="info" %}}
Configuring a proxy is generally not necessary for local Minikube clusters.
{{% /alert %}}

## CLI Plugins

Plugins allow developers to extend the functionality of the Drycc Client, adding new commands or features.

If an unknown command is specified, the client will attempt to execute the command as a dash-separated command. In this case, `drycc resource:command` will execute `drycc-resource` with the argument list `command`. In full form:

    $ # these two are identical
    $ drycc accounts list
    $ drycc-accounts list

Any flags after the command will also be sent to the plugin as an argument:

    $ # these two are identical
    $ drycc accounts list --debug
    $ drycc-accounts list --debug

But flags preceding the command will not:

    $ # these two are identical
    $ drycc --debug accounts list
    $ drycc-accounts list
