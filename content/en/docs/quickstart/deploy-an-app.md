---
title: Deploy Your First App
description: Deploy an application using the Drycc CLI.
weight: 4
---

## Determine Your Host and Hostname Values

Drycc Workflow requires a wildcard DNS record to dynamically map application names to the platform gateway.

You should already have DNS set up pointing to your known host. The `$hostname` value can be calculated by prepending `drycc.` to the value set in `global.platformDomain`.

## Login to Workflow

Workflow uses the passport component to create and authorize users. If you already have an account, use `drycc login` to authenticate against the Drycc Workflow API. Complete the sign-in in the browser window that opens; the CLI waits for authorization before writing the client configuration.

```
$ drycc login https://drycc.example.com
Opening browser to https://drycc.example.com/v2/login/drycc/?key=4ccc81ee2dce4349ad5261ceffe72c71
Waiting for login... .o.Logged in as admin
Configuration file written to /root/.drycc/client.json
```

## Deploy an Application

Drycc Workflow supports three different types of applications: Buildpacks, Dockerfiles, and Container Images. Our first application will be a simple container image-based application, so you don't have to wrestle with checking out code.

Run `drycc create` to create a new application on Drycc Workflow. If you do not specify a name for your application, Workflow automatically generates a friendly (and sometimes funny) name.

```
$ drycc create --no-remote
Creating Application... done, created proper-barbecue
If you want to add a git remote for this app later, use `drycc git remote -a proper-barbecue`
```

Our application has been created and named `proper-barbecue`. As with the `drycc` hostname, any HTTPS traffic to `proper-barbecue` is automatically routed to your application pods by the platform gateway.

Let's use the CLI to tell the platform to deploy an application and then use curl to send a request to the app:

```
$ drycc pull drycc/example-go -a proper-barbecue
Creating build... done
$ curl -k https://proper-barbecue.$hostname
Powered by Drycc
```

{{% alert title="Note" color="info" %}}
If you see a 404 error, make sure you specified your application name with `-a <appname>`!
{{% /alert %}}

Workflow's gateway knows all about application names and automatically sends traffic to the right application. The gateway sends traffic for `proper-barbecue.example.drycc.com` to your app, just like `drycc.example.drycc.com` is sent to the Workflow API service. The `-k` flag accepts the default self-signed platform certificate; omit it when the platform uses ACME or a publicly trusted certificate.

## Change Application Configuration

Next, let's change some configuration using the CLI. Our example app is built to read configuration from the environment. By using `drycc config set` we can change how the application behaves:

```
$ drycc config set POWERED_BY="Container Images + Kubernetes" -a proper-barbecue
Creating config... done
```

Behind the scenes, Workflow creates a new release for your application and uses Kubernetes to provide a zero-downtime rolling deploy to the new release!

Validate that our configuration change has worked:

```
$ curl -k https://proper-barbecue.example.drycc.com
Powered by Container Images + Kubernetes
```

## Scale Your Application

Last, let's scale our application by adding more application processes. Using the CLI you can easily add and remove additional processes to service requests:

```
$ drycc scale web=2 -a proper-barbecue
Scaling processes... but first, coffee!
done in 36s

NAME                                RELEASE    STATE    PTYPE       STARTED
proper-barbecue-v18-web-rk644       v18        up       web         2023-12-08T03:09:25UTC
proper-barbecue-v18-web-0ag04       v18        up       web         2023-12-08T03:09:25UTC
```

Congratulations! You have deployed, configured, and scaled your first application using Drycc Workflow.

## Going Further

There is a lot more you can do with Drycc Workflow. Play around with the CLI:

{{% alert title="Note" color="danger" %}}
In order to have permission to push an app you must add an SSH key to your user on the Drycc Workflow.

For more information, please check [Users and SSH Keys](../users/ssh-keys/) and [Troubleshooting Workflow](../troubleshooting/).
{{% /alert %}}

* Roll back to a previous release with `drycc releases rollback -a proper-barbecue`
* See application logs with `drycc logs <pod>` or search them in Grafana
* Try one of our other example applications like:
    * [drycc/ruby-getting-started](https://github.com/drycc/ruby-getting-started)
    * [drycc/python-getting-started](https://github.com/drycc/python-getting-started)
    * [drycc/php-getting-started](https://github.com/drycc/php-getting-started)
* Read about using application [Buildpacks](../applications/using-buildpacks.md) or [Dockerfiles](../applications/using-dockerfiles.md)
* Join our [GitHub Discussions](https://github.com/orgs/drycc/discussions) and meet the team!
