---
title: Controller API v2.3
linkTitle: Controller API v2.3
description: This is the v2.3 REST API for the Controller.
weight: 6
---

## What's New

- Applications are scoped to workspaces. Customer-app requests are authorized by workspace role, and app creation, transfer, archive, and quota are workspace-aware.
- Gateway API resources are managed through the services, gateways, and routes endpoints.
- Addon classes and instances are managed through the `/v2/addon-classes/` and `/v2/apps/{name}/addons/` endpoints backed by the Crossplane addon platform.
- Application TLS follows the platform `certificateIssuer` mode (`selfSigned`, `acme`, or `external`) and exposes cert-manager events.
- `/v2/apps/{name}/logs` returns a normal string such as `log data` instead of `b'log data'`.
- App-level permission endpoints are gone; manage access through workspaces.


## Authentication

### Register a New User

Example Request:

```
POST /v2/auth/register/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json

{
    "username": "test",
    "password": "opensesame",
    "email": "test@example.com"
}
```

Optional Parameters:

```
{
    "first_name": "test",
    "last_name": "testerson"
}
```

Example Response:

```
HTTP/1.1 201 CREATED
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "id": 1,
    "last_login": "2014-10-19T22:01:00.601Z",
    "is_superuser": true,
    "username": "test",
    "first_name": "test",
    "last_name": "testerson",
    "email": "test@example.com",
    "is_staff": true,
    "is_active": true,
    "date_joined": "2014-10-19T22:01:00.601Z",
    "groups": [],
    "user_permissions": []
}
```

### Log in

Example Request:

```
POST /v2/auth/login/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json

{"username": "test", "password": "opensesame"}
```

Example Response:

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{"token": "abc123"}
```

### Cancel Account

Example Request:

```
DELETE /v2/auth/cancel/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 204 NO CONTENT
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
```

### Who Am I

Example Request:

```
GET /v2/auth/whoami/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "id": 1,
    "last_login": "2014-10-19T22:01:00.601Z",
    "is_superuser": true,
    "username": "test",
    "first_name": "test",
    "last_name": "testerson",
    "email": "test@example.com",
    "is_staff": true,
    "is_active": true,
    "date_joined": "2014-10-19T22:01:00.601Z",
    "groups": [],
    "user_permissions": []
}
```

### Regenerate Token

> **note**
>
> This command could require administrative privileges

Example Request:

```
POST /v2/auth/tokens/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Optional Parameters:

```
{
    "username" : "test"
    "all" : "true"
}
```

Example Response:

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{"token": "abc123"}
```

### Change Password

Example Request:

```
POST /v2/auth/passwd/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123

{
    "password": "foo",
    "new_password": "bar"
}
```

Optional parameters:

```
{"username": "testuser"}
```

> **note**
>
> Using the `username` parameter requires administrative privileges and makes the `password` parameter optional.

Example Response:

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
```

## Applications

### List all Applications

Applications are listed within a workspace. Pass the workspace name as a query parameter.

Example Request:

```
GET /v2/apps?workspace=exampleworkspace HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "count": 1,
    "next": null,
    "previous": null,
    "results": [
        {
            "created": "2014-01-01T00:00:00UTC",
            "id": "example-go",
            "uid": 1,
            "archived": false,
            "workspace": "exampleworkspace",
            "structure": {},
            "updated": "2014-01-01T00:00:00UTC",
            "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75"
        }
    ]
}
```

### Create an Application

Example Request:

```
POST /v2/apps/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123
```

Optional parameters:

```
{"id": "example-go"}
```

Example Response:

```
HTTP/1.1 201 CREATED
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "created": "2014-01-01T00:00:00UTC",
    "id": "example-go",
    "uid": 1,
    "archived": false,
    "workspace": "exampleworkspace",
    "structure": {},
    "updated": "2014-01-01T00:00:00UTC",
    "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75"
}
```

### Destroy an Application

Example Request:

```
DELETE /v2/apps/example-go/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 204 NO CONTENT
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
```

### List Application Details

Example Request:

