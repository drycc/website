+++
title = "Tuning Component Settings"
description = "Helm Charts are a set of Kubernetes manifests that reflect best practices for deploying an application or service on Kubernetes."
+++

Fetch the Workflow chart values with `helm show values oci://registry.drycc.dev/drycc/charts/workflow > values.yaml`,
then edit them before running `helm upgrade --install`.

There are a few ways to customize the respective component:

 - If the value is exposed in the `values.yaml` file as derived above, one may modify the section of the component to tune these settings.  The modified value(s) will then take effect at chart installation or release upgrade time via either of the two respective commands:

    ```
    $ helm upgrade --install drycc oci://registry.drycc.dev/drycc/charts/workflow \
        --namespace drycc \
        -f values.yaml
    ```

 - If the value hasn't yet been exposed in the `values.yaml` file, one may edit the component deployment with the tuned setting.  Here we edit the `drycc-controller` deployment:

    ```
    $ kubectl --namespace drycc edit deployment drycc-controller
    ```

    Add/edit the setting via the appropriate environment variable and value under the `env` section and save.  The updated deployment will recreate the component pod with the new/modified setting.

 - Lastly, one may also fetch and edit the chart as served by version control/the chart repository itself:

    ```
    $ helm pull oci://registry.drycc.dev/drycc/charts/workflow --untar
    $ $EDITOR workflow/charts/controller/templates/controller-deployment.yaml
    ```

    Then run `helm upgrade --install drycc ./workflow --namespace drycc` to apply the changes.

## Setting Resource limits

You can set resource limits to Workflow components by modifying the values.yaml file fetched
earlier. This file has a section for each Workflow component. To set a limit to any Workflow
component just add `resources` in the section and set them to the appropriate values.

Below is an example of how the builder section of `values.yaml` might look with CPU and memory
limits set:

```
builder:
  imageOrg: "drycc"
  imagePullPolicy: "Always"
  imageTag: "canary"
  resources:
    limits:
      cpu: 1000m
      memory: 2048Mi
    requests:
      cpu: 500m
      memory: 1024Mi
```

## Customizing the Builder

The following environment variables are tunable for the [Builder][] component:

Setting                     | Description
--------------------------- | ---------------------------------
DEBUG                       | Enable debug log output (default: false)
BUILDER_POD_NODE_SELECTOR   | A node selector setting for builder job. As it may sometimes consume a lot of node resources, one may want a given builder job to run in a specific node only, so it won't affect critical nodes. for example `pool:testing,disk:magnetic`

## Customizing the Controller

The following environment variables are tunable for the [Controller][] component:

Setting                                         | Description
----------------------------------------------- | ---------------------------------
REGISTRATION_MODE                               | set registration to "enabled", "disabled", or "admin_only" (default: "admin_only")
GUNICORN_WORKERS                                | number of [gunicorn][] workers spawned to process requests (default: CPU cores * 4 + 1)
RESERVED_NAMES                                  | a comma-separated list of names which applications cannot reserve for routing (default: "drycc, drycc-builder")
DRYCC_DEPLOY_HOOK_URLS                          | a comma-separated list of URLs to send [deploy hooks][] to.
DRYCC_DEPLOY_HOOK_SECRET_KEY                    | a private key used to compute the HMAC signature for deploy hooks.
DRYCC_DEPLOY_REJECT_IF_PROCFILE_MISSING         | rejects a deploy if the previous build had a Procfile but the current deploy is missing it. A 409 is thrown in the API. Prevents accidental process types removal. (default: "false", allowed values: "true", "false")
DRYCC_DEPLOY_PROCFILE_MISSING_REMOVE            | when turned on (default) any missing process type in a Procfile compared to the previous deploy is removed. When set to false will allow an empty Procfile to go through without removing missing process types, note that new images, configs and so on will get updated on all proc types.  (default: "true", allowed values: "true", "false")
DRYCC_DEFAULT_CONFIG_TAGS                       | set tags for all applications by default, for example: '{"role": "worker"}'. (default: '')
DRYCC_WORKSPACE_MAX_APPS                       | maximum number of Apps per Workspace; zero disables the limit (default: 10)
DRYCC_RESOURCE_QUOTA_TEMPLATE                 | Django template rendered into the managed `drycc-app` ResourceQuota in each App namespace; an empty template disables automatic provisioning

### LDAP authentication settings

