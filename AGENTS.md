# Drycc Website — Agent Instructions

> Component of the Drycc Workflow platform. `../workflow/AGENTS.md` defines the
> platform-wide rules — Language, commit format, design and test discipline, the
> Controller API contract, CI-injected build variables (DEV_REGISTRY/CODENAME),
> and the integration architecture — and they apply in full here. This file adds
> only the rules specific to this repository; update it in the same commit that
> changes them.

## Project Overview

Documentation website for the Drycc PaaS platform. Built with
[Hugo](https://gohugo.io/) Extended v0.151.0, project-owned layouts, shortcodes,
SCSS, and vanilla JavaScript, plus Pagefind Extended offline search. Content is
bilingual: English (`content/en/`) and Chinese (`content/zh-cn/`).

## Directory Structure

```
website/
  hugo.yaml                # Site configuration and Hugo Extended version floor
  package.json             # Canonical build, serve, formatting, and test commands
  package-lock.json        # Tracked npm dependency lockfile; install with npm ci
  Dockerfile               # Production and browser-test image targets
  docker-compose.yaml      # Local container-based development
  Makefile                 # Podman-based test and production build commands
  go.mod                   # Dependency-free Hugo module metadata
  netlify.toml             # Netlify Node/Hugo versions and build commands
  scripts/
    verify-release.sh      # Tool, Git, CNAME, security, and asset checks
  assets/
    scss/                  # Project-owned tokens, components, and page styles
    js/                    # Site, documentation, and search behavior
    icons/
      logo.svg             # Site logo
  content/
    en/                    # English content (default language)
      docs/               # Main documentation
        applications/      # App deployment & management guides
        contribution-guidelines/
        installing-workflow/
        managing-workflow/
        quickstart/
        reference-guide/  # Controller API reference (v2.0–v2.3)
        roadmap/
        security/
        troubleshooting/
        understanding-workflow/
        users/
      blog/
        news/              # Blog posts (news)
        releases/          # Release announcements (v1.2.0–v1.8.1)
      about/
      community/
    zh-cn/                 # Chinese content — mirrors en/ structure
      docs/
      blog/
      about/
      community/
  i18n/
    en.toml                # English UI strings
    zh-cn.toml             # Chinese UI strings
  layouts/
    404.html               # Branded 404 page
    _markup/               # Heading, link, and code render hooks
    shortcodes/
      alert.html           # Project-owned alert shortcode
      pageinfo.html        # Project-owned pageinfo shortcode
    partials/              # Shared site, home, docs, blog, and taxonomy components
  pagefind.yml             # Offline search output configuration
  playwright.config.mjs    # Local browser-test server and Chromium configuration
  static/
    images/
      diagrams/            # Architecture diagrams (PNG, JPG, SVG)
  .woodpecker/
    verify.yml             # Non-tag build, static, search, and browser verification
    publish-docs.yml       # Tag-only verified release and publishing pipeline
```

## Content Conventions

### Front Matter

All content pages use YAML front matter:

```yaml
---
title: Managing App Processes
linkTitle: Managing App Processes
description:
  Learn how to manage application processes using Procfiles, scale process
  types, configure autoscaling, and troubleshoot running containers.
weight: 5
---
```

- `weight` controls page ordering within a section (lower = earlier).
- `linkTitle` is the short title shown in navigation.
- `description` appears in SEO meta and search results.

### Page Structure

- Use Markdown headings (`##`, `###`) for sections.
- Code examples in fenced code blocks (` ``` `).
- Alert boxes use project-owned shortcodes:
  `{{% alert title="Note" color="info" %}}...{{% /alert %}}` and
  `{{% pageinfo %}}...{{% /pageinfo %}}`.
- Reference links at the bottom of the page using Markdown reference link
  syntax: `[text]: url`.

### Bilingual Content

English (`content/en/`) and Chinese (`content/zh-cn/`) directories **must mirror
each other**. The docs subdirectory structure is identical across both
languages:

- `content/en/docs/applications/deploying-apps.md` ↔
  `content/zh-cn/docs/applications/deploying-apps.md`
- `content/en/docs/reference-guide/controller-api-v2-3.md` ↔
  `content/zh-cn/docs/reference-guide/controller-api-v2-3.md`

**When updating one language, update the other.** Keep the same front matter
fields (`weight`, `linkTitle` translated), same section structure, and same code
examples (CLI commands and output are not translated — only prose).

## Naming Convention: snake_case for API Fields

API field naming follows the platform Controller API Contract (see
`../workflow/AGENTS.md`); the notes below record only how that contract lands in
the documentation pages.

Snake_case field names used in the docs:

- `liveness_probe`, `readiness_probe`, `startup_probe` (health check probes)
- `http_get`, `exec`, `tcp_socket` (probe check types)
- `post_start`, `pre_stop` (lifecycle hooks)
- `backend_refs` (route backend references)
- `common_name`, `last_login`, `is_superuser`, `date_joined` (API response
  fields)

**K8s concept descriptions** in prose can reference native Kubernetes
`camelCase` names (e.g., `imagePullPolicy`, `terminationGracePeriodSeconds`)
when explaining how Drycc maps to underlying K8s resources. However, **CLI
command examples and CLI output examples use snake_case**.

Example — correct (snake_case in CLI context):

```
$ drycc healthchecks set liveness_probe http_get 80 --ptype web
```

```
$ drycc healthchecks set readiness_probe exec -- /bin/echo -n hello --ptype web
```

Example — TOML files for `drycc gateways apply` / `drycc routes apply` are Drycc
API payloads (not K8s manifests), so they use snake_case too:

```toml
name = "sleep"
kind = "HTTPRoute"

[[parent_refs]]
name = "python-getting-started"
port = 80

[[rules]]

[[rules.backend_refs]]
name = "python-getting-started-sleep"
port = 8001
```

Enum values such as `HTTPRoute` and `PathPrefix` are values, not keys, so they
stay as-is. Note the bare `[[rules]]` header is required — it declares `rules`
as a list.

### CLI Output Examples

Docs examples follow the platform CLI Output Fidelity rule (see
`../workflow/AGENTS.md`) and mirror real CLI output. On the website,
`<domain> info` examples never print `app` — the app comes from the command
context (`--app` flag or client config), and `apply` ignores the field — and
show only writable fields plus genuinely read-only ones (e.g. `addresses`,
`routable`).

## Build and Preview

### Local Development

Install [Hugo Extended](https://gohugo.io/installation/) v0.151.0 separately
from npm, then use the locked Node dependencies:

```bash
npm ci
npm run serve             # local preview at http://localhost:1313
npm run build:production  # canonical Hugo + Pagefind release build
npm test                  # formatting, static/unit, and browser checks
```

Hugo is deliberately not an npm dependency. `HUGO_BIN` can point to an exact
local executable; container builds set it to `/usr/local/bin/hugo` so
`node_modules/.bin` cannot shadow the pinned version.

### Via Docker Compose

```bash
docker-compose up
```

When using a Git worktree, also expose its common metadata read-only:

```bash
GIT_COMMON_DIR=$(git rev-parse --path-format=absolute --git-common-dir) docker-compose up
```

### Via Podman (Makefile)

```bash
make test-style  # pinned Prettier checks in the test image
make test-unit   # generated-site and offline Python checks in the test image
make test        # complete formatting, unit, search, and browser gate
make build       # production build and verification without browser packages
```

Both targets use Linux amd64. Images install locked dependencies under
`/opt/drycc/website` at image build time and mount only the repository at
`/src`; they never install packages at container startup.

### CI/CD

`.woodpecker/verify.yml` runs non-tag verification. The tag-only
`.woodpecker/publish-docs.yml` builds and verifies the site, downloads Workflow
and CLI release metadata, fails if any required asset is missing, and only then
publishes `public/` to the existing destination.

## Key Configuration

| Setting              | Location                                 | Purpose                                                               |
| -------------------- | ---------------------------------------- | --------------------------------------------------------------------- |
| Languages            | `hugo.yaml` → `languages`                | English (default) and Chinese                                         |
| Default content dir  | `hugo.yaml` → `contentDir`               | `content/en`                                                          |
| Hugo version         | `hugo.yaml` → `module.hugoVersion`       | Extended, minimum 0.151.0; containers and Netlify pin exactly 0.151.0 |
| Search               | `pagefind.yml`, `package.json` → `index` | Pagefind Extended offline search                                      |
| GitHub repo          | `hugo.yaml` → `params.github_repo`       | `https://github.com/drycc/website`                                    |
| Design tokens        | `assets/scss/_tokens.scss`               | Project-owned light/dark color and typography tokens                  |
| Release verification | `scripts/verify-release.sh`              | Tools, Git history, CNAME, security resources, and release assets     |

## Dependencies

- Hugo Extended v0.151.0 (installed separately from npm)
- Node.js 22 (see `.nvmrc`)
- Locked npm dependencies (see `package-lock.json`)
- Pagefind Extended 1.6.0 via the pinned `pagefind` npm package
- Python 3 and Playwright Chromium for verification
- Podman for Linux amd64 container builds

## Content Sections

| Section                 | Path                            | Description                                           |
| ----------------------- | ------------------------------- | ----------------------------------------------------- |
| Applications            | `docs/applications/`            | Deploying, configuring, scaling, and managing apps    |
| Quickstart              | `docs/quickstart/`              | Getting started guides                                |
| Installing Workflow     | `docs/installing-workflow/`     | Installation, DNS, registry, postgres, object storage |
| Managing Workflow       | `docs/managing-workflow/`       | Production deployments, logging, monitoring, upgrades |
| Understanding Workflow  | `docs/understanding-workflow/`  | Architecture, components, concepts                    |
| Reference Guide         | `docs/reference-guide/`         | Controller REST API v2.0–v2.3                         |
| Users                   | `docs/users/`                   | CLI installation, registration, SSH keys              |
| Troubleshooting         | `docs/troubleshooting/`         | Workflow, kubectl, application debugging              |
| Contribution Guidelines | `docs/contribution-guidelines/` | Contributing, testing, PRs, design docs               |
| Roadmap                 | `docs/roadmap/`                 | Releases, planning process                            |
| Blog                    | `blog/news/`, `blog/releases/`  | News and release announcements                        |
