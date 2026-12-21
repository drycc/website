---
title: Managing App Addons
linkTitle: Managing App Addons
description: Learn how to inspect the addon catalog, create addons from TOML, read connection credentials, and remove addons from Drycc applications.
weight: 10
---

An **addon** is a managed backing service, such as a database, cache, or message queue, that Drycc provisions for an application. Addons are declared as Kubernetes custom resources through the Helm Broker and are managed per application. The older `drycc resources` service-catalog commands no longer exist; use `drycc addons` instead.

## Browse the Addon Catalog

List the addon classes available in the platform catalog:

```
$ drycc addons classes
NAME       KIND       DESCRIPTION
kafka      Kafka      Kafka event streaming platform
postgres   Postgres   PostgreSQL relational database
valkey     Valkey     Valkey in-memory data store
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
host         my-valkey
password     RzG87SJWG1
port         6379
username     default
```

The connection values come from the addon's generated Secret. Pass the values to your application with `drycc config set`, for example:

```
$ drycc config set VALKEY_URL=redis://default:RzG87SJWG1@my-valkey:6379 -a peachy-waxworks
```

## Remove an Addon

```
$ drycc addons remove my-valkey -a peachy-waxworks
Removing addon my-valkey from peachy-waxworks... done
```

Removing an addon deletes its custom resource and the resources it owns, including its connection Secret. Unset any application configuration that references the addon first.

## Related Topics

- [Managing App Configuration](managing-app-configuration.md) for injecting connection values as environment variables.
- [Inter-app Communication](inter-app-communication.md) for reaching in-cluster Services directly.
- [Managing App Volumes](managing-app-volumes.md) for persistent file storage.