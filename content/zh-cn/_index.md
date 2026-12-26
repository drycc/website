+++
title = "Drycc"
description = "使用 Drycc Workflow 在 Kubernetes 上构建、部署并扩展十二因子应用。"
template = "index.html"
[extra]
body_class = "homepage"
sectionid = "homepage"

[extra.hero]
eyebrow = "开源、Kubernetes 原生的 CaaS"
subtitle = "在 Kubernetes 上构建、部署并扩展应用。"
description = "Drycc Workflow 是一个开源、Kubernetes 原生的容器即服务平台，面向十二因子应用。您可以使用 Cloud Native Buildpacks、Dockerfile 或现有容器镜像构建应用，再通过 git push drycc main 完成部署。发布、回滚、进程扩缩容、健康检查、Gateway API 路由、TLS、工作空间、指标与日志，都统一在同一个 CLI 和 REST API 中管理。"
primary_button_text = "快速开始"
primary_button_url = "/topics/zh-cn-quickstart-overview/"
secondary_button_text = "文档"
secondary_button_url = "/topics/zh-cn/"
tertiary_button_text = "GitHub"
tertiary_button_url = "https://github.com/drycc/workflow"
badges = [
  "Buildpacks",
  "Dockerfiles",
  "容器镜像",
  "Gateway API",
  "十二因子应用",
]

[extra.quickstart]
eyebrow = "快速开始"
title = "部署并扩展一个应用"
note = "需要正在运行的 Drycc Workflow、已安装并认证的 CLI、drycc/samples 仓库、SSH 密钥、通配符 DNS，以及默认自签名证书下的受信任 TLS。drycc create 不会安装 Workflow。"
command = '''git clone https://github.com/drycc/samples.git
cd samples/buildpacks/python
drycc create proper-barbecue
git push drycc main
drycc domains add proper-barbecue.example.com --ptype=web -a proper-barbecue
curl --cacert drycc-ca.crt https://proper-barbecue.example.com
drycc scale web=2 -a proper-barbecue'''
endpoint_note = "Controller: https://drycc.example.com · App: https://proper-barbecue.example.com"
link_text = "阅读部署指南"
link_url = "/topics/zh-cn-quickstart-deploy-an-app/"

[extra.release]
title = "发布与动态"
heading = "Drycc Workflow 最新变化"
description = "发布说明和项目动态发布在文档与 GitHub 上。"
link_text = "查看发布"
link_url = "https://github.com/drycc/workflow/releases"

[[extra.release_cards]]
eyebrow = "Workflow v1.8.1"
title = "MinIO、Valkey 与 builder v1.8.0"
description = "使用 MinIO 替换 SeaweedFS、使用 Valkey 替换 Redis，新增 Dryccfile v2 与 pipeline 支持，并更新 gateway 与可观测性组件。"
link_text = "阅读 v1.8.1 发布说明"
link_url = "/topics/zh-cn-release-v1-8-1/"

[[extra.release_cards]]
eyebrow = "Workflow v1.7.12"
title = "自动回滚与发布部署"
description = "新增自动回滚配置、发布部署支持、更细粒度的权限控制以及 workflow-cli 更新。"
link_text = "阅读 v1.7.12 发布说明"
link_url = "/topics/zh-cn-release-v1-7-12/"

[[extra.release_cards]]
eyebrow = "Workflow v1.7.11"
title = "卷、filer 与 ps describe"
description = "新增卷客户端支持、CSI 存储工作、ps describe 输出以及 Pod 就绪状态与重启次数。"
link_text = "阅读 v1.7.11 发布说明"
link_url = "/topics/zh-cn-release-v1-7-11/"

[extra.capabilities_intro]
eyebrow = "核心能力"
title = "从源代码到生产运维"
description = "选择任务并打开记录该能力的指南。"

[[extra.capabilities]]
eyebrow = "构建"
title = "将源代码变为可部署应用"
description = "使用 Cloud Native Buildpacks 从源代码构建，或使用 Dockerfile 或现有容器镜像。"
highlights = ["Buildpacks", "Dockerfiles", "容器镜像"]
icon = "erasure"
link_text = "构建指南"
link_url = "/topics/zh-cn-applications-using-buildpacks/"

[[extra.capabilities]]
eyebrow = "运行"
title = "声明、发布并扩展进程"
description = "定义进程类型、扩缩容、跟踪发布、回滚变更并配置健康检查。"
highlights = ["Procfile 与进程", "发布与回滚", "健康检查"]
icon = "clients"
link_text = "运行指南"
link_url = "/topics/zh-cn-applications-managing-app-processes/"

