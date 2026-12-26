# Drycc Website — Agent Instructions

> Component of the Drycc Workflow platform. `../workflow/AGENTS.md` defines the
> platform-wide rules — Language, commit format, design and test discipline, the
> Controller API contract, CI-injected build variables (DEV_REGISTRY/CODENAME),
> and the integration architecture — and they apply in full here. This file adds
> only the rules specific to this repository; update it in the same commit that
> changes them.

## Project Overview

Documentation and homepage website for the Drycc PaaS platform. Built with
Zola v0.23.6 using project-owned templates adapted from the OpenStor website
baseline, Sass, and vanilla JavaScript, plus Pagefind Extended v1.6.0 offline
search. English is the default site language; Simplified Chinese pages use the
`zh-cn-` topic slug prefix.

The presentation baseline is `openstor/website` at
`c8cac2bece4a194f8e2771e8d9ca24dc08487464`. Provenance and the upstream website
license are recorded in `NOTICE` and `LICENSE-valkey-website`. Any change to a
copied baseline template, Sass, or JavaScript file must be recorded in
`build/baseline-diffs.json` with its baseline hash and reason.

## Directory Structure

```
website/
  config.toml              # Zola configuration, production base URL, site metadata
  _data/
    nav.yml                # Languages, documentation sections, topic pairs, landing pages
  build/
    check_links.py         # Internal path and fragment validation on public/
    check_baseline.py      # Baseline manifest and documented-diff verification
    check_site.py          # Disposition, navigation, assets, and generated output checks
    baseline-manifest.json # Baseline commit and SHA-256 hashes of copied files
    baseline-diffs.json    # Documented Drycc brand/content diffs from the baseline
    source-disposition.json# Deterministic mapping of the 98+98 source documents
  content/
    _index.md              # English homepage content and structured data
    zh-cn/_index.md        # Chinese homepage content and structured data
    search.md              # Search page shell
    topics/
      _index.md            # Documentation index (English)
      zh-cn.md             # Documentation index (Chinese)
      <slug>.md            # 82 English topics
      zh-cn-<slug>.md      # 82 Chinese topics
  templates/               # Zola templates and components copied from the baseline
  sass/                    # Baseline Sass sources (compiled with Zola)
  static/
    assets/js/             # Baseline navigation, search, code-copy, and section scripts
    fonts/                 # Self-hosted webfonts
    img/                   # Drycc logo, favicon, social banner, and shared icons
    docs-assets/diagrams/  # Referenced architecture diagrams only
    docs/security/         # Security verification text at /docs/security/
    zh-cn/docs/security/   # Security verification text at /zh-cn/docs/security/
    CNAME                  # drycc.dev
  scripts/
    install-tools.sh       # Checksum-pinned Zola and Pagefind Extended bootstrap
    build.sh               # Canonical Zola + Pagefind build and verification
    verify-release.sh      # CNAME, pages, security resources, tools, release assets
  tests/
    chart_sources_test.py  # Chart source contract tests
    release_gate_test.py   # Release fixture tests
    site_contract_test.py  # Runs the build/ check scripts
    browser/               # Playwright site and Pagefind query checks
  pagefind.yml             # Pagefind indexing configuration
  playwright.config.mjs    # Local server and Chromium browser-test configuration
  .github/
    workflows/
      deploy.yml           # Build, verification, release assets, and GitHub Pages deployment
```

## Authoring Conventions

### Front Matter

Every topic under `content/topics/` is a standalone Markdown file with TOML
front matter:

```toml
+++
title = "Managing App Processes"
description = "Learn how to manage application processes using Procfiles, scale process types, configure autoscaling, and troubleshoot running containers."
+++
```

- `title` is rendered as the page heading by the documentation template; do
  not repeat it as a body-level H1 heading.
- `description` is used for metadata and navigation/search presentation.
- Release and news topics include a native TOML `date` value.
- Topic ordering is defined in `_data/nav.yml`; pages do not carry weight or
  menu fields.

### Topic Structure and Navigation

- Add each new documentation topic to `_data/nav.yml` in the correct section
  and order, with matching English and `zh-cn-` prefixed topic slugs.
- Regular docs topics use the `<section>-<source-stem>` slug convention; About
  and Community use `about`/`community`; release posts use
  `release-v<digits>`; news posts use `news-<stem>`.
- Every English topic must have a Chinese counterpart and the Chinese slug
  must be `zh-cn-<english-slug>`.
- Section entries require localized titles and summaries plus a valid landing
  topic in each language.
- Documentation bodies use Markdown headings (`##`, `###`) and fenced code
  blocks.
- Notes and warnings use a project-owned aside instead of shortcode syntax:

```html
<aside class="docs-index-note" role="note">

**Note**

Body text.

</aside>
```

Use `role="alert"` for warning or danger notes. The baseline provides one
neutral note style; do not add severity-specific CSS or promise color
semantics.

- Literal Tera delimiters (`{{` or `{%`) inside code examples must be wrapped
  in `{% raw %}` / `{% endraw %}` blocks so Zola does not interpret them.

### Links and Assets

