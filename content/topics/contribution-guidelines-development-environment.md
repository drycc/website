+++
title = "Development Environment"
description = "This document is for developers who are interested in working directly on the Drycc codebase."
+++

In this guide, we walk you through the process of setting up a development environment that is suitable for hacking on most Drycc components.

We try to make it simple to hack on Drycc components. However, there are necessarily several moving pieces and some setup required. We welcome any suggestions for automating or simplifying this process.

<aside class="docs-index-note" role="note">

**Note**

Drycc components build and test inside the shared containerized development images (`go-dev` for Go components and `python-dev` for Python components). This keeps local tooling versions aligned with CI and minimizes the setup required on your workstation.

</aside>

If you're just getting into the Drycc codebase, look for GitHub issues with the label [easy-fix][]. These are more straightforward or low-risk issues and are a great way to become more familiar with Drycc.

## Prerequisites

In order to successfully compile and test Drycc binaries and build Container images of Drycc components, the following are required:

- [git][git]
- [Podman][podman] (in a non-Linux environment, you will additionally want [Podman Machine][machine])
- GNU Make
- [kubectl][] and Helm for deploying to a development cluster
- Go or Python for the component you are working on; use the version declared in the component's `go.mod` or Dockerfile

Component builds and tests normally run inside the shared `go-dev` / `python-dev` container images through the repository `Makefile`. Set `DEV_REGISTRY` and `CODENAME` as described in the component's `AGENTS.md` when running the containerized targets.

## Fork the Repository

Begin at GitHub by forking whichever Drycc project you would like to contribute to, then clone that fork locally:

```
$ git clone git@github.com:<username>/<component>.git
$ cd <component>
```

If you are going to be issuing pull requests to the upstream repository from which you forked, we suggest configuring Git so you can easily rebase your code to the upstream repository's main branch. The [most common][fork] approach is to add an `upstream` remote:

```
$ git remote add upstream https://github.com/drycc/<component>.git
```

### Alternative: Forking with a Pushurl

A number of Drycc contributors prefer to pull directly from `drycc/<component>`, but push to `<username>/<component>`. If that workflow suits you better, you can set it up this way:

```
$ git clone git@github.com:drycc/<component>.git
$ cd <component>
$ git config remote.origin.pushurl git@github.com:<username>/<component>.git
```

In this setup, fetching and pulling code will work directly with the upstream repository, while pushing code will send changes to your fork. This makes it easy to stay up to date, but also make changes and then issue pull requests.

## Make Your Changes

With your development environment set up and the code you wish to work on forked and cloned, you can begin making your changes.

## Test Your Changes

Drycc components each include a comprehensive suite of automated tests. See [testing][] for instructions on running the tests, including the shared `make test-style`, `make test-unit`, and `make test` targets and any component E2E suite.

## Deploying Your Changes

Although writing and executing tests are critical to ensuring code quality, most contributors will also want to deploy their changes to a live environment, whether to make use of those changes or to test them further. The remainder of this section documents the procedure for running officially released Drycc components in a development cluster and replacing any one of those with your customizations.

### Running a Kubernetes Cluster for Development

To run a Kubernetes cluster locally or elsewhere to support your development activities, refer to Drycc installation instructions [here](/topics/quickstart-overview/).

### Using a Development Registry

To facilitate deploying Container images containing your changes to your Kubernetes cluster, you need a Container registry that the cluster can pull from. Export the registry host and image prefix used by component Makefiles:

```
$ export DRYCC_REGISTRY=<registry host>[:port]
$ export IMAGE_PREFIX=<repository namespace>
```

Some Makefiles also accept `DEV_REGISTRY` / `CODENAME` for the shared build/test image. Use a registry reachable from your Kubernetes nodes; a public registry such as [Docker Hub][dh] or [quay.io][quay] works as well as a private one.

### Dev / Deployment Workflow

With a functioning Kubernetes cluster and the officially released Drycc components installed onto it, deployment and further testing of any Drycc component you have made changes to is facilitated by replacing the officially released component with a custom built image that contains your changes. Most Drycc components include Makefiles with targets specifically intended to facilitate this workflow with minimal friction.

In the general case, this workflow looks like this:

1. Update source code and commit your changes using `git`
2. Use `make build` to build a new Container image
3. Use `make deploy` to restart the component using the updated image

## Useful Commands

Once your customized Drycc component has been deployed, here are some helpful commands that will allow you to inspect your cluster and to troubleshoot, if necessary:

### See All Drycc Pods

```
$ kubectl --namespace=drycc get pods
```

### Describe a Pod

This is often useful for troubleshooting pods that are in pending or crashed states:

```
$ kubectl --namespace=drycc describe pod <pod name>
```

### Tail Logs

```
$ kubectl --namespace=drycc logs -f <pod name>
```

### Django Shell

Specific to [drycc/controller][controller]

```
$ kubectl --namespace=drycc exec -it <pod name> -- python manage.py shell
```

Have commands other Drycc contributors might find useful? Send us a PR!

## Pull Requests

Satisfied with your changes? Share them!

Please read [Submitting a Pull Request](/topics/contribution-guidelines-submitting-a-pull-request/). It contains a checklist of things you should do when proposing a change to any Drycc component.

[easy-fix]: https://github.com/search?q=org%3Adrycc+label%3Aeasy-fix+is%3Aissue+is%3Aopen&type=issues
[git]: https://git-scm.com/
[shellcheck]: https://github.com/koalaman/shellcheck
[podman]: https://podman.io/
[machine]: https://podman.io/docs/installation#macos
[controller]: https://github.com/drycc/controller
[kubectl]: https://kubernetes.io/docs/reference/kubectl/
[testing]: /topics/contribution-guidelines-testing/
[fork]: https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/fork-a-repo
[quay]: https://quay.io/
[dh]: https://hub.docker.com/