```
GET /v2/apps/example-go/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "created": "2014-01-01T00:00:00UTC",
    "id": "example-go",
    "uid": 1,
    "archived": false,
    "workspace": "exampleworkspace",
    "structure": {},
    "updated": "2014-01-01T00:00:00UTC",
    "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75"
}
```

### Transfer an Application to Another Workspace

Updating an application now transfers it to another workspace. The caller must be an `admin` of both workspaces.

Example Request:

```
POST /v2/apps/example-go/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{
  "workspace": "targetworkspace"
}
```

Example Response:

```
HTTP/1.1 204 NO CONTENT
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
```

### Retrieve Application Logs

Example Request:

```
GET /v2/apps/example-go/logs/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Optional URL Query Parameters:

```
?log_lines=
```

Example Response:

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: text/plain

"16:51:14 drycc[api]: test created initial release\n"
```

### Run one-off Commands

```
POST /v2/apps/example-go/run/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{"command": "echo hi"}
```

Example Response:

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{"exit_code": 0, "output": "hi\n"}
```

## Certificates

### List all Certificates

Example Request:

```
GET /v2/certs HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
  "count": 1,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 22,
      "owner": "test",
      "san": [],
      "domains": [],
      "created": "2016-06-22.32.34:20Z",
      "updated": "2016-06-22.32.34:20Z",
      "name": "foo",
      "common_name": "bar.com",
      "fingerprint": "7A:CA:B8:50:FF:8D:EB:03:3D:AC:AD:13:4F:EE:03:D5:5D:EB:5E:37:51:8C:E0:98:F8:1B:36:2B:20:83:0D:C0",
      "expires": "2017-01-14T23:57:57Z",
      "starts": "2016-01-15T23:57:57Z",
      "issuer": "/C=US/ST=CA/L=San Francisco/O=Drycc/OU=Engineering/CN=bar.com/emailAddress=engineering@drycc.cc",
      "subject": "/C=US/ST=CA/L=San Francisco/O=Drycc/OU=Engineering/CN=bar.com/emailAddress=engineering@drycc.cc"
    }
  ]
}
```

### Get Certificate Details

Example Request:

```
GET /v2/certs/foo HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
  "id": 22,
  "owner": "test",
  "san": [],
  "domains": [],
  "created": "2016-06-22.32.34:20Z",
  "updated": "2016-06-22.32.34:20Z",
  "name": "foo",
  "common_name": "bar.com",
  "fingerprint": "7A:CA:B8:50:FF:8D:EB:03:3D:AC:AD:13:4F:EE:03:D5:5D:EB:5E:37:51:8C:E0:98:F8:1B:36:2B:20:83:0D:C0",
  "expires": "2017-01-14T23:57:57Z",
  "starts": "2016-01-15T23:57:57Z",
  "issuer": "/C=US/ST=CA/L=San Francisco/O=Drycc/OU=Engineering/CN=bar.com/emailAddress=engineering@drycc.cc",
  "subject": "/C=US/ST=CA/L=San Francisco/O=Drycc/OU=Engineering/CN=bar.com/emailAddress=engineering@drycc.cc"
}
```

### Create Certificate

Example Request:

```
POST /v2/certs/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{
    "name": "foo"
    "certificate": "-----BEGIN CERTIFICATE-----",
    "key": "-----BEGIN RSA PRIVATE KEY-----"
}
```

Example Response:

```
HTTP/1.1 201 CREATED
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
  "id": 22,
  "owner": "test",
  "san": [],
  "domains": [],
  "created": "2016-06-22.32.34:20Z",
  "updated": "2016-06-22.32.34:20Z",
  "name": "foo",
  "common_name": "bar.com",
  "fingerprint": "7A:CA:B8:50:FF:8D:EB:03:3D:AC:AD:13:4F:EE:03:D5:5D:EB:5E:37:51:8C:E0:98:F8:1B:36:2B:20:83:0D:C0",
  "expires": "2017-01-14T23:57:57Z",
  "starts": "2016-01-15T23:57:57Z",
  "issuer": "/C=US/ST=CA/L=San Francisco/O=Drycc/OU=Engineering/CN=bar.com/emailAddress=engineering@drycc.cc",
  "subject": "/C=US/ST=CA/L=San Francisco/O=Drycc/OU=Engineering/CN=bar.com/emailAddress=engineering@drycc.cc"
}
```

### Destroy a Certificate

Example Request:

```
DELETE /v2/certs/foo HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 204 NO CONTENT
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
```

### Attach a Domain to a Certificate

Example Request:

```
POST /v2/certs/foo/domain/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123

