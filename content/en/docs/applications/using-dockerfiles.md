---
title: Using Dockerfiles
linkTitle: Deploying with Dockerfiles
description: Deploy Docker-based applications to Drycc using Dockerfiles.
weight: 3
---

Drycc supports deploying applications using Dockerfiles. A [Dockerfile][] automates the process of building a [Container Image][] that defines your application's runtime environment. While Dockerfiles offer powerful customization, they require careful configuration to work with Drycc.

## Add SSH Key

For Dockerfile-based deployments via `git push`, Drycc Workflow authenticates users using SSH keys. Each user must upload a unique SSH key to the platform.

- Generate an SSH key by following [these instructions](../users/ssh-keys.md#generate-an-ssh-key).
- Upload your SSH key using `drycc keys add`:

```
$ drycc keys add ~/.ssh/id_drycc.pub
Uploading id_drycc.pub to drycc... done
```

For more information about managing SSH keys, see [this guide](../users/ssh-keys.md#adding-and-removing-ssh-keys).


## Prepare an Application

If you don't have an existing application, clone this example application to explore the Dockerfile workflow:

    $ git clone https://github.com/drycc/samples.git
    $ cd samples/dockerfile/python

### Dockerfile Requirements

Your Dockerfile must meet these requirements for successful deployment:

* Use the `EXPOSE` directive to expose exactly one port for HTTP traffic.
* Ensure your application listens for HTTP connections on that port.
* Define the default process using the `CMD` directive.
* Include [bash](https://www.gnu.org/software/bash/) in your container image.

{{% alert title="Note" color="info" %}}
If you use a private registry (such as GCR or others), set a `$PORT` environment variable that matches your `EXPOSE`d port. For example: `drycc config set PORT=5000`. See [Configuring Registry](../installing-workflow/configuring-registry/#configuring-off-cluster-private-registry) for details.
{{% /alert %}}


## Create an Application

Create an application on the [Controller][]:

    $ drycc create
    Creating application... done, created folksy-offshoot
    Git remote drycc added

## Push to Deploy

Deploy your application with `git push` (use the branch name of the sample repository, here `main`):

```
$ git push drycc main
...
-----> Building Docker image
-----> Pushing image to the platform registry
       Launching... done, v2

       folksy-offshoot deployed to Drycc
       https://folksy-offshoot.example.com

       To learn more, use `drycc help` or visit https://www.drycc.cc
```

Add the application domain before requesting it:

```
$ drycc domains add folksy-offshoot.example.com --ptype=web -a folksy-offshoot
$ curl https://folksy-offshoot.example.com
<h1>Powered by Drycc</h1>
```

Use `curl --cacert drycc-ca.crt` (or `-k`) when the platform uses its default self-signed certificate; omit it for ACME or a publicly trusted certificate.

Drycc automatically detects Dockerfile applications and scales the `web` process type to 1 on first deployment.

Scale your application by adjusting the number of containers. For example, use `drycc scale web=3` to run 3 web containers.

## Container Build Arguments

Drycc passes [Docker build arguments][build-args] from a `.build-arg` file in the application root. Each line is a `KEY=VALUE` pair:

```
$ cat .build-arg
POWERED_BY=Workflow
```

The same arguments can be declared per process type in a `.drycc/*.toml` manifest under `build.arg`:

```toml
ptype = "web"

[build]
docker = "Dockerfile"

[build.arg]
POWERED_BY = "Workflow"
```

Then use the argument in the Dockerfile:

```
ARG POWERED_BY
RUN echo "Powered by $POWERED_BY" > /etc/motd
```

Only values written into `.build-arg` or `.drycc` are passed to the build; application environment variables set with `drycc config set` are not forwarded automatically.

[build-args]: https://docs.docker.com/engine/reference/commandline/build/#set-build-time-variables---build-arg
[container]: ../reference-guide/terms.md#container
[controller]: ../understanding-workflow/components.md#controller
[Dockerfile]: https://docs.docker.com/reference/builder/
[Docker Image]: https://docs.docker.com/introduction/understanding-docker/
[CMD instruction]:  https://docs.docker.com/reference/builder/#cmd

[Container Image]: ../reference-guide/terms.md#container