Configuration options for LDAP authentication are detailed [here](https://django-auth-ldap.readthedocs.io/en/latest/reference.html).

The following environment variables are available for enabling LDAP
authentication of user accounts in the [Passport][] component:

Setting            | Description
-------------------| ---------------------------------
LDAP_ENDPOINT      | The URI of the LDAP server. If not specified, LDAP authentication is not enabled (default: "", example: ```ldap://hostname```).
LDAP_BIND_DN       | The distinguished name to use when binding to the LDAP server (default: "")
LDAP_BIND_PASSWORD | The password to use with LDAP_BIND_DN (default: "")
LDAP_USER_BASEDN   | The distinguished name of the search base for user names (default: "")
LDAP_USER_FILTER   | The name of the login field in the users search base (default: "username")
LDAP_GROUP_BASEDN  | The distinguished name of the search base for user's groups names (default: "")
LDAP_GROUP_FILTER  | The filter for user's groups (default: "", example: ```objectClass=person```)

### Global and per application settings

Setting                                         | Description
----------------------------------------------- | ---------------------------------
DRYCC_DEPLOY_BATCHES                             | the number of pods to bring up and take down sequentially during a scale (default: number of available nodes)
DRYCC_DEPLOY_TIMEOUT                             | deploy timeout in seconds per deploy batch (default: 120)
IMAGE_PULL_POLICY                               | the Kubernetes [image pull policy][pull-policy] for application images (default: "IfNotPresent") (allowed values: "Always", "IfNotPresent")
KUBERNETES_DEPLOYMENTS_REVISION_HISTORY_LIMIT   | how many [revisions][kubernetes-deployment-revision] Kubernetes keeps around for a given Deployment (default: all revisions)
KUBERNETES_POD_TERMINATION_GRACE_PERIOD_SECONDS | how many seconds Kubernetes waits for a pod to finish work after a SIGTERM before sending SIGKILL (default: 30)

See the [Deploying Apps][] guide for more detailed information on those.


## Customizing Fluentbit

The following values can be changed in the `values.yaml` file or by using the `--values` flag with the Helm CLI.

Key               | Description
------------------| ---------------------------------
config.service    | The service section defines the global properties of the service.
config.inputs     | An input section defines a source (related to an input plugin).
config.filters    | A filter section defines a filter (related to a filter plugin)
config.outputs    | The outputs section specifies a destination that certain records should follow after a Tag match.

For more information about the various variables that can be set please see the [fluentbit](https://github.com/drycc/fluentbit).


## Customizing the Monitor

### [Grafana](https://grafana.com/)
Grafana is exposed at `https://drycc-grafana.<platformDomain>` and authenticates users through Passport; self-service signups are disabled. The following values are available in the `grafana` section of the Workflow chart:

Setting | Default Value | Description
----------------- | -------------- |------------ |
adminUsername | "" (generated) | Local administrator username stored in the `grafana-creds` Secret.
adminPassword | "" (generated) | Local administrator password stored in the `grafana-creds` Secret.
persistence.enabled | false | Persist Grafana data across Pod restarts.
databaseUrl | "" (in-cluster database) | External PostgreSQL URL when `database.enabled=false`.

For additional Grafana settings, override `grafana.environment` or see the [Grafana configuration template](https://github.com/drycc/grafana/blob/main/charts/grafana/templates/grafana-configmap.yaml).


### [Victoriametrics](https://victoriametrics.com/)
You can find a list of values that can be set using environment variables [here](https://github.com/drycc/victoriametrics).

## Customizing the Registry

The [Registry][] component can be tuned by following the
[distribution config doc](https://distribution.github.io/distribution/about/configuration/).

[Deploying Apps]: /topics/applications-deploying-apps/
[builder]: /topics/understanding-workflow-components/#builder
[controller]: /topics/understanding-workflow-components/#controller
[passport]: /topics/understanding-workflow-components/#passport
[database]: /topics/understanding-workflow-components/#database
[deploy hooks]: /topics/managing-workflow-deploy-hooks/#http-post-hook
[Deployments]: https://kubernetes.io/docs/concepts/workloads/controllers/deployment/
[downward-api]: https://kubernetes.io/docs/tasks/inject-data-application/downward-api-volume-expose-pod-information/
[gunicorn]: http://gunicorn.org/
[kubernetes-deployment-revision]: https://kubernetes.io/docs/concepts/workloads/controllers/deployment/#revision-history-limit
[pull-policy]: https://kubernetes.io/docs/concepts/containers/images/#image-pull-policy
[registry]: /topics/understanding-workflow-components/#registry
[ReplicationControllers]: https://kubernetes.io/docs/concepts/workloads/controllers/replicationcontroller/
