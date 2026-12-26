+++
title = "Drycc"
description = "Build, deploy, and scale Twelve-Factor applications on Kubernetes with Drycc Workflow."
template = "index.html"
[extra]
body_class = "homepage"
sectionid = "homepage"

[extra.hero]
eyebrow = "Open-source, Kubernetes-native CaaS"
subtitle = "Build, deploy, and scale applications on Kubernetes."
description = "Drycc Workflow is an open source, Kubernetes-native Container as a Service for Twelve-Factor applications. Build from source with Cloud Native Buildpacks, a Dockerfile, or an existing container image, then deploy with git push drycc main. Releases, rollback, process scaling, health checks, Gateway API routing, TLS, workspaces, metrics, and logs stay under one CLI and REST API."
primary_button_text = "Quickstart"
primary_button_url = "/topics/quickstart-overview/"
secondary_button_text = "Documentation"
secondary_button_url = "/topics/"
tertiary_button_text = "GitHub"
tertiary_button_url = "https://github.com/drycc/workflow"
badges = [
  "Buildpacks",
  "Dockerfiles",
  "Container Images",
  "Gateway API",
  "Twelve-Factor Apps",
]

[extra.quickstart]
eyebrow = "Quick start"
title = "Deploy and scale an application"
note = "Requires a running Drycc Workflow installation, an installed and authenticated CLI, the drycc/samples repository, an SSH key, wildcard DNS, and trusted TLS for the default self-signed certificate. drycc create does not install Workflow."
command = '''git clone https://github.com/drycc/samples.git
cd samples/buildpacks/python
drycc create proper-barbecue
git push drycc main
drycc domains add proper-barbecue.example.com --ptype=web -a proper-barbecue
curl --cacert drycc-ca.crt https://proper-barbecue.example.com
drycc scale web=2 -a proper-barbecue'''
endpoint_note = "Controller: https://drycc.example.com · App: https://proper-barbecue.example.com"
link_text = "Read the deployment guide"
link_url = "/topics/quickstart-deploy-an-app/"

[extra.release]
title = "Releases and news"
heading = "What's new in Drycc Workflow"
description = "Release notes and project updates are published in the documentation and on GitHub."
link_text = "Explore releases"
link_url = "https://github.com/drycc/workflow/releases"

[[extra.release_cards]]
eyebrow = "Workflow v1.8.1"
title = "MinIO, Valkey, and builder v1.8.0"
description = "Replaces SeaweedFS with MinIO and Redis with Valkey, adds Dryccfile v2 and pipeline support, and updates the gateway and observability components."
link_text = "Read the v1.8.1 release"
link_url = "/topics/release-v1-8-1/"

[[extra.release_cards]]
eyebrow = "Workflow v1.7.12"
title = "Autorollback and deploy release"
description = "Adds autorollback configuration, deploy-release support, finer permission handling, and workflow-cli updates."
link_text = "Read the v1.7.12 release"
link_url = "/topics/release-v1-7-12/"

[[extra.release_cards]]
eyebrow = "Workflow v1.7.11"
title = "Volumes, filer, and ps describe"
description = "Adds volume client support, CSI storage work, ps describe output, and pod readiness and restart counts."
link_text = "Read the v1.7.11 release"
link_url = "/topics/release-v1-7-11/"

[extra.capabilities_intro]
eyebrow = "Capabilities"
title = "From source to production operations"
description = "Choose a task and open the guide that documents it."

[[extra.capabilities]]
eyebrow = "Build"
title = "Turn source into a deployable application"
description = "Build with Cloud Native Buildpacks from source, a Dockerfile, or an existing container image."
highlights = ["Buildpacks", "Dockerfiles", "Container Images"]
icon = "erasure"
link_text = "Build guides"
link_url = "/topics/applications-using-buildpacks/"

[[extra.capabilities]]
eyebrow = "Run"
title = "Declare, release, and scale processes"
description = "Define process types, scale them, track releases, roll back changes, and configure health checks."
highlights = ["Procfiles", "Releases and rollback", "Health checks"]
icon = "clients"
link_text = "Run guides"
link_url = "/topics/applications-managing-app-processes/"

