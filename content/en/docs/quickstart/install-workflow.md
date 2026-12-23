---
title: Install Workflow
linkTitle: Install Workflow
description: Install Workflow on a bare metal host, which can be a cloud server, bare metal server, virtual machine, or even your laptop.
weight: 2
---

If you have a bare metal host, which can be a cloud server, bare metal server, virtual machine, or even your laptop, then this chapter is very suitable for you.

## Operating Systems

Drycc is expected to work on most modern Linux systems. Some operating systems have specific requirements:

* (Red Hat/CentOS) Enterprise Linux, which usually use RPM package management
* Ubuntu (Desktop/Server/Cloud) Linux, a very popular distribution
* Debian GNU Linux, a very pure distribution of open source software

If you want to add support for more Linux distributions, please submit an issue on GitHub or submit a PR directly.

The installer targets Kubernetes 1.34 or later and installs a current k3s release that satisfies this. If you install onto an existing cluster instead, verify the [system requirements](../installing-workflow/system-requirements.md) first.

## System Software

Some basic software needs to be installed before installing Drycc Workflow.

### OS Configuration

Kubernetes requires a large number of ports. If you are not sure what they are, please disable the local firewall or open these ports. At the same time, because Kubernetes needs system time synchronization, you need to ensure that the system time is correct.

### Installing NFSv4 Client

The command used to install an NFSv4 client differs depending on the Linux distribution.

For Debian and Ubuntu, use this command:

```
$ apt-get install nfs-common
```

For RHEL, CentOS, and EKS with EKS Kubernetes Worker AMI with AmazonLinux2 image, use this command:

```
$ yum install nfs-utils
```

### Installing curl

For Debian and Ubuntu, use this command:

```
$ apt-get install curl
```

For RHEL, CentOS, and EKS with EKS Kubernetes Worker AMI with AmazonLinux2 image, use this command:

```
$ yum install curl
```

### Installing zstd

For Debian and Ubuntu, use this command:

```
$ apt-get install zstd
```

For RHEL, CentOS, and EKS with EKS Kubernetes Worker AMI with AmazonLinux2 image, use this command:

```
$ yum install zstd
```

### Installing open-iscsi

For Debian and Ubuntu, use this command:

```
$ apt-get install open-iscsi
```

For RHEL, CentOS, and EKS with EKS Kubernetes Worker AMI with AmazonLinux2 image, use this command:

```
$ yum install iscsi-initiator-utils
```

## Hardware

Hardware requirements scale based on the size of your deployments. Minimum recommendations are outlined here.

* RAM: 1GB Minimum (we recommend at least 2GB)
* CPU: 1 Minimum

This configuration only contains the minimum requirements that can meet the operation.

## Disk

Drycc performance depends on the performance of the database. To ensure optimal speed, we recommend using an SSD when possible. Disk performance will vary on ARM devices utilizing an SD card or eMMC.

## Domain Name

Drycc needs a root domain name under your full control and points this domain name to the server to be installed. Suppose there is a wildcard domain pointing to the current server to install Drycc, which is the name `*.dryccdomain.com`. We need to set the `PLATFORM_DOMAIN` environment variable before installation.

```
$ export PLATFORM_DOMAIN=dryccdomain.com
```

## Install

The platform always serves HTTPS. The default `CERTIFICATE_ISSUER=selfSigned`
is intended for intranet or private-IP domains: browsers show a certificate
warning, and CLI logins should trust the platform CA with `--ca-cert`
(recommended) or use `--insecure`. On a public domain, set
`CERTIFICATE_ISSUER=acme` so cert-manager obtains a publicly trusted
certificate through ACME.

```
$ export CERTIFICATE_ISSUER=acme
```

For a certificate from a traditional CA (for example GeoTrust or DigiCert),
set `CERTIFICATE_ISSUER=external` and create the platform Secret before
installing:

```
$ kubectl create namespace drycc --dry-run=client -o yaml | kubectl apply -f -
$ kubectl -n drycc create secret tls drycc-tls \
    --cert=fullchain.crt --key=private.key
```

