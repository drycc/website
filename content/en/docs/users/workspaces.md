---
title: Workspaces and Access
linkTitle: Workspaces and Access
description: Learn how workspaces, roles, and invitations control access to applications in Drycc Workflow.
weight: 3
---

Every application in Drycc Workflow belongs to a **workspace**. A workspace groups applications and their collaborators, and it is the unit of access control: a user's role in a workspace applies to every application in that workspace. There are no app-level owner shares to manage separately.

A workspace also scopes client commands. The CLI stores the current workspace in the client profile, and `drycc apps list` lists only applications in that workspace. Set `DRYCC_WORKSPACE` to choose the workspace for non-interactive use.

## Roles

Workspace members have one of three roles:

| Role | Read | Deploy and modify | Manage members, transfer, archive |
|------|------|-------------------|-----------------------------------|
| `viewer` | Yes | No | No |
| `member` | Yes | Yes | No |
| `admin` | Yes | Yes | Yes |

The creator of a workspace becomes its first `admin`. Administrative actions such as deleting a workspace, changing another member's role, transferring an app to another workspace, and archiving or unarchiving an app require the `admin` role.

{{% alert title="Note" color="info" %}}
Commercial deployments can additionally suspend a workspace when its Organization payment is inactive. The Controller keeps enforcing local workspace membership; the commercial check only adds another gate for the workspace as a whole.
{{% /alert %}}

## List and Inspect Workspaces

```
$ drycc workspaces list
NAME             EMAIL                CREATED                 UPDATED
myworkspace     team@example.com     2025-01-10T09:00:00Z    2025-01-10T09:00:00Z

$ drycc workspaces info myworkspace
Name:      myworkspace
Email:     team@example.com
Created:   2025-01-10T09:00:00Z
Updated:   2025-01-10T09:00:00Z
Members:
           User:   admin
           Email:  admin@example.com
           Role:   admin
           Alerts: true
```

## Create a Workspace

```
$ drycc workspaces create myworkspace --email team@example.com
Creating Workspace... done, created myworkspace
```

The `--email` value is the workspace contact address. The creating user is added as an `admin`.

## Invite and Remove Members

Invite a collaborator by email:

```
$ drycc workspaces invite myworkspace user@example.com
Inviting user@example.com to myworkspace... done
```

When the platform can send email, the invitation contains an acceptance link. When `EMAIL_HOST` is not configured, the invitation is accepted immediately for an existing account.

Remove a member:

```
$ drycc workspaces remove myworkspace user@example.com
Removing user@example.com from myworkspace... done
```

A member can remove themselves to leave a workspace. Only an `admin` can remove another member. A workspace with a single member cannot lose that member.

## Change a Member's Role

```
$ drycc workspaces update myworkspace user@example.com --role=member --alerts=false
Updating user@example.com in myworkspace... done, user@example.com is now role=member alerts=false in myworkspace
```

Valid roles are `admin`, `member`, and `viewer`. The `--alerts` flag controls whether the member receives workspace alert notifications. Non-admin members can change their own alert setting, but they cannot change their own role or another member's settings.

## Switch the Default Workspace

```
$ drycc workspaces switch myworkspace
Switched to workspace myworkspace
Configuration file written to /home/testuser/.drycc/client.json
```

New applications are created in the selected workspace, and app commands resolve names within it. Use `DRYCC_WORKSPACE` instead of `workspaces switch` for CI and other non-interactive environments.

## Transfer an Application

An `admin` of both the current and the target workspace can move an application:

```
$ drycc apps transfer targetworkspace -a peachy-waxworks
Transferring peachy-waxworks to targetworkspace... done
```

Transfer keeps the application, its builds, releases, configuration, and volumes. The target workspace's app limit and commercial status apply after the transfer; if the target workspace has reached its app limit, the transfer fails with a conflict.

## Delete a Workspace

```
$ drycc workspaces delete myworkspace
 !    WARNING: Potentially Destructive Action
 !    This command will destroy the workspace: myworkspace
 !    To proceed, type "myworkspace" or re-run this command with --confirm=myworkspace

>
```

Only an `admin` can delete a workspace, and the workspace must have exactly one member. Delete or transfer its applications first.

## App Limits and Quotas

Each workspace has a maximum number of applications (`DRYCC_WORKSPACE_MAX_APPS`, default 10; zero disables the limit). Archived applications still count toward the limit. The limit rejects new applications and transfers into a full workspace; it never deletes existing applications.

Each application additionally has its own Kubernetes `ResourceQuota`. Inspect it with:

```
$ drycc apps quota -a peachy-waxworks
Name: drycc-app

RESOURCE                    HARD    USED
limits.cpu                  32      2
limits.memory               64Gi    4Gi
pods                        20      3
```

See [Managing App Lifecycle](../applications/managing-app-lifecycle.md) and [Managing Resource Limits](../applications/managing-resource-limits.md) for the application side of these controls.

[controller]: ../understanding-workflow/components.md#controller