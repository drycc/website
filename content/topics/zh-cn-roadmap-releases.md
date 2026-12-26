+++
title = "发布"
description = "Drycc 的发布模型允许应用记录和回滚到以前的版本。"
+++

Drycc 使用[持续交付][]方法来创建发布。每个通过测试的合并提交都会产生一个可交付成果，可以为其指定[语义版本][]标签并发布。

项目的 `main` 分支应该始终工作。只有被认为准备好公开发布的更改才会合并。

## 组件按需发布 {#components-release-as-needed}

Drycc 组件根据需要发布新版本。修复高优先级错误需要项目维护者创建新的补丁发布。合并向后兼容的功能意味着次要发布。

通过频繁发布，每个组件发布都成为安全且常规的事件。这使得用户更快更容易地获得特定修复。持续交付还减少了发布像 Drycc Workflow 这样的产品所需的工作，该产品集成了多个组件。

"组件"不仅适用于 Drycc Workflow 项目，还适用于开发和发布工具、容器基础镜像，以及进行[语义版本][]发布的其他 Drycc 项目。

## Workflow 发布 {#workflow-releases}

Drycc Workflow 通过为集成仓库打标签来发布：该仓库将已发布的组件 chart 版本组装成主 chart，并发布安装脚本。发布按需安排；规划通过 GitHub 里程碑和 [GitHub Discussions][discussions] 协调。

## 语义版本控制 {#semantic-versioning}

Drycc 发布符合[语义版本控制][semantic version]，其中"公共 API"广泛定义为：

- REST、gRPC 或其他网络可访问的 API
- 供公众使用的库或框架 API
- 用户可以重定向的"可插拔"套接字级协议
- CLI 命令和输出格式

一般来说，对用户可能合理链接、自定义或集成的任何内容的更改都应该是向后兼容的，否则需要主要发布。Drycc 用户可以确信升级到补丁或次要发布不会破坏任何东西。

## 如何发布组件 {#how-to-release-a-component}

权威且可执行的流程是 [Workflow 发布运行手册](https://github.com/drycc/workflow/blob/main/docs/release.md)。本节对其进行概述。

### 步骤 1：生成版本矩阵 {#step-1-derive-the-version-matrix}

对于 Workflow chart 依赖列表中的每个组件，确定上一个版本以及 `main` 上自该版本以来的提交：

```bash
# Previous version: GitHub release, falling back to the highest tag,
# falling back to v0.0.0 for repositories with no releases at all.
gh api repos/drycc/{repo}/releases/latest --jq .tag_name
git ls-remote --tags https://github.com/drycc/{repo}.git

# Commits since the previous version on main.
gh api 'repos/drycc/{repo}/compare/{pre_version}...main' --jq '.commits[]'
```

版本编号规则：

1. 只有主题以约定前缀开头的提交才计入：`feat`、`fix`、`docs`、`style`、`ref`、`test`、`chore`。
2. 如果任何计入的提交是 `feat`，则下一个版本是**次要**版本；否则是**补丁**版本。
3. 自上一个版本以来没有计入提交的项目会被完全跳过。
4. 变更日志主题是去除约定前缀后的提交主题；提交链接格式为 `github.com/drycc/{repo}/commit/{sha}`。

### 步骤 2：审批关口 {#step-2-approval-gate}

在创建任何发布之前，将版本矩阵、建议的 workflow 版本和变更日志草稿提交给维护者审批。

### 步骤 3：发布组件版本 {#step-3-publish-component-releases}

使用 GitHub release API 在 `main` 上创建每个组件版本。这会创建标签并触发组件的 Woodpecker 标签流水线：

```bash
gh release create vX.Y.Z --target main \
  --title "Drycc {Name} Release vX.Y.Z" \
  --notes-file /tmp/opencode/{repo}-notes.md
```

在被下游消费的组件中先发布 `filer`：Controller chart 在自身标签构建期间会固定最新的 filer 版本。不要直接使用 `git tag` 推送组件标签；release API 会保持标签和发布原子一致。

### 步骤 4：等待组件 CI {#step-4-wait-for-component-ci}

对于每个已打标签的组件，验证两个条件：

1. Woodpecker 标签流水线成功：

   ```bash
   curl -s https://woodpecker.drycc.dev/api/repos/lookup/drycc/{repo} | jq .id
   curl -s "https://woodpecker.drycc.dev/api/repos/{id}/pipelines?per_page=50" \
     | jq -r '.[] | select(.event == "tag") | "\(.number) \(.ref) \(.status)"'
   ```

2. chart 已存在于注册表中：

   ```bash
   helm show chart oci://registry.drycc.dev/drycc/charts/{name} --version X.Y.Z
   ```

   组件 chart 发布在 `drycc` Harbor 项目下（发布使用 `charts`，非标签构建使用 `charts-testing`）。Cilium、MetalLB 和 cert-manager 等基础设施 chart 在安装时从其上游 OCI 仓库获取。

### 步骤 5：发布 Workflow {#step-5-publish-the-workflow-release}

推送 workflow 标签；Woodpecker `publish` 流水线会创建 GitHub release 并上传安装脚本作为 release 资产：

```bash
git tag vX.Y.Z
git push origin vX.Y.Z
```

等待平台 E2E 和 publish 流水线成功，然后验证主 chart 的 lock 固定了步骤 1 中的版本：

```bash
helm pull oci://registry.drycc.dev/drycc/charts/workflow --version X.Y.Z \
  --destination /tmp/opencode/umbrella
tar xzf /tmp/opencode/umbrella/workflow-X.Y.Z.tgz -C /tmp/opencode/umbrella
grep -E '^- name|^  version' /tmp/opencode/umbrella/workflow/Chart.lock
```

还要验证 GitHub release 存在并包含 `*.sh` 资产，并用变更日志补全 release 正文。

### 步骤 6：网站发布说明 {#step-6-website-release-notes}

在 `content/topics/release-vX-Y-Z.md` 添加发布说明，并在 `content/topics/zh-cn-release-vX-Y-Z.md` 添加对应的中文文件；将两个主题 slug 加入 `_data/nav.yml` 的 `releases` 分类，并在这是最新版本时更新首页的发布卡片。`.github/workflows/deploy.yml` 工作流使用 Zola 和 Pagefind Extended 构建网站，将 workflow 和 workflow-cli 的 release 资产下载到 `public/`，通过 `scripts/verify-release.sh --release-assets` 校验后将构建后的网站部署到 GitHub Pages（`drycc.dev`）。

### 步骤 7：宣布发布 {#step-7-announce-the-release}

将发布说明发布到 [drycc/workflow GitHub Discussions](https://github.com/orgs/drycc/discussions) 的 Announcements 分类。

## 回滚 {#rollback}

回滚仅在下游消费之前有意义：在每个组件层面，于发布会话内、推送 workflow 标签之前，删除 GitHub release 和标签。一旦 workflow chart 发布，已发布的 OCI chart 就是公共契约；应通过发布补丁版本来恢复错误发布，而不是删除历史。

[持续交付]: https://en.wikipedia.org/wiki/Continuous_delivery
[语义版本]: https://semver.org/
[semantic version]: https://semver.org/
[discussions]: https://github.com/orgs/drycc/discussions
