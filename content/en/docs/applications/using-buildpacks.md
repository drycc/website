---
title: Using Buildpacks
linkTitle: Buildpacks
description: Deploy applications using Cloud Native Buildpacks, which transform code into executable containers.
weight: 2
---

Drycc supports deploying applications using [Cloud Native Buildpacks](https://buildpacks.io/). Buildpacks transform deployed code into executable containers following [CNB documentation](https://buildpacks.io/docs/).

## Add SSH Key

For buildpack-based deployments via `git push`, Drycc Workflow authenticates users using SSH keys. Each user must upload a unique SSH key.

- Generate an SSH key by following [these instructions](../users/ssh-keys.md#generate-an-ssh-key).
- Upload your SSH key using `drycc keys add`:

```
$ drycc keys add ~/.ssh/id_drycc.pub
Uploading id_drycc.pub to drycc... done
```

For more information about managing SSH keys, see [this guide](../users/ssh-keys.md#adding-and-removing-ssh-keys).

## Prepare an Application

Clone this example application to explore the buildpack workflow if you don't have an existing application:

    $ git clone https://github.com/drycc/samples.git
    $ cd samples/buildpacks/python

## Create an Application

Create an application on the [Controller][]:

    $ drycc create
    Creating application... done, created skiing-keypunch
    Git remote drycc added

## Push to Deploy

Deploy your application with `git push` (use the branch name of the sample repository, here `main`):

    $ git push drycc main
    ...
    ---> Building with Cloud Native Buildpacks
    ---> Python Buildpack
    ...
    ---> Done, skiing-keypunch:v2 deployed to Workflow

    To ssh://git@drycc.<your-domain>:2222/skiing-keypunch.git
     * [new branch]      main -> main

Add the application domain before requesting it:

    $ drycc domains add skiing-keypunch.example.com --ptype=web -a skiing-keypunch
    $ curl https://skiing-keypunch.example.com
    Powered by Drycc
    Release v2 on skiing-keypunch-v2-web-...

Use `curl --cacert drycc-ca.crt` (or `-k`) when the platform uses its default self-signed certificate; omit it for ACME or a publicly trusted certificate.

Drycc automatically detects buildpack applications and scales the `web` process type to 1 on first deployment.

Scale your application by adjusting the number of containers. For example, use `drycc scale web=3` to run 3 web containers.

## Included Buildpacks

Drycc includes these buildpacks for convenience:

* [Go Buildpack][]
* [Java Buildpack][]
* [Nodejs Buildpack][]
* [PHP Buildpack][]
* [Python Buildpack][]
* [Ruby Buildpack][]
* [Rust Buildpack][]

Drycc runs the `bin/detect` script from each buildpack to match your code.

## Using a Custom Builder

The platform builder is the default. To use a different CNB builder image, declare it in a `project.toml` in the application root:

```toml
[build]
builder = "registry.example.com/custom/buildpacks:latest"
```

The `[io.buildpacks] builder = "..."` form is also accepted. The builder reference must be a single image name. A workspace `.pack-builder` file is ignored and never read.

External buildpack declarations in `project.toml` (`build.buildpacks`) are rejected before pack runs; the selected builder image defines the available buildpacks.

## Using Private Repositories

Buildpacks that fetch dependencies from private repositories can use the `SSH_KEY` environment variable. Set it to a private key with access, either as a file path or as raw key material:

    $ drycc config set SSH_KEY=/home/user/.ssh/id_rsa
    $ drycc config set SSH_KEY="""-----BEGIN RSA PRIVATE KEY-----
    (...)
    -----END RSA PRIVATE KEY-----"""

The key is mounted into the build environment; it does not override the builder image.

## Builder Selection

Drycc selects the build method following these rules:

- Uses `container` if Dockerfile exists
- Uses `buildpack` if Procfile exists
- Defaults to `container` if both exist
- Override with `DRYCC_STACK=container` or `DRYCC_STACK=buildpack`


[controller]: ../understanding-workflow/components.md#controller
[builder]: ../understanding-workflow/components.md#builder
[Go Buildpack]: https://github.com/drycc/pack-images/tree/main/buildpacks/go
[Java Buildpack]: https://github.com/drycc/pack-images/tree/main/buildpacks/java
[Nodejs Buildpack]: https://github.com/drycc/pack-images/tree/main/buildpacks/node
[PHP Buildpack]: https://github.com/drycc/pack-images/tree/main/buildpacks/php
[Python Buildpack]: https://github.com/drycc/pack-images/tree/main/buildpacks/python
[Ruby Buildpack]: https://github.com/drycc/pack-images/tree/main/buildpacks/ruby
[Rust Buildpack]: https://github.com/drycc/pack-images/tree/main/buildpacks/rust
[Cloud Native Buildpacks]: https://buildpacks.io/
[GitHub settings]: https://github.com/settings/ssh