{
    "domain": "test.com"
}
```

Example Response:

```
HTTP/1.1 201 CREATED
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
```

### Remove a Domain from a Certificate

Example Request:

```
DELETE /v2/certs/foo/domain/test.com/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 204 NO CONTENT
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
```

### Enable or disable TLS

`POST /v2/apps/{name}/tls/` accepts one of the following payloads:

```
{"https_enforced": true}
{"certs_auto_enabled": true}
{"issuer": {"email": "ops@example.com", "server": "https://acme-v02.api.letsencrypt.org/directory", "key_id": "", "key_secret": ""}}
```

Example Request:

```
POST /v2/apps/example-go/tls/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{
  "https_enforced": true
}
```

Example Response:

```
HTTP/1.1 201 CREATED
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "created": "2014-01-01T00:00:00UTC",
    "app": "example-go",
    "https_enforced": true,
    "certs_auto_enabled": false,
    "issuer": {
        "email": "anonymous@cert-manager.io",
        "server": "https://acme-v02.api.letsencrypt.org/directory",
        "key_id": "",
        "key_secret": ""
    },
    "events": [],
    "updated": "2014-01-01T00:00:00UTC",
    "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75"
}
```

### Get TLS status

Example Request:

```
GET /v2/apps/example-go/tls/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "created": "2014-01-01T00:00:00UTC",
    "app": "example-go",
    "https_enforced": false,
    "certs_auto_enabled": true,
    "issuer": {
        "email": "ops@example.com",
        "server": "https://acme-v02.api.letsencrypt.org/directory",
        "key_id": "",
        "key_secret": ""
    },
    "events": [
        {
            "name": "example-go",
            "kind": "Issuer",
            "time": "2025-01-10T09:00:00Z",
            "type": "Ready",
            "status": "True",
            "message": "The ACME account was registered with the ACME server"
        }
    ],
    "updated": "2014-01-01T00:00:00UTC",
    "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75"
}
```

## Pods

### List all Pods

Example Request:

```
GET /v2/apps/example-go/pods/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "count": 1,
    "results": [
        {
            "name": "go-v2-web-e7dej",
            "release": "v2",
            "started": "2014-01-01T00:00:00Z",
            "state": "up",
            "type": "web"
        }
    ]
}
```

### List all Pods by Type

Example Request:

```
GET /v2/apps/example-go/pods/web/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "count": 1,
    "results": [
        {
            "name": "go-v2-web-e7dej",
            "release": "v2",
            "started": "2014-01-01T00:00:00Z",
            "state": "up",
            "type": "web"
        }
    ]
}
```

### Restart All Pods

Example Request:

```
POST /v2/apps/example-go/pods/restart/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

[
    {
        "name": "go-v2-web-atots",
        "release": "v2",
        "started": "2016-04-11T21:07:54Z",
        "state": "up",
        "type": "web"
    }
]
```

### Restart Pods by Type

Example Request:

```
POST /v2/apps/example-go/pods/web/restart/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

[
    {
        "name": "go-v2-web-atots",
        "release": "v2",
        "started": "2016-04-11T21:07:54Z",
        "state": "up",
        "type": "web"
    }
]
```

### Restart Pods by Type and Name

Example Request:

```
POST /v2/apps/example-go/pods/go-v2-web-atots/restart/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