`fullchain.crt` must contain the leaf certificate and its intermediates. The
chart then renders no Issuer or Certificate. On renewal, replace the Secret and
restart the Controller, Builder, and Grafana Pods so their CA bundle is
rebuilt.

Then you can use the installation script available at https://www.drycc.cc/install.sh to install Drycc as a service on systemd and openrc based systems. `PLATFORM_DOMAIN`, `DRYCC_ADMIN_USERNAME`, and `DRYCC_ADMIN_PASSWORD` are required.

```
$ export PLATFORM_DOMAIN=dryccdomain.com
$ export DRYCC_ADMIN_USERNAME=admin
$ export DRYCC_ADMIN_PASSWORD='<strong-password>'
$ export CERTIFICATE_ISSUER=selfSigned
$ curl -sfL https://www.drycc.cc/install.sh | bash -
```

After installation, log in from your workstation. With the default
self-signed certificate, either trust the platform CA with `--ca-cert`
(recommended) or skip verification with `--insecure`; with ACME or a publicly
trusted external certificate, omit both.

```
# self-signed: trust the platform certificate (recommended)
$ kubectl -n drycc get secret drycc-tls \
    -o go-template='{{index .data "tls.crt" | base64decode}}' > drycc-ca.crt
$ drycc login https://drycc.<your-domain> --ca-cert drycc-ca.crt

# self-signed: or skip verification
$ drycc login https://drycc.<your-domain> --insecure

# ACME or a publicly trusted external certificate
$ drycc login https://drycc.<your-domain>
```

The installer defaults to the `testing` channel. To install the stable channel instead, set `CHANNEL=stable`:

```
$ export CHANNEL=stable
$ curl -sfL https://www.drycc.cc/install.sh | bash -
```

To run the installer script directly from the current main branch (through the mirror), use:

```
$ curl -sfL https://mirrors.drycc.cc/drycc/workflow/raw/refs/heads/main/install.sh | bash -
```

{{% alert title="Note" color="danger" %}}
If you are in China, you need to use mirror acceleration. This routes GitHub releases, Helm, k3s, and upstream infrastructure charts (Cilium, MetalLB, Envoy Gateway, cert-manager) through Drycc mirrors:

```
$ curl -sfL https://www.drycc.cc/install.sh | INSTALL_DRYCC_MIRROR=cn bash -
```
{{% /alert %}}

### Install Node

A node can be a simple agent or a server; a server has the function of an agent. Multiple servers provide high availability, but the number of servers should not exceed 7 at most. There is no limit to the number of agents.

* First, check the cluster token of the master:

```
$ cat /var/lib/rancher/k3s/server/node-token
K1078e7213ca32bdaabb44536f14b9ce7926bb201f41c3f3edd39975c16ff4901ea::server:33bde27f-ac49-4483-b6ac-f4eec2c6dbfa
```

We assume that the IP address of the cluster master is `192.168.6.240`.

* Then, set the environment variables:

```
$ export K3S_URL=https://192.168.6.240:6443
$ export K3S_TOKEN="K1078e7213ca32bdaabb44536f14b9ce7926bb201f41c3f3edd39975c16ff4901ea::server:33bde27f-ac49-4483-b6ac-f4eec2c6dbfa"
```

{{% alert title="Note" color="danger" %}}
If you are in China, you need to use mirror acceleration:

```
$ export INSTALL_DRYCC_MIRROR=cn
```
{{% /alert %}}

* Join the cluster as server:

```
$ curl -sfL https://www.drycc.cc/install.sh | bash -s - install_k3s_server
```

* Join the cluster as agent:

```
$ curl -sfL https://www.drycc.cc/install.sh | bash -s - install_k3s_agent
```

### Install Options

When using this method to install Drycc, the following environment variables can be used to configure the installation:

