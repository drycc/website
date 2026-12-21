---
title: Users and Registration
linkTitle: Users and Registration
description: Learn how to register users and authenticate with Drycc Workflow
weight: 2
---

Workflow uses the passport component to create and authorize users. It can be configured for LDAP authentication or you can browse the passport website to register users.

## Create the First Administrator

The Workflow installer creates the initial administrator from `passport.adminUsername` and `passport.adminPassword`. When the password is empty, the chart generates a random one during the first install; read it from the platform Secret or set both values explicitly for reproducible installs.

Registration is `admin_only` by default (`controller.registrationMode`). In this mode, new accounts are created only when an administrator adds them; open `https://drycc-passport.<platformDomain>` to manage accounts, or set the registration mode to `enabled` to allow open registration. See [Tuning Component Settings](../managing-workflow/tuning-component-settings.md#customizing-the-controller).

## Login to Workflow

If you already have an account, use `drycc login` to authenticate against the Drycc Workflow API. Complete the sign-in in the browser window that opens; the CLI waits for authorization before writing the client configuration.

    $ drycc login https://drycc.example.com
    Opening browser to https://drycc.example.com/v2/login/drycc/?key=4ccc81ee2dce4349ad5261ceffe72c71
    Waiting for login... .o.Logged in as drycc
    Configuration file written to /root/.drycc/client.json

## Logout from Workflow

Logout of an existing controller session using `drycc logout`.

    $ drycc logout
    Logged out as drycc

## Verify Your Session

You can verify your client configuration by running `drycc whoami`.

    $ drycc whoami
    You are drycc at https://drycc.example.com

{{% alert title="Note" color="info" %}}
Session and client configuration is stored in the `~/.drycc/client.json` file.
{{% /alert %}}

[controller]: ../understanding-workflow/components.md#controller