[
    {
        "name": "go-v2-web-atots",
        "release": "v2",
        "started": "2016-04-11T21:07:54Z",
        "state": "up",
        "type": "web"
    }
]
```

### Scale Pods

Example Request:

```
POST /v2/apps/example-go/scale/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{"web": 3}
```

Example Response:

```
HTTP/1.1 204 NO CONTENT
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
```

## Configuration

### List Application Configuration

Example Request:

```
GET /v2/apps/example-go/config/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "owner": "test",
    "app": "example-go",
    "values": {
      "PLATFORM": "drycc"
    },
    "memory": {},
    "cpu": {},
    "tags": {},
    "healthcheck": {},
    "created": "2014-01-01T00:00:00UTC",
    "updated": "2014-01-01T00:00:00UTC",
    "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75"
}
```

### Create new Config

Example Request:

```
POST /v2/apps/example-go/config/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{"values": {"HELLO": "world", "PLATFORM": "drycc"}}
```

Example Response:

```
HTTP/1.1 201 CREATED
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "owner": "test",
    "app": "example-go",
    "values": {
        "DRYCC_APP": "example-go",
        "DRYCC_RELEASE": "v3",
        "HELLO": "world",
        "PLATFORM": "drycc"

    },
    "memory": {},
    "cpu": {},
    "tags": {},
    "healthcheck": {},
    "created": "2014-01-01T00:00:00UTC",
    "updated": "2014-01-01T00:00:00UTC",
    "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75"
}
```

### Unset Config Variable

Example Request:

```
POST /v2/apps/example-go/config/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{"values": {"HELLO": null}}
```

Example Response:

```
HTTP/1.1 201 CREATED
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "owner": "test",
    "app": "example-go",
    "values": {
        "DRYCC_APP": "example-go",
        "DRYCC_RELEASE": "v4",
        "PLATFORM": "drycc"
   },
    "memory": {},
    "cpu": {},
    "tags": {},
    "healthcheck": {},
    "created": "2014-01-01T00:00:00UTC",
    "updated": "2014-01-01T00:00:00UTC",
    "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75"
}
```

## Domains

### List Application Domains

Example Request:

```
GET /v2/apps/example-go/domains/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "count": 1,
    "next": null,
    "previous": null,
    "results": [
        {
            "app": "example-go",
            "created": "2014-01-01T00:00:00UTC",
            "domain": "example.example.com",
            "owner": "test",
            "updated": "2014-01-01T00:00:00UTC"
        }
    ]
}
```

### Add Domain

Example Request:

```
POST /v2/apps/example-go/domains/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123