| ENVIRONMENT VARIABLE | DESCRIPTION |
|---------------------|-------------|
| PLATFORM_DOMAIN | Required item, specify Drycc's domain name |
| DRYCC_ADMIN_USERNAME | Required item, specify Drycc's admin username |
| DRYCC_ADMIN_PASSWORD | Required item, specify Drycc's admin password |
| DRYCC_ADMIN_EMAIL | Optional admin email address |
| CERTIFICATE_ISSUER | Platform certificate issuer: `selfSigned` (default, private networks), `acme` (public domains), or `external` (operator-provided certificate in Secret `drycc-tls`) |
| CHANNEL | Install channel. Defaults to `testing`; set `stable` to install stable releases |
| DRYCC_REGISTRY | Override the container image registry. Defaults to `registry.drycc.cc` |
| GATEWAY_CLASS | The GatewayClass to use for installed gateway resources. Defaults to `eg` (Envoy Gateway) |
| ENVOY_GATEWAY_VERSION | Envoy Gateway chart version. Defaults to `v1.10.0` |
| CILIUM_VERSION | Cilium chart version. Defaults to `1.20.6` |
| METALLB_VERSION | MetalLB chart version. Defaults to `0.16.2` |
| CERT_MANAGER_VERSION | cert-manager chart version. Defaults to `v1.22.0` |
| CONTAINERD_RUNTIMES | Comma-separated containerd runtimes to install, such as `runc`, `crun`, `kata`. Defaults to `runc` |
| KUBERNETES_SERVICE_HOST | Set with the HOST of the loadbalancer that was in front of kube-apiserver |
| KUBERNETES_SERVICE_PORT | Set with the PORT of the loadbalancer that was in front of kube-apiserver |
| METALLB_CONFIG_FILE | The metallb config file path, layer 2 network is used by default |
| JUICEFS_CONFIG_FILE | Path to a custom JuiceFS manifest (metadata cluster, JuiceFS Secret, StorageClass). When unset, the installer generates the default manifest backed by the platform's RustFS object storage |
| JUICEFS_BUCKET | Name of the RustFS bucket holding the JuiceFS file content. Defaults to `juicefs` |
| INSTALL_DRYCC_MIRROR | Specify the accelerated mirror location. Currently, only `cn` is supported |
| BUILDER_REPLICAS | Number of builder replicas to deploy |
| CONTROLLER_API_REPLICAS | Number of controller api replicas to deploy |
| CONTROLLER_CELERY_REPLICAS | Number of controller celery replicas to deploy |
| CONTROLLER_METRIC_REPLICAS | Number of controller metric replicas to deploy |
| CONTROLLER_MUTATE_REPLICAS | Number of controller mutate replicas to deploy |
| CONTROLLER_APP_RUNTIME_CLASS | RuntimeClass is a feature for selecting the container runtime configuration |
| CONTROLLER_APP_GATEWAY_CLASS | GatewayClass allocated by `drycc gateways`; default GatewayClass is used by default |
| CONTROLLER_APP_STORAGE_CLASS | StorageClass allocated by `drycc volumes`; default storageClass is used by default |
| VALKEY_USERNAME | Valkey ACL username used by clients and replication. Defaults to `default` |
| VALKEY_PERSISTENCE_SIZE | The size of the persistence space allocated to `valkey`, which is `5Gi` by default |
| VALKEY_PERSISTENCE_STORAGE_CLASS | StorageClass of `valkey`; default storageClass is used by default |
| STORAGE_PERSISTENCE_SIZE | The size of the persistence space allocated to `storage`, which is `5Gi` by default |
| STORAGE_PERSISTENCE_STORAGE_CLASS | StorageClass of `storage`; default storageClass is used by default |
| MONITOR_GRAFANA_PERSISTENCE_SIZE | The size of the persistence space allocated to `grafana`, which is `5Gi` by default |
| MONITOR_GRAFANA_PERSISTENCE_STORAGE_CLASS | StorageClass of `grafana`; default storageClass is used by default |
| DATABASE_PERSISTENCE_SIZE | The size of the persistence space allocated to `database`, which is `5Gi` by default |
| DATABASE_PERSISTENCE_STORAGE_CLASS | StorageClass of `database`; default storageClass is used by default |
| PASSPORT_REPLICAS | Number of passport replicas to deploy |
| REGISTRY_REPLICAS | Number of registry replicas to deploy |
| VICTORIAMETRICS_CONFIG_FILE | The path of the victoriametrics configuration file, turn on this, the two below won't work |
| VICTORIAMETRICS_VMAGENT_PERSISTENCE_SIZE | The size of the persistence space allocated to `victoriametrics` vmagent, which is `10Gi` by default |
| VICTORIAMETRICS_VMAGENT_PERSISTENCE_STORAGE_CLASS | StorageClass of `victoriametrics` vmagent; default storageClass is used by default |
| VICTORIAMETRICS_VMSTORAGE_PERSISTENCE_SIZE | The size of the persistence space allocated to `victoriametrics` vmstorage, which is `10Gi` by default |
| VICTORIAMETRICS_VMSTORAGE_PERSISTENCE_STORAGE_CLASS | StorageClass of `victoriametrics` vmstorage; default storageClass is used by default |
| K3S_DATA_DIR | The config of k3s data dir; If not set, the default path is used |
| ACME_SERVER | ACME Server url, default use letsencrypt |
| ACME_EAB_KEY_ID | The key ID of which your external account binding is indexed by the external account |
| ACME_EAB_KEY_SECRET | The key Secret of which your external account symmetric MAC key |
| CLUSTER_CIDR | K3S IPv4/IPv6 network CIDRs to use for pod IPs, default is `10.42.0.0/16` |
| SERVICE_CIDR | K3S IPv4/IPv6 network CIDRs to use for service, default is `10.43.0.0/16` |
| CLUSTER_POOL_IPV4_MASK_SIZE | Cilium IPv4 CIDR mask size to delegate to individual nodes for IPAM, default is `24` |
| CLUSTER_POOL_IPV4_PODCIDR_LIST | Cilium IPv4 CIDR list range to delegate to individual nodes for IPAM, default is `10.0.0.0/8` |
| HELM_MAX_RETRIES | Maximum Helm upgrade retry attempts. Defaults to `3` |
| HELM_RETRY_INTERVAL | Seconds between Helm retry attempts. Defaults to `10` |

