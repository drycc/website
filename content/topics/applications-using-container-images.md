+++
title = "Using Docker Images"
description = "Deploy applications using container images from Drycc Container Registry or external registries."
+++

Drycc supports deploying applications using existing [Docker Image][]. This approach integrates well with Docker-based CI/CD pipelines.

## Prepare an Application

This guide deploys an existing container image. You can use any image that meets the requirements below; the examples use the public `docker.io/library/nginx` image. To build an image from a repository's Dockerfile, see [Using Dockerfiles](/topics/applications-using-dockerfiles/).

### Docker Image Requirements

Container images must meet these requirements for successful deployment:

* Use the `EXPOSE` directive to expose exactly one port for HTTP traffic.
* Ensure your application listens for HTTP connections on that port.
* Define the default process using the `CMD` directive.
* Include [bash](https://www.gnu.org/software/bash/) in the container image.

<aside class="docs-index-note" role="note">

**Note**

For private registries (such as GCR), set a `$PORT` environment variable that matches your `EXPOSE`d port. For example: `drycc config set PORT=5000`. See [Configuring Registry](/topics/installing-workflow-configuring-registry/#configuring-off-cluster-private-registry) for details.

</aside>

## Create an Application

Create an application on the [controller][]:

```
$ drycc create example-app --no-remote
Creating application... done, created example-app
```

<aside class="docs-index-note" role="note">

**Note**

For commands other than `drycc create`, the client uses the current directory name as the app name if not specified with `--app`.

</aside>

## Deploy the Application

Deploy from [DockerHub][] or a public registry using `drycc pull`:

```
$ drycc pull docker.io/library/nginx:latest -a example-app
Creating build...  done, v2
$ drycc domains add example-app.<platformDomain> --ptype=web -a example-app

$ curl https://example-app.<platformDomain>
<!DOCTYPE html>
```

Use `curl --cacert drycc-ca.crt` (or `-k`) when the platform uses its default self-signed certificate; omit it for ACME or a publicly trusted certificate.

Drycc automatically detects container images and scales the `web` process type to 1 on first deployment.

Scale your application by adjusting the number of containers. For example, use `drycc scale web=3` to run 3 web containers.

## Private Registry

Deploy images from private registries by attaching credentials using `drycc registry`. Use the same credentials as `docker login`.

Follow these steps for private Docker images:

1. Obtain registry credentials (such as [Quay.io Robot Account][] or [GCR.io Long Lived Token][])
2. Run `drycc registry set <username> <password> -a <application-name>`
3. Use `drycc pull` normally against private registry images

For [GCR.io Long Lived Token][], compact the JSON blob using [jq][] and use `_json_key` as the username:

```
drycc registry set _json_key "$(cat google_cloud_cred.json | jq -c .)"
```

When using private registries, Kubernetes manages image pulls directly. This improves security and speed, but requires setting the application port manually with `drycc config set PORT=80` before configuring registry credentials.

<aside class="docs-index-note" role="note">

**Note**

[GCR.io][] and [ECR][] with short-lived authentication tokens are not currently supported.

</aside>

[container]: /topics/reference-guide-terms/#container
[controller]: /topics/understanding-workflow-components/#controller
[Docker Image]: https://docs.docker.com/introduction/understanding-docker/
[DockerHub]: https://registry.hub.docker.com/
[CMD instruction]: https://docs.docker.com/reference/builder/#cmd
[Quay.io Robot Account]: https://docs.quay.io/glossary/robot-accounts.html
[GCR.io Long Lived Token]: https://cloud.google.com/artifact-registry/docs/docker/authentication
[jq]: https://stedolan.github.io/jq/
[GCR.io]: https://gcr.io
[ECR]: https://aws.amazon.com/ecr/