{'domain': 'example.example.com'}
```

Example Response:

```
HTTP/1.1 201 CREATED
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "app": "example-go",
    "created": "2014-01-01T00:00:00UTC",
    "domain": "example.example.com",
    "owner": "test",
    "updated": "2014-01-01T00:00:00UTC"
}
```

### Remove Domain

Example Request:

```
DELETE /v2/apps/example-go/domains/example.example.com HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 204 NO CONTENT
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
```

## Builds

### List Application Builds

Example Request:

```
GET /v2/apps/example-go/build/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "app": "example-go",
    "created": "2014-01-01T00:00:00UTC",
    "dockerfile": "FROM drycc/slugrunner RUN mkdir -p /app WORKDIR /app ENTRYPOINT [\"/runner/init\"] ADD slug.tgz /app ENV GIT_SHA 060da68f654e75fac06dbedd1995d5f8ad9084db",
    "image": "example-go",
    "owner": "test",
    "procfile": {
        "web": "example-go"
    },
    "sha": "060da68f",
    "updated": "2014-01-01T00:00:00UTC",
    "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75"
}
```

### Create Application Build

Example Request:

```
POST /v2/apps/example-go/build/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{"image": "drycc/example-go:latest"}
```

Optional Parameters:

```
{
    "procfile": {
      "web": "./cmd"
    }
}
```

Example Response:

```
HTTP/1.1 201 CREATED
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "app": "example-go",
    "created": "2014-01-01T00:00:00UTC",
    "dockerfile": "",
    "image": "drycc/example-go:latest",
    "owner": "test",
    "procfile": {},
    "sha": "",
    "updated": "2014-01-01T00:00:00UTC",
    "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75"
}
```

## Releases

### List Application Releases

Example Request:

```
GET /v2/apps/example-go/releases/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "count": 3,
    "next": null,
    "previous": null,
    "results": [
        {
            "app": "example-go",
            "build": "2.3d8e4b-600e-4425-a85c-ffc7ea607f61",
            "config": "ed637ceb-5d32-44bd-9406-d326a777a513",
            "created": "2014-01-01T00:00:00UTC",
            "owner": "test",
            "summary": "test changed nothing",
            "updated": "2014-01-01T00:00:00UTC",
            "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75",
            "version": 3
        },
        {
            "app": "example-go",
            "build": "2.3d8e4b-600e-4425-a85c-ffc7ea607f61",
            "config": "95bd6dea-1685-4f78-a03d-fd7270b058d1",
            "created": "2014-01-01T00:00:00UTC",
            "owner": "test",
            "summary": "test deployed 060da68",
            "updated": "2014-01-01T00:00:00UTC",
            "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75",
            "version": 2
        },
        {
            "app": "example-go",
            "build": null,
            "config": "95bd6dea-1685-4f78-a03d-fd7270b058d1",
            "created": "2014-01-01T00:00:00UTC",
            "owner": "test",
            "summary": "test created initial release",
            "updated": "2014-01-01T00:00:00UTC",
            "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75",
            "version": 1
        }
    ]
}
```

### List Release Details

Example Request:

```
GET /v2/apps/example-go/releases/v2/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "app": "example-go",
    "build": null,
    "config": "95bd6dea-1685-4f78-a03d-fd7270b058d1",
    "created": "2014-01-01T00:00:00UTC",
    "owner": "test",
    "summary": "test created initial release",
    "updated": "2014-01-01T00:00:00UTC",
    "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75",
    "version": 1
}
```

### Rollback Release

Example Request:

```
POST /v2/apps/example-go/releases/rollback/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{"version": 1}
```

Example Response:

```
HTTP/1.1 201 CREATED
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{"version": 5}
```

## Keys

### List Keys

Example Request:

```
GET /v2/keys/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 201 CREATED
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "count": 1,
    "next": null,
    "previous": null,
    "results": [
        {
            "created": "2014-01-01T00:00:00UTC",
            "id": "test@example.com",
            "owner": "test",
            "public": "ssh-rsa <...>",
            "updated": "2014-01-01T00:00:00UTC",
            "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75"
        }
    ]
}
```

### Add Key to User

Example Request:

```
POST /v2/keys/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123