[[extra.capabilities]]
eyebrow = "连接"
title = "通过 Gateway API 暴露应用"
description = "管理应用流量的域名、证书和 Kubernetes Gateway API 资源。"
highlights = ["域名与路由", "TLS 证书", "Gateway API"]
icon = "identity"
link_text = "网络指南"
link_url = "/topics/zh-cn-applications-domains-and-routing/"

[[extra.capabilities]]
eyebrow = "运维"
title = "观察并运维应用"
description = "跟踪指标、查看日志、设置资源限制、挂载卷，并使用需在 Workflow 之外单独安装的可选 Crossplane addon。"
highlights = ["指标与日志", "资源限制", "可选 addon"]
icon = "operations"
link_text = "运维指南"
link_url = "/topics/zh-cn-applications-managing-app-metrics/"

[extra.why_intro]
eyebrow = "为什么选择 Drycc"
title = "无需自行拼装的 Kubernetes 原生平台"
description = "Drycc Workflow 为 Kubernetes 集群添加面向开发者的应用层。"

[[extra.why]]
title = "从第一天起开源"
description = "Workflow、Controller、CLI、gateway 和构建组件均为开源，并在 Drycc GitHub 组织中持续开发。"

[[extra.why]]
title = "为十二因子应用而构建"
description = "应用可从源代码、Dockerfile 或容器镜像构建，通过环境变量配置，并作为不可变发布进行部署。"

[[extra.why]]
title = "Kubernetes 原生运维"
description = "Workflow 使用 Deployment、Gateway API、cert-manager 和 Helm 在 Kubernetes 上运行并路由应用。"

[extra.kubernetes]
eyebrow = "部署模型"
title = "Source → Build → Release → Run"
description = "跟随应用从输入到在 Kubernetes 上运行的发布。"

[[extra.kubernetes_cards]]
title = "源代码"
description = "从应用源代码、Dockerfile 或容器镜像开始。"

[[extra.kubernetes_cards]]
title = "构建"
description = "Workflow 使用所选构建方式创建应用工件。"

[[extra.kubernetes_cards]]
title = "发布"
description = "构建完成后，builder 通过 Controller 触发发布。"

[[extra.kubernetes_cards]]
title = "运行"
description = "Workflow 将发布作为应用进程部署到 Kubernetes。"

[extra.kubernetes_cta]
title = "规划生产运维"
description = "围绕应用和 Workflow 安装配置 DNS、TLS、平台监控、升级和故障排除。"
primary_text = "生产部署"
primary_url = "/topics/zh-cn-managing-workflow-production-deployments/"
secondary_text = "故障排除"
secondary_url = "/topics/zh-cn-troubleshooting-workflow/"

[extra.documentation]
eyebrow = "文档"
title = "面向开发者和运维人员的文档路径"
description = "从快速开始入手，然后按照指南了解安装、架构、CLI、API 和运维。"

[[extra.documentation_cards]]
title = "快速开始"
description = "安装 Workflow、安装 CLI 并部署您的第一个应用。"
button_text = "打开快速开始"
button_url = "/topics/zh-cn-quickstart-overview/"

[[extra.documentation_cards]]
title = "安装 Workflow"
description = "准备 Linux 主机并安装 Workflow 及其 Kubernetes、gateway、证书和存储依赖。"
button_text = "安装 Workflow"
button_url = "/topics/zh-cn-quickstart-install-workflow/"

[[extra.documentation_cards]]
title = "架构"
description = "了解 Workflow 组件、路由、存储以及构建与发布流水线。"
button_text = "阅读架构"
button_url = "/topics/zh-cn-understanding-workflow-architecture/"

[[extra.documentation_cards]]
title = "CLI"
description = "安装、认证并使用 Drycc CLI 管理应用、配置和工作空间。"
button_text = "CLI 指南"
button_url = "/topics/zh-cn-users-cli/"

[[extra.documentation_cards]]
title = "Controller API"
description = "阅读当前的 v2.3 Controller REST API 参考。"
button_text = "Controller API v2.3"
button_url = "/topics/zh-cn-reference-guide-controller-api-v2-3/"

[[extra.documentation_cards]]
title = "故障排除"
description = "诊断 Workflow、Kubernetes 和应用问题。"
button_text = "故障排除指南"
button_url = "/topics/zh-cn-troubleshooting-workflow/"

[extra.cta]
title = "部署您的第一个应用"
description = "按照快速开始操作，加入社区，或为 Drycc Workflow 及其文档作出贡献。"
primary_text = "打开快速开始"
primary_url = "/topics/zh-cn-quickstart-overview/"
secondary_text = "GitHub"
secondary_url = "https://github.com/drycc/workflow"
+++