[[extra.capabilities]]
eyebrow = "Connect"
title = "Expose apps through Gateway API"
description = "Manage domains, certificates, and Kubernetes Gateway API resources for application traffic."
highlights = ["Domains and routing", "TLS certificates", "Gateway API"]
icon = "identity"
link_text = "Networking guides"
link_url = "/topics/applications-domains-and-routing/"

[[extra.capabilities]]
eyebrow = "Operate"
title = "Observe and operate applications"
description = "Track metrics, inspect logs, set resource limits, mount volumes, and use optional Crossplane-based addons installed separately from Workflow."
highlights = ["Metrics and logging", "Resource limits", "Optional addons"]
icon = "operations"
link_text = "Operations guides"
link_url = "/topics/applications-managing-app-metrics/"

[extra.why_intro]
eyebrow = "Why Drycc"
title = "Kubernetes-native without the platform assembly"
description = "Drycc Workflow adds a developer-facing application layer to a Kubernetes cluster."

[[extra.why]]
title = "Open source from day one"
description = "Workflow, Controller, CLI, gateway, and build components are open source and developed in the Drycc GitHub organization."

[[extra.why]]
title = "Built for Twelve-Factor applications"
description = "Applications are built from source, Dockerfiles, or container images, configured through environment variables, and deployed as immutable releases."

[[extra.why]]
title = "Kubernetes-native operations"
description = "Workflow uses Deployments, Gateway API, cert-manager, and Helm to run and route applications on Kubernetes."

[extra.kubernetes]
eyebrow = "Deployment model"
title = "Source → Build → Release → Run"
description = "Follow an application from its input to a running release on Kubernetes."

[[extra.kubernetes_cards]]
title = "Source"
description = "Start with application source, a Dockerfile, or a container image."

[[extra.kubernetes_cards]]
title = "Build"
description = "Workflow uses the selected build method to create the application artifact."

[[extra.kubernetes_cards]]
title = "Release"
description = "The builder triggers a release through the Controller after the build."

[[extra.kubernetes_cards]]
title = "Run"
description = "Workflow deploys the release as application processes on Kubernetes."

[extra.kubernetes_cta]
title = "Plan for production operations"
description = "Configure DNS, TLS, platform monitoring, upgrades, and troubleshooting around your application and Workflow installation."
primary_text = "Production deployment"
primary_url = "/topics/managing-workflow-production-deployments/"
secondary_text = "Troubleshooting"
secondary_url = "/topics/troubleshooting-workflow/"

[extra.documentation]
eyebrow = "Documentation"
title = "Documentation paths for developers and operators"
description = "Start with the quickstart, then follow the guides for installation, architecture, CLI, API, and operations."

[[extra.documentation_cards]]
title = "Quickstart"
description = "Install Workflow, install the CLI, and deploy your first application."
button_text = "Open quickstart"
button_url = "/topics/quickstart-overview/"

[[extra.documentation_cards]]
title = "Install Workflow"
description = "Prepare a Linux host and install Workflow with its Kubernetes, gateway, certificate, and storage dependencies."
button_text = "Install Workflow"
button_url = "/topics/quickstart-install-workflow/"

[[extra.documentation_cards]]
title = "Architecture"
description = "Understand Workflow components, routing, storage, and the build and release pipeline."
button_text = "Read architecture"
button_url = "/topics/understanding-workflow-architecture/"

[[extra.documentation_cards]]
title = "CLI"
description = "Install, authenticate, and use the Drycc CLI for applications, configuration, and workspaces."
button_text = "CLI guide"
button_url = "/topics/users-cli/"

[[extra.documentation_cards]]
title = "Controller API"
description = "Read the current v2.3 Controller REST API reference."
button_text = "Controller API v2.3"
button_url = "/topics/reference-guide-controller-api-v2-3/"

[[extra.documentation_cards]]
title = "Troubleshooting"
description = "Diagnose Workflow, Kubernetes, and application issues."
button_text = "Troubleshooting guide"
button_url = "/topics/troubleshooting-workflow/"

[extra.cta]
title = "Deploy your first application"
description = "Follow the quickstart, join the community, or contribute to Drycc Workflow and its documentation."
primary_text = "Open the Quickstart"
primary_url = "/topics/quickstart-overview/"
secondary_text = "GitHub"
secondary_url = "https://github.com/drycc/workflow"
+++
