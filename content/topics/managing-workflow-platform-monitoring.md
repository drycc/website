+++
title = "Platform Monitoring"
description = "Add platform monitoring to your apps to spot issues in advance and respond to incidents quickly."
+++

## Description

The platform includes a monitoring stack for introspection on a running Kubernetes cluster:

* [kube-state-metrics](https://github.com/kubernetes/kube-state-metrics), which listens to the Kubernetes API server and generates metrics about the state of cluster objects.
* [Node Exporter](https://github.com/prometheus/node_exporter), a Prometheus exporter for hardware and OS metrics exposed by *NIX kernels.
* [VictoriaMetrics](https://victoriametrics.com/), a Prometheus-compatible time series database and monitoring system, deployed as vmagent, vminsert, vmselect, and vmstorage.
* [Grafana](https://grafana.com/), a graphing tool for time series data with preloaded dashboards.
* Quickwit and Fluent Bit for application log collection and search; see [Platform Logging](/topics/managing-workflow-platform-logging/).

## Architecture Diagram

```
┌────────────────┐                                                        
│ HOST           │                                                        
│  node-exporter │◀──┐                          ┌──────────────────┐         
└────────────────┘   │                          │kube-state-metrics│         
                     │                          └──────────────────┘         
┌────────────────┐   │                                    ▲                    
│ HOST           │   │    ┌─────────────────┐             │                    
│  node-exporter │◀──┼────│ victoriametrics │─────────────┘                    
└────────────────┘   │    └─────────────────┘                                  
                     │             ▲                                         
┌───────────────┐    │             │                                         
│ HOST          │    │             ▼                                         
│  node-exporter│◀───┘       ┌──────────┐                                    
└───────────────┘            │ Grafana  │                                    
                             └──────────┘                                    
```

## [Grafana](https://grafana.com/)
Grafana allows users to create custom dashboards that visualize the data captured by the running VictoriaMetrics component. By default Grafana is exposed through the platform gateway at `https://drycc-grafana.<platformDomain>` and authenticates users through Passport; self-service signups are disabled. The local administrator account is seeded from `grafana.adminUsername` and `grafana.adminPassword` (generated on first install when empty) and stored in the `grafana-creds` Secret. See [Tuning Component Settings][] to change these values.

Grafana will preload several dashboards to help operators get started with monitoring Kubernetes and Drycc Workflow.
These dashboards are meant as starting points and don't include every item that might be desirable to monitor in a production installation.

Drycc Workflow monitoring by default does not write data to the host filesystem. Persist Grafana and VictoriaMetrics storage for production use; otherwise modified dashboards and metrics are lost when Pods are replaced.

### Production Configuration
A production install of Grafana should have the following configuration applied if possible:

* Set `grafana.adminUsername` and `grafana.adminPassword` explicitly instead of using generated credentials.
* Enable persistence for Grafana (`grafana.persistence.enabled=true`).
* Use the platform PostgreSQL database, or set `grafana.databaseUrl` to an external PostgreSQL database.

### On Cluster Persistence
Enabling persistence allows your custom configuration and dashboards to persist across pod restarts and Workflow upgrades.

```
grafana:
  persistence:
    enabled: true
    size: 5Gi
    storageClass: ""
```

### Off Cluster Grafana

If you wish to provide your own Grafana instance you can set `grafana.enabled=false` in the `values.yaml` file before running `helm install`.

## [VictoriaMetrics](https://victoriametrics.com/)
VictoriaMetrics is a fast and scalable open source time series database and monitoring solution that lets users build a monitoring platform without scalability issues and minimal operational burden. It is compatible with the Prometheus query and ingestion formats.

### On Cluster Persistence
You can enable or disable node-exporter and kube-state-metrics under the `victoriametrics` section. To persist VictoriaMetrics data, enable `vmstorage.persistence` before running `helm install` or `helm upgrade`:

```
victoriametrics:
  vmstorage:
    replicas: 3
    extraArgs:
    - --retentionPeriod=30d
    persistence:
      enabled: true
      size: 10Gi
      storageClass: ""
  nodeExporter:
    enabled: true
  kubeStateMetrics:
    enabled: true
```

### Off Cluster VictoriaMetrics

To use an external Prometheus-compatible monitoring backend, provide the following values before running `helm install` or `helm upgrade`:

* `victoriametrics.enabled=false`
* `controller.victoriametricsUrl="https://my.prometheus.url"`

The Controller proxies Grafana's metric queries through this URL, so Grafana does not need a separate external monitoring URL.

[Tuning Component Settings]: /topics/managing-workflow-tuning-component-settings/
