---
title: Installing Gateway
linkTitle: Installing Gateway
description: Install Envoy Gateway, cert-manager, and the Workflow gateway resources needed to route traffic to Drycc applications.
weight: 2
---

Drycc Workflow uses the Kubernetes [Gateway API][gateway-api] to expose the Controller, Builder, Passport, Grafana, storage consoles, and every application. The supported data plane is [Envoy Gateway][envoy-gateway], installed with a `GatewayClass` named `eg`.

The platform always serves HTTPS. The gateway chart creates `Gateway/drycc-gateway`, a `ListenerSet` for per-component hostnames, and a redirect from port 80 to port 443. `global.certificateIssuer` selects how the platform certificate is issued.

## Recommended: Install Everything with the Script

The Workflow installer deploys Cilium, MetalLB, Envoy Gateway, cert-manager, the `eg` GatewayClass, the platform, and JuiceFS in order:

```
$ export PLATFORM_DOMAIN=drycc.example.com
$ export DRYCC_ADMIN_USERNAME=admin
$ export DRYCC_ADMIN_PASSWORD='<strong-password>'
$ export CERTIFICATE_ISSUER=selfSigned
$ curl -sfL https://www.drycc.cc/install.sh | bash -
```

Relevant install variables:

| Variable | Default | Purpose |
|----------|---------|---------|
| `GATEWAY_CLASS` | `eg` | GatewayClass used by the platform gateway. |
| `CONTROLLER_APP_GATEWAY_CLASS` | Value of `GATEWAY_CLASS` | GatewayClass used for per-application gateways. |
| `CERTIFICATE_ISSUER` | `selfSigned` | `selfSigned`, `acme`, or `external`; see [System Requirements](system-requirements.md#cert-manager). |
| `ENVOY_GATEWAY_VERSION` | `v1.10.0` | Envoy Gateway chart version. |
| `CILIUM_VERSION` | `1.20.6` | Cilium chart version. |
| `METALLB_VERSION` | `0.16.2` | MetalLB chart version. |
| `CERT_MANAGER_VERSION` | `v1.22.0` | cert-manager chart version. |

Infrastructure charts (Cilium, MetalLB, Envoy Gateway, and cert-manager) are pulled
from their upstream OCI registries. Set `INSTALL_DRYCC_MIRROR=cn` to route them
through `m.drycc.cc` instead.

After installation, verify the gateway and its data plane:

```
$ kubectl get gatewayclass
NAME   CONTROLLER                                      ACCEPTED   AGE
eg     gateway.envoyproxy.io/gatewayclass-controller   True       5m

$ kubectl -n drycc get gateway
NAME            CLASS   ADDRESS         PROGRAMMED   AGE
drycc-gateway   eg      203.0.113.10    True         5m

$ kubectl -n drycc get service drycc-envoy
NAME          TYPE           CLUSTER-IP      EXTERNAL-IP     PORT(S)                      AGE
drycc-envoy   LoadBalancer   10.43.120.10    203.0.113.10    80:30180/TCP,443:30443/TCP   5m
```

`drycc-envoy` is the data-plane Service in each Gateway namespace (the platform namespace for platform hostnames, and each application namespace for application Gateways).

## Manual Helm Installation

If the cluster already provides the prerequisites, install them before the Workflow chart. The script path also deploys Cilium as the CNI and MetalLB for bare-metal load balancing; on an existing cluster provide a CNI and, when there is no cloud load balancer, a load balancer implementation such as MetalLB yourself.

### 1. Install Envoy Gateway

Envoy Gateway's CRD chart must be rendered and applied rather than installed as a release; the rendered Gateway API CRDs exceed the Helm release Secret size limit. The following mirrors the Workflow installer:

```
$ helm template envoy-gateway-crds oci://docker.io/envoyproxy/gateway-crds-helm \
    --version v1.10.0 \
    --set crds.gatewayAPI.enabled=true \
    --set crds.gatewayAPI.channel=standard \
    --set crds.envoyGateway.enabled=true \
    | kubectl apply --server-side --force-conflicts -f -

$ helm upgrade --install envoy-gateway oci://docker.io/envoyproxy/gateway-helm \
    --version v1.10.0 \
    --namespace envoy-gateway-system --create-namespace \
    --set crds.enabled=false \
    --set config.envoyGateway.provider.kubernetes.deploy.type=GatewayNamespace \
    --wait
```

Create the `EnvoyProxy` defaults and the `eg` GatewayClass. The `drycc-envoy` Service name is required because it is also the Controller's in-cluster backend:

```
$ kubectl apply --server-side -f - <<'EOF'
apiVersion: gateway.envoyproxy.io/v1alpha1
kind: EnvoyProxy
metadata:
  name: eg
  namespace: envoy-gateway-system
spec:
  provider:
    type: Kubernetes
    kubernetes:
      envoyDeployment:
        replicas: 1
        container:
          resources:
            requests: {cpu: 100m, memory: 128Mi}
            limits: {cpu: 500m, memory: 512Mi}
      envoyService:
        name: drycc-envoy
        type: LoadBalancer
  telemetry:
    metrics:
      enableRequestResponseSizesStats: true
---
apiVersion: gateway.networking.k8s.io/v1
kind: GatewayClass
metadata:
  name: eg
spec:
  controllerName: gateway.envoyproxy.io/gatewayclass-controller
  parametersRef:
    group: gateway.envoyproxy.io
    kind: EnvoyProxy
    name: eg
    namespace: envoy-gateway-system
EOF
```

### 2. Install cert-manager

```
$ helm upgrade --install cert-manager oci://quay.io/jetstack/charts/cert-manager \
    --version v1.22.0 \
    --namespace cert-manager --create-namespace \
    --set clusterResourceNamespace=drycc \
    --set config.gatewayAPI.enabled=true \
    --set crds.enabled=true --wait
```

The chart is the upstream OCI release; set `INSTALL_DRYCC_MIRROR=cn` in `install.sh` to pull infrastructure charts through `m.drycc.cc`, including `oci://m.drycc.cc/quay.io/jetstack/charts/cert-manager`.

### 3. Install Workflow

```
$ kubectl create namespace drycc
$ helm upgrade --install drycc oci://registry.drycc.cc/drycc/charts/workflow \
    --namespace drycc \
    --set global.platformDomain=drycc.example.com \
    --set global.certificateIssuer=selfSigned \
    --set gateway.gatewayClass=eg \
    --set controller.appGatewayClass=eg \
    --set passport.adminUsername=admin \
    --set passport.adminPassword='<strong-password>'
```

The builder stays a `ClusterIP` Service behind the gateway; the gateway's TCP listener on port 2222 forwards git SSH traffic to it. No separate builder Service is needed.

## Configure DNS

Point a wildcard record for the platform domain at the gateway address:

```
$ kubectl -n drycc get gateway drycc-gateway
NAME            CLASS   ADDRESS         PROGRAMMED   AGE
drycc-gateway   eg      203.0.113.10    True         5m
```

For `drycc.example.com`, create an `A` record:

| Name | Type | Value |
|------|------|-------|
| `*.example.com` | A | `203.0.113.10` |

The wildcard covers `drycc.<domain>` (Controller and git push over SSH), `drycc-passport.<domain>`, `drycc-grafana.<domain>`, and application hostnames.

If the cluster has no public load balancer, see [Configuring DNS](../managing-workflow/configuring-dns.md) for node IP and `ip.drycc.cc` options.

## Verify

```
$ curl -I https://drycc.<your-domain>
HTTP/2 200
```

A plaintext request redirects with `301` to HTTPS. From a workstation with a self-signed platform certificate, log in with `--ca-cert` or `--insecure`; see [CLI TLS verification](../users/cli.md#tls-certificate-verification).

[gateway-api]: https://gateway-api.sigs.k8s.io/
[envoy-gateway]: https://gateway.envoyproxy.io/
