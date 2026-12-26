+++
title = "Managing App Addons"
description = "Learn how to inspect the addon catalog, create addons from TOML, read connection credentials, and remove addons from Drycc applications."
+++

An **addon** is a managed backing service, such as a database, cache, or message queue, that Drycc provisions for an application. Addons are managed per application through the Crossplane-based addon platform and a provider such as [drycc-addons/provider-helm](https://github.com/drycc-addons/provider-helm): the Controller creates one namespaced composite resource per instance, and the provider provisions the backing service and publishes its connection Secret.

## Browse the Addon Catalog

List the addon classes available in the platform catalog:

```
$ drycc addons classes
NAME       KIND       DESCRIPTION
generic    Generic    Generic application workload — deploy any container image with platform-enforced resource limits and optional persistent storage
valkey     Valkey     Valkey high-performance in-memory data structure store
```

Show the plans and configurable fields of one class:

```
$ drycc addons classes valkey
```

The detailed output is a TOML document containing the class `name`, `description`, `kind`, `storage_model`, and a list of `plans`. Each plan lists its defaults, the values it overrides, and the parameter paths that may be set at create or update time.

## List Addons Attached to an Application

```
$ drycc addons list -a peachy-waxworks
NAME          KIND       PLAN
my-valkey     Valkey     micro
```

Running `drycc addons` without a subcommand has the same effect.

## Create or Update an Addon

Addons are created and updated by applying a TOML file. The file contains the instance name and the raw Controller API payload:

```toml
name = "my-valkey"
kind = "valkey"
plan = "micro"

[parameters]
```

Apply the file:

```
$ drycc addons apply addon.toml -a peachy-waxworks
Applying addon my-valkey to peachy-waxworks... done
```

- `name` is the addon instance name and must be unique within the application.
- `kind` selects an addon class from `drycc addons classes`.
- `plan` selects one of the class's plans.
- `parameters` contains plan-specific settings. Only fields allowed by the selected plan are accepted.

Applying a file for an existing instance updates that instance. The addon kind cannot be changed after creation.

## View Addon Details

```
$ drycc addons info my-valkey -a peachy-waxworks
name = "my-valkey"
kind = "Valkey"
plan = "micro"
multiplier = 1

[parameters]
```

The output is valid TOML and can be saved, edited, and applied again. Read-only fields such as `multiplier`, `created`, and `updated` are ignored by `apply`.

## Read Connection Credentials

```
$ drycc addons conn my-valkey -a peachy-waxworks
KEY          VALUE
host         valkey-my-valkey.peachy-waxworks.svc
port         6379
```

The connection values come from the addon's generated Secret. Pass the values to your application with `drycc config set`, for example:

```
$ drycc config set VALKEY_URL=redis://valkey-my-valkey.peachy-waxworks.svc:6379 -a peachy-waxworks
```

## Remove an Addon

```
$ drycc addons remove my-valkey -a peachy-waxworks
Removing addon my-valkey from peachy-waxworks... done
```

Removing an addon deletes its custom resource and the resources it owns, including its connection Secret. Unset any application configuration that references the addon first.

## Related Topics

- [Managing App Configuration](/topics/applications-managing-app-configuration/) for injecting connection values as environment variables.
- [Inter-app Communication](/topics/applications-inter-app-communication/) for reaching in-cluster Services directly.
- [Managing App Volumes](/topics/applications-managing-app-volumes/) for persistent file storage.