{
    "id": "example",
    "public": "ssh-rsa <...>"
}
```

Example Response:

```
HTTP/1.1 201 CREATED
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "created": "2014-01-01T00:00:00UTC",
    "id": "example",
    "owner": "example",
    "public": "ssh-rsa <...>",
    "updated": "2014-01-01T00:00:00UTC",
    "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75"
}
```

### Remove Key from User

Example Request:

```
DELETE /v2/keys/example HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 204 NO CONTENT
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
```

## Workspaces

Applications belong to workspaces, and workspace membership is the access-control boundary. A request to an application or application subresource is authorized against the caller's role in the app's workspace:

| Request method | Required role |
|----------------|---------------|
| `GET`, `HEAD`, `OPTIONS` | `viewer`, `member`, or `admin` |
| `POST`, `PUT`, `PATCH` | `member` or `admin` |
| `DELETE` | `admin` |

App transfer, archive, and unarchive additionally require the `admin` role in the source and, for transfer, the target workspace.

### List Workspaces

Example Request:

```
GET /v2/workspaces/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "count": 1,
    "next": null,
    "previous": null,
    "results": [
        {
            "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75",
            "id": "exampleworkspace",
            "uid": 1,
            "email": "team@example.com",
            "created": "2025-01-10T09:00:00Z",
            "updated": "2025-01-10T09:00:00Z"
        }
    ]
}
```

### Create a Workspace

Example Request:

```
POST /v2/workspaces/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{
    "id": "exampleworkspace",
    "email": "team@example.com"
}
```

Example Response:

```
HTTP/1.1 201 CREATED
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "uuid": "de1bf5b5-4a72-4f94-a10c-d2a3741cdf75",
    "id": "exampleworkspace",
    "uid": 1,
    "email": "team@example.com",
    "created": "2025-01-10T09:00:00Z",
    "updated": "2025-01-10T09:00:00Z"
}
```

The creating user becomes the workspace's first `admin`. Only an `admin` can update or delete a workspace, and a workspace can be deleted only when it has exactly one member.

### List Workspace Members

```
GET /v2/workspaces/exampleworkspace/members/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "count": 1,
    "results": [
        {
            "id": 1,
            "user": "admin",
            "email": "admin@example.com",
            "role": "admin",
            "alerts": true,
            "workspace": "exampleworkspace",
            "created": "2025-01-10T09:00:00Z",
            "updated": "2025-01-10T09:00:00Z"
        }
    ]
}
```

### Update a Workspace Member

```
PATCH /v2/workspaces/exampleworkspace/members/admin/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{
    "role": "member",
    "alerts": false
}
```

Valid roles are `admin`, `member`, and `viewer`. Non-admin members can change only their own `alerts` field; changing roles requires `admin`.

### Remove a Workspace Member

```
DELETE /v2/workspaces/exampleworkspace/members/admin/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 204 NO CONTENT
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
```

### Invite a User

```
POST /v2/workspaces/exampleworkspace/invitations/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{
    "email": "user@example.com"
}
```

The response includes the invitation `token`. Opening `GET /v2/workspaces/{id}/invitations/{token}/` accepts the invitation; when email delivery is configured the invitation message contains this link.

## Application Quota

The Controller provisions a `ResourceQuota` named `drycc-app` in each application namespace and exposes its hard limits and current usage.

Example Request:

```
GET /v2/apps/example-go/quota/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "name": "drycc-app",
    "hard": {
        "pods": "20",
        "limits.cpu": "32",
        "limits.memory": "64Gi",
        "services": "20",
        "requests.storage": "1Ti"
    },
    "used": {
        "pods": "3",
        "limits.cpu": "2",
        "limits.memory": "4Gi",
        "services": "4",
        "requests.storage": "200M"
    }
}
```

A missing quota returns `404`; a Kubernetes failure returns `503`.

## Archive and Unarchive an Application

```
POST /v2/apps/example-go/archive/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

```
HTTP/1.1 204 NO CONTENT
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
```

Archive sets every Deployment and StatefulSet in the app namespace to zero replicas and disables autoscaler scale-up. `POST /v2/apps/example-go/unarchive/` restores the recorded replica counts and autoscaling behavior. Both actions require the `admin` role. Archived apps return `409 Conflict` for other operations; only `unarchive` is allowed.

## Application Services

A Service selects pods by process type and exposes a stable in-cluster name. The Service `name` is also the Kubernetes Service name used by Route `backend_refs`.

### List Services

```
GET /v2/apps/example-go/services/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "count": 1,
    "results": [
        {
            "app": "example-go",
            "name": "example-go",
            "ptype": "web",
            "domain": "example-go.example-go.svc",
            "ports": [
                {"name": "http-80-tcp", "port": 80, "protocol": "TCP", "target_port": 8000}
            ],
            "created": "2025-01-10T09:00:00Z",
            "updated": "2025-01-10T09:00:00Z"
        }
    ]
}
```

### Create or Update a Service

```
PUT /v2/apps/example-go/services/public-web/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{
    "name": "public-web",
    "ptype": "web",
    "ports": [
        {"port": 80, "protocol": "TCP", "target_port": 5000}
    ]
}
```

Applying a Service replaces its port list but keeps the name stable. The Service name cannot be changed after creation.

### Remove a Service

