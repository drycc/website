+++
title = "Deploy Your First App"
description = "Deploy an application using the Drycc CLI."
+++

## Determine Your Platform Domain and Hostname Values

Drycc Workflow requires a wildcard DNS record to dynamically map application names to the platform gateway.

You should already have DNS set up pointing to your platform gateway. In the examples below, `global.platformDomain` is `example.com`, so the Controller hostname is `drycc.example.com` and an application hostname is `proper-barbecue.example.com`. The Controller does not create an application domain automatically; add one with `drycc domains add` before sending traffic to the app.

## Login to Workflow

Workflow uses the passport component to create and authorize users. If you already have an account, use `drycc login` to authenticate against the Drycc Workflow API. Complete the sign-in in the browser window that opens; the CLI waits for authorization before writing the client configuration.

```
$ drycc login https://drycc.example.com
Opening browser to https://drycc.example.com/v2/login/drycc/?key=4ccc81ee2dce4349ad5261ceffe72c71
Waiting for login... .o.Logged in as admin
Configuration file written to /root/.drycc/client.json
```

With the default self-signed platform certificate, pass the platform CA with `--ca-cert drycc-ca.crt` (see [CLI TLS certificate verification](/topics/users-cli/#tls-certificate-verification)) or add `--insecure`. ACME and publicly trusted external certificates need neither.

## Deploy an Application

Drycc Workflow supports three different types of applications: Buildpacks, Dockerfiles, and Container Images. Our first application will be a simple buildpack-based application from the [drycc/samples][samples] repository.

Add your SSH key first (see [Users and SSH Keys](/topics/users-ssh-keys/)), then clone the sample and create the application:

```
$ git clone https://github.com/drycc/samples.git
$ cd samples/buildpacks/python
$ drycc create proper-barbecue
Creating application... done, created proper-barbecue
Git remote drycc added
```

Push the sample to build and deploy it:

```
$ git push drycc main
...
-----> Done, proper-barbecue:v2 deployed to Workflow
```

Add a hostname for the web process type:

```
$ drycc domains add proper-barbecue.example.com --ptype=web -a proper-barbecue
Adding proper-barbecue.example.com to proper-barbecue... done
```

Then send a request to the app. With a self-signed platform certificate, either trust the platform CA (`curl --cacert drycc-ca.crt ...`) or use `curl -k`; omit both when the platform uses ACME or a publicly trusted certificate:

```
$ curl https://proper-barbecue.example.com
Powered by Drycc
Release v2 on proper-barbecue-v2-web-...
```

<aside class="docs-index-note" role="note">

**Note**

If you see a 404 error, make sure you added the domain with `--ptype=web` and that the hostname resolves to the platform gateway.

</aside>

Workflow's gateway routes requests by hostname: `proper-barbecue.example.com` goes to your application, while `drycc.example.com` goes to the Workflow API service.

## Change Application Configuration

Next, let's change some configuration using the CLI. Our example app is built to read configuration from the environment. By using `drycc config set` we can change how the application behaves:

```
$ drycc config set POWERED_BY="Container Images + Kubernetes" -a proper-barbecue
Creating config... done
```

Behind the scenes, Workflow creates a new release for your application and uses Kubernetes to provide a zero-downtime rolling deploy to the new release!

Validate that our configuration change has worked:

```
$ curl https://proper-barbecue.example.com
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

<aside class="docs-index-note" role="alert">

**Note**

In order to have permission to push an app you must add an SSH key to your user on the Drycc Workflow.

For more information, please check [Users and SSH Keys](/topics/users-ssh-keys/) and [Troubleshooting Workflow](/topics/troubleshooting-workflow/).

</aside>

* Roll back to a previous release with `drycc releases rollback -a proper-barbecue`
* See application logs with `drycc logs <pod>` or search them in Grafana
* Try one of our other example applications like:
    * [drycc/ruby-getting-started](https://github.com/drycc/ruby-getting-started)
    * [drycc/python-getting-started](https://github.com/drycc/python-getting-started)
    * [drycc/php-getting-started](https://github.com/drycc/php-getting-started)
* Read about using application [Buildpacks](/topics/applications-using-buildpacks/) or [Dockerfiles](/topics/applications-using-dockerfiles/)
* Join our [GitHub Discussions](https://github.com/orgs/drycc/discussions) and meet the team!

[samples]: https://github.com/drycc/samples
