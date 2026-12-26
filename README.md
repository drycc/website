# Working on Website

The Drycc project welcomes contributions from all developers. Fork this
repository, make your changes, and submit a pull request with focused tests.

## Requirements

- Zola v0.23.6 and Pagefind Extended v1.6.0 (bootstrap with
  `./scripts/install-tools.sh`)
- Python 3
- Node.js 22, npm, and Playwright Chromium for browser checks

The tool versions and SHA-256 checksums are pinned in `scripts/install-tools.sh`.
Node dependencies are locked in `package-lock.json` and are used only for
browser verification.

## Build and serve

```bash
./scripts/install-tools.sh
bash scripts/build.sh   # Zola build, Pagefind Extended index, static checks
tools/zola serve        # local preview at http://127.0.0.1:1111/
```

## Verification

```bash
npm ci
npm test                # build, Python contracts/release fixtures, Playwright
```

Browser checks cover the homepage, documentation navigation, code copying,
language switching, mobile layouts, and Pagefind English/Chinese query fixtures.

## Deployment

`.github/workflows/deploy.yml` builds and verifies the site on pushes and pull
requests. On non-pull-request runs it downloads the latest Workflow and CLI
release assets into `public/`, verifies the release gate, and deploys to GitHub
Pages at `drycc.dev`. The production CNAME is `static/CNAME`.

## Content

English topics live in `content/topics/<slug>.md`; Chinese topics use the
matching `content/topics/zh-cn-<slug>.md` path. Navigation sections and
language pairs are defined in `_data/nav.yml`. See `AGENTS.md` for authoring,
link, asset, bilingual, and API naming rules.