```
DELETE /v2/apps/example-go/services/public-web/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

## Application Gateways

### List Gateways

```
GET /v2/apps/example-go/gateways/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "count": 1,
    "results": [
        {
            "app": "example-go",
            "name": "example-go",
            "ports": [{"port": 80, "protocol": "HTTP"}],
            "addresses": [{"type": "IPAddress", "value": "203.0.113.10"}],
            "created": "2025-01-10T09:00:00Z",
            "updated": "2025-01-10T09:00:00Z"
        }
    ]
}
```

### Create or Update a Gateway

```
PUT /v2/apps/example-go/gateways/example-go/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{
    "name": "example-go",
    "ports": [
        {"port": 80, "protocol": "HTTP"},
        {"port": 443, "protocol": "HTTPS"}
    ]
}
```

The port protocols are `HTTP`, `HTTPS`, `TCP`, `UDP`, and `TLS`. Applying a Gateway replaces its port list.

### Remove a Gateway

```
DELETE /v2/apps/example-go/gateways/example-go/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

## Application Routes

### List Routes

```
GET /v2/apps/example-go/routes/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "count": 1,
    "results": [
        {
            "app": "example-go",
            "name": "example-go",
            "kind": "HTTPRoute",
            "routable": true,
            "parent_refs": [{"name": "example-go", "port": 80}],
            "rules": [
                {
                    "backend_refs": [
                        {"kind": "Service", "name": "example-go", "port": 80, "weight": 100}
                    ]
                }
            ],
            "created": "2025-01-10T09:00:00Z",
            "updated": "2025-01-10T09:00:00Z"
        }
    ]
}
```

### Create or Update a Route

```
PUT /v2/apps/example-go/routes/example-go/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{
    "name": "example-go",
    "kind": "HTTPRoute",
    "parent_refs": [{"name": "example-go", "port": 80}],
    "rules": [
        {
            "matches": [{"path": {"type": "PathPrefix", "value": "/"}}],
            "backend_refs": [{"kind": "Service", "name": "example-go", "port": 80, "weight": 100}]
        }
    ]
}
```

Supported kinds are `HTTPRoute`, `GRPCRoute`, `TCPRoute`, `UDPRoute`, and `TLSRoute`. The kind cannot be changed after creation.

### Remove a Route

```
DELETE /v2/apps/example-go/routes/example-go/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

## Addon Classes and Addons

### List Addon Classes

```
GET /v2/addon-classes/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "count": 1,
    "results": [
        {
            "name": "valkey",
            "description": "Valkey in-memory data store",
            "kind": "Valkey",
            "storage_model": "bundle",
            "plans": [
                {"name": "micro", "description": "1 GB per node, Standalone"}
            ]
        }
    ]
}
```

`GET /v2/addon-classes/valkey/` returns one class with the plans visible to the caller.

### List Addons Attached to an Application

```
GET /v2/apps/example-go/addons/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 200 OK
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
Content-Type: application/json

{
    "count": 1,
    "results": [
        {
            "name": "my-valkey",
            "app": "example-go",
            "kind": "Valkey",
            "plan": "micro",
            "multiplier": 1,
            "parameters": {},
            "created": "2025-01-10T09:00:00Z",
            "updated": "2025-01-10T09:00:00Z"
        }
    ]
}
```

### Create or Update an Addon

```
PUT /v2/apps/example-go/addons/my-valkey/ HTTP/1.1
Host: drycc.example.com
Content-Type: application/json
Authorization: token abc123

{
    "kind": "valkey",
    "plan": "micro",
    "parameters": {}
}
```

`kind` selects an addon class; `plan` selects one of its plans. The addon kind cannot be changed after creation. The Controller creates a namespaced `addons.drycc.cc/v1` composite resource in the application namespace; the configured provider (for example `provider-helm`) provisions the backing service and publishes its connection Secret.

### Get Addon Connection Details

```
GET /v2/apps/example-go/addons/my-valkey/connection/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

The response is the decoded connection Secret, for example `{"host": "valkey-my-valkey.example-go.svc", "port": "6379"}`.

### Remove an Addon

```
DELETE /v2/apps/example-go/addons/my-valkey/ HTTP/1.1
Host: drycc.example.com
Authorization: token abc123
```

Example Response:

```
HTTP/1.1 204 NO CONTENT
DRYCC_API_VERSION: 2.3
DRYCC_PLATFORM_VERSION: 2.3.0
```