- Internal links are site paths such as `/topics/applications-deploying-apps/`; external links
  use the canonical repository URL. Link targets and `#fragment` anchors must
  resolve in generated HTML.
- Preserve the exact security verification URLs
  `/docs/security/1d6a97d0.txt` and `/zh-cn/docs/security/1d6a97d0.txt`.
- Store referenced diagrams and example files under `static/docs-assets/`.
  Delete unused images; prefer small SVG assets for new diagrams and never
  embed the legacy Deis-era `Git_Push_Flow.png` on the homepage.
- Update `AGENTS.md` and `README.md` when the structure, commands, navigation
  model, build/test interface, or release contract changes.

### Bilingual Content

English (`content/topics/<slug>.md`) and Chinese
(`content/topics/zh-cn-<slug>.md`) topics mirror each other and use the same
navigation order. When updating one language, update the other: keep the same
sections, commands, code examples, and links; translate prose and labels only.
CLI commands and output are not translated.

Historical release and news posts whose Chinese files contain English prose
remain as published; do not bulk translate them or treat them as translated
documentation. New or substantively reworked pages must be complete in both
languages.

## Naming Convention: snake_case for API Fields

API field naming follows the platform Controller API Contract (see
`../workflow/AGENTS.md`); the notes below record only how that contract lands
in the documentation pages.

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

## Build and Test

### Local Development

Tool versions are pinned with checksums in `scripts/install-tools.sh`. Bootstrap
them once into the git-ignored `tools/` directory, then build:

```bash
./scripts/install-tools.sh
bash scripts/build.sh      # Zola build, Pagefind Extended index, link/site checks
npm ci                     # Playwright only; required for browser checks
npm test                   # build, Python unit gates, and Playwright checks
tools/zola serve           # local preview at http://127.0.0.1:1111/
```

`scripts/build.sh` is the canonical build. It runs `zola build`, indexes with
`pagefind_extended`, then runs `check_links.py`, `check_baseline.py`,
`check_site.py`, and `verify-release.sh --skip-tools`.

### Continuous Integration and Deployment

`.github/workflows/deploy.yml` runs on pushes to `main`, pull requests, and
manual dispatch. It bootstraps the pinned tools, runs `scripts/build.sh`, runs
the Python contract and release-gate tests, installs Playwright Chromium, and
runs the browser checks. On non-pull-request runs it downloads the latest
Workflow and CLI release assets into `public/`, generates `workflow-cli.txt`,
verifies `drycc.dev` CNAME, required pages, security resources, and release
assets with `scripts/verify-release.sh --release-assets`, and deploys `public/`
to GitHub Pages.

## Key Configuration

| Setting              | Location                              | Purpose                                        |
| -------------------- | ------------------------------------- | ---------------------------------------------- |
| Production URL       | `config.toml` → `base_url`            | `https://drycc.dev`                         |
| Site metadata        | `config.toml` → `title`, `[extra]`    | Site title, GitHub org, edit base, description |
| Navigation           | `_data/nav.yml`                       | Languages, sections, topic pairs, landing pages|
| Search               | `pagefind.yml`                        | Pagefind indexing scope and exclusions         |
| Baseline provenance  | `build/baseline-manifest.json`        | Copied baseline files and expected hashes     |
| Documented diffs     | `build/baseline-diffs.json`           | Allowed brand/content diffs with reasons      |
| Release verification | `scripts/verify-release.sh`           | CNAME, pages, security, tools, release assets |
| CI/CD                | `.github/workflows/deploy.yml`        | Build, checks, release assets, GitHub Pages   |
| Browser verification | `playwright.config.mjs`               | Local server and Chromium test runner         |

## Dependencies

- Zola v0.23.6 (checksum-pinned Linux amd64 binary)
- Pagefind Extended v1.6.0 (checksum-pinned Linux amd64 binary)
- Python 3 for build scripts and unit tests
- Node.js 22 and locked Playwright browser dependencies for browser checks

## Content Sections

| Section                 | Slug pattern                              | Description                                           |
| ----------------------- | ----------------------------------------- | ----------------------------------------------------- |
| Applications            | `applications-*`                          | Deploying, configuring, scaling, and managing apps    |
| Quickstart              | `quickstart-*`                            | Getting started guides                                |
| Installing Workflow     | `installing-workflow-*`                   | Installation, DNS, registry, postgres, object storage |
| Managing Workflow       | `managing-workflow-*`                     | Production deployments, logging, monitoring, upgrades |
| Understanding Workflow  | `understanding-workflow-*`                | Architecture, components, concepts                    |
| Reference Guide         | `reference-guide-*`                       | Controller REST API v2.0–v2.3                         |
| Users                   | `users-*`                                 | CLI installation, registration, SSH keys              |
| Troubleshooting         | `troubleshooting-*`                       | Workflow, kubectl, application debugging              |
| Contribution Guidelines | `contribution-guidelines-*`               | Contributing, testing, PRs, design docs               |
| Roadmap                 | `roadmap-*`                               | Releases, planning process                            |
| Project                 | `about`, `community`                      | About and community pages                             |
| Releases and news       | `release-v*`, `news-*`                    | Release announcements and project news                |
