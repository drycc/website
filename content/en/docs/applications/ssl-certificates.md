---
title: SSL Certificates
linkTitle: SSL Certificates
description: Configure HTTPS for custom domains with uploaded certificates or automatic certificate management in Drycc applications.
weight: 14
---

Drycc serves every platform endpoint over HTTPS. Application TLS is configured per app: enable automatic certificate management with `drycc tls auto enable`, or upload and attach a certificate with `drycc certs` for a **custom domain**.

{{% alert title="Note" color="info" %}}
The platform certificate is controlled by `global.certificateIssuer` (`selfSigned`, `acme`, or `external`). See [System Requirements](../installing-workflow/system-requirements.md#cert-manager) for the platform side. The commands on this page manage certificates for application domains.
{{% /alert %}}

## Overview

Provisioning SSL for a custom domain involves:

1. Acquiring a certificate for the domain from a certificate authority.
2. Routing the domain to the application with `drycc domains add`.
3. Uploading the certificate and key with `drycc certs add`.
4. Attaching the certificate to the domain with `drycc certs attach`.

Alternatively, enable automatic certificate management with `drycc tls auto enable`; the Controller requests and renews the certificate through cert-manager.

## DNS and Domain Configuration

Add the custom domain to the application:

```
$ drycc domains add www.example.com --ptype=web -a foo
Adding www.example.com to foo... done
```

The domain's DNS record must point at the platform gateway. See [Configuring DNS](../managing-workflow/configuring-dns.md).

## Add a Certificate

Upload the certificate, any intermediate certificates, and the private key:

```
$ drycc certs add example-com server.crt server.key -a foo
Adding SSL endpoint... done
www.example.com
```

{{% alert title="Note" color="info" %}}
The certificate name can contain only lowercase letters (a-z), numbers (0-9), and hyphens.
{{% /alert %}}

Drycc examines the certificate and extracts its Common Name, Subject Alternative Names (SAN), fingerprint, and validity dates. Wildcard certificates and multiple SAN entries can be used without uploading duplicates.

### Add a Certificate Chain

Some certificates require intermediate certificates to establish the chain of trust. Bundle them into one file with the site certificate first:

```
$ cat server.crt server.ca > server.bundle
$ drycc certs add example-com server.bundle server.key -a foo
Adding SSL endpoint... done
www.example.com
```

## Attach a Certificate to a Domain

Certificates are not attached to domains automatically:

```
$ drycc certs attach example-com example.com -a foo
```

Each certificate can be attached to multiple domains. Remove an association with:

```
$ drycc certs detach example-com example.com -a foo
```

## Inspect Certificates

```
$ drycc certs
NAME           COMMON-NAME    EXPIRES        SAN                 DOMAINS
example-com    example.com    14 Jan 2017    blog.example.com    example.com
```

Detailed information for one certificate:

```
$ drycc certs info example-com -a foo
=== example-com Certificate
Common Name(s):     example.com
Expires At:         2017-01-14 23:57:57 +0000 UTC
Starts At:          2016-01-15 23:57:57 +0000 UTC
Fingerprint:        7A:CA:B8:50:FF:8D:EB:03:3D:AC:AD:13:4F:EE:03:D5:5D:EB:5E:37:51:8C:E0:98:F8:1B:36:2B:20:83:0D:C0
Subject Alt Name:   blog.example.com
Issuer:             /C=US/ST=CA/L=San Francisco/O=Drycc/OU=Engineering/CN=example.com
Subject:            /C=US/ST=CA/L=San Francisco/O=Drycc/OU=Engineering/CN=example.com

Connected Domains:  example.com
Owner:              admin-user
Created:            2016-01-28 19:07:41 +0000 UTC
Updated:            2016-01-30 00:10:02 +0000 UTC
```

## Automated Certificate Management

Automatic certificate management asks cert-manager to issue and renew certificates for the application's domains. It requires the platform issuer mode to be `acme` or `selfSigned`; in `external` mode the Controller creates no Issuer or Certificate and you must upload certificates with `drycc certs`.

Enable it:

```
$ drycc tls auto enable -a foo
Enabling certs-auto requests for foo... done
```

Disable it:

```
$ drycc tls auto disable -a foo
Disabling certs-auto requests for foo... done
```

### Configure the ACME Issuer

With `global.certificateIssuer=acme`, configure the ACME account and server used for the application:

```
$ drycc tls issuer --server https://acme-v02.api.letsencrypt.org/directory \
    --email ops@example.com \
    -a foo
Adding issuer requests for foo... done
```

For a CA that requires external account binding, add `--key-id` and `--key-secret`. The defaults are the cert-manager ACME server and `anonymous@cert-manager.io`.

With `global.certificateIssuer=selfSigned`, the Controller creates a per-application self-signed Issuer automatically and ignores the ACME account settings. Browsers warn about these certificates unless the platform CA is trusted; this is intended for private or IP-based domains.

## Enforce HTTPS at the Gateway

Redirect all plaintext HTTP requests for an application to HTTPS:

```
$ drycc tls force enable -a foo
Enabling https-only requests for foo... done
```

Disable the redirect:

```
$ drycc tls force disable -a foo
Disabling https-only requests for foo... done
```

## Inspect TLS Settings and Events

```
$ drycc tls info -a foo
UUID:          5f2c1b0e-...
CertsAuto:     true
HTTPSEnforced: true
Issuer:
               Email:  ops@example.com
               Server: https://acme-v02.api.letsencrypt.org/directory
Events:
               Name:   foo
               Kind:   Issuer
               Type:   Ready
               Status: True
```

`Events` contains cert-manager Issuer, Certificate, and CertificateRequest conditions, which makes it the first place to look when automatic issuance does not complete.

## Remove a Certificate

```
$ drycc certs remove example-com -a foo
Removing www.example.com... Done.
```

Detach the certificate from its domains first. Removing a certificate that is still attached leaves those domains without a usable certificate.

## Swap Certificates

Use certificate names that include the expiry year, such as `example-com-2025`. To replace a certificate:

```
$ drycc certs detach example-com-2025 example.com -a foo
$ drycc certs attach example-com-2026 example.com -a foo
```

This lets you verify the new certificate on one domain before rolling it out to other applications.

## Troubleshooting

### Untrusted Certificate

If the certificate is reported as untrusted, it may not chain to a root CA trusted by browsers. If it was signed by a trusted root, the usual cause is a missing intermediate certificate. Download the intermediates from your CA, remove the certificate, and add the full chain again.

### Certificate Not Issued

Use `drycc tls info` to read the cert-manager events. Common causes are:

- The domain does not resolve to the platform gateway.
- Port 80 is not reachable for ACME HTTP-01 validation.
- The platform issuer mode is `external`, which disables automatic issuance.
- The ACME account or EAB credentials are wrong.

For the platform certificate itself, check the `drycc-tls` Certificate and Secret in the `drycc` namespace.

[RapidSSL]: https://www.rapidssl.com/
[platform-ssl]: https://gateway-api.sigs.k8s.io/guides/tls/
[root CAs]: https://www.mozilla.org/en-US/about/governance/policies/security-group/certs/included/
[intermediate certificates]: https://en.wikipedia.org/wiki/Intermediate_certificate_authority