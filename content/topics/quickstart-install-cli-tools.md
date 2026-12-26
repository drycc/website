+++
title = "Install CLI Tools"
description = "How to download and install the Drycc CLI tools."
+++

## Drycc Workflow Client CLI

The Drycc command-line interface (CLI) lets you interact with Drycc Workflow. Use the CLI to create, configure, and manage applications.

### Linux / macOS

Install the `drycc` client for Linux or macOS with:

```
$ curl -sfL https://drycc.dev/install-cli.sh | bash -
```

<aside class="docs-index-note" role="alert">

**Note**

Users in mainland China can use the following method to speed up installation:

```
$ curl -sfL https://drycc.dev/install-cli.sh | INSTALL_DRYCC_MIRROR=cn bash -
```

</aside>

### Windows

On Windows, open PowerShell and run:

```powershell
> irm https://drycc.dev/install-cli.ps1 | iex
```

<aside class="docs-index-note" role="alert">

**Note**

Users in mainland China can use the following method to speed up installation:

```powershell
> $env:INSTALL_DRYCC_MIRROR="cn"; irm https://drycc.dev/install-cli.ps1 | iex
```

</aside>

For other platforms, please visit: https://github.com/drycc/workflow-cli/releases

The installer places the `drycc` binary in your current directory, but you should move it somewhere in your $PATH:

```
$ sudo ln -fs $PWD/drycc /usr/local/bin/drycc
```

*or*:

```
$ sudo mv $PWD/drycc /usr/local/bin/drycc
```

Check your work by running `drycc version`:

```
$ drycc version
v1.10.2
```

Update the workflow CLI to the latest release:

```
$ drycc update
```

<aside class="docs-index-note" role="note">

**Note**

Note that version numbers may vary as new releases become available.

</aside>