The installation script can also be run with a specific install function, for example:

```bash
$ curl -sfL https://www.drycc.cc/install.sh | bash -s - install_k3s_server
$ curl -sfL https://www.drycc.cc/install.sh | bash -s - install_drycc
$ curl -sfL https://www.drycc.cc/install.sh | bash -s - install_juicefs
$ curl -sfL https://www.drycc.cc/install.sh | bash -s - upgrade
```

If no command is specified, the script performs a full install: k3s server, Helm, network components (Cilium, MetalLB, Envoy Gateway, cert-manager), Drycc, and JuiceFS.

Application `csi` volumes use the `juicefs` StorageClass: a shared POSIX filesystem whose capacity is pooled in the object storage backend (`STORAGE_PERSISTENCE_SIZE` on the default RustFS backend). Installing JuiceFS requires Kubernetes 1.30 or later (the TiDB Operator v2 requirement; the platform's 1.34 baseline satisfies it). On clusters with fewer than three Ready nodes the metadata cluster runs with single replicas and provides no availability. Tenant file populations in the billions should use an external S3 backend through `JUICEFS_CONFIG_FILE`.

Application addons are provided by the separate Crossplane-based addon platform (`drycc-addons/provider-helm`). The Workflow installer does not install the addon stack; install the runtime, API, and provider charts separately.

Since the installation script will install k3s, other environment variables can refer to k3s installation [environment variables](https://docs.k3s.io/installation/configuration).

## Uninstall

If you installed Drycc using an installation script, you can uninstall the entire Drycc using this script:

```
$ curl -sfL https://www.drycc.cc/uninstall.sh | bash -
```
