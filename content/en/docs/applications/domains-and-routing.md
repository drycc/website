---
title: Domains and Routing
linkTitle: Domains and Routing
description: Make applications accessible via domain names and manage routing.
weight: 13
---

Applications do not receive a default domain automatically. Add a hostname to the process type that should serve traffic (usually `web`) with `drycc domains`:

    $ drycc domains add proper-barbecue.example.com --ptype=web -a proper-barbecue
    Adding proper-barbecue.example.com to proper-barbecue... done

The hostname is attached to the application's Gateway through a per-domain listener, and the Controller serves HTTPS with the application's certificate or an automatically issued one. See [SSL Certificates](ssl-certificates.md) for automatic certificate management and uploaded certificates.

## Configure DNS

Point the domain at the platform gateway. For a subdomain of the platform domain, the wildcard `*.<platformDomain>` record already covers it. For a custom domain, create a `CNAME` record to the gateway hostname or an `A` record to the gateway address:

    $ dig proper-barbecue.example.com
    [...]
    ;; ANSWER SECTION:
    proper-barbecue.example.com.    300    IN    A    203.0.113.10

See [Configuring DNS](../managing-workflow/configuring-dns.md) for load balancer and node IP options.

{{% alert title="Note" color="info" %}}
Setting a CNAME for a root domain can cause issues. An @ record as a CNAME redirects all traffic to another domain, including mail and SOA records. We recommend using subdomains, but you can work around this by pointing the @ record to the load balancer's IP address.
{{% /alert %}}

## Manage Routing

Control application accessibility through the platform gateway using `drycc routing`:

Disable routing to make the application unreachable externally (but still accessible internally via Kubernetes Service):

    $ drycc routing disable -a proper-barbecue
    Disabling routing for proper-barbecue... done

Re-enable routing to restore external access:

    $ drycc routing enable -a proper-barbecue
    Enabling routing for proper-barbecue... done

[gateway]: ../understanding-workflow/components.md#gateway
[service]: ../reference-guide/terms.md#service
