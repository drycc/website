# OpenStor Foundation Design

## Intent

Rebuild the Drycc website on the current OpenStor implementation. The selected
baseline's appearance and behavior are authoritative; this is not another theme
inspired by OpenStor. Drycc retains its name, product content, CLI examples,
and bilingual documentation. The prior Hugo/Docsy presentation and custom Hugo
theme are removed.

The authoritative baseline is `openstor/website` main at
`c8cac2bece4a194f8e2771e8d9ca24dc08487464` (`2026-12-25T21:14:41+08:00`,
`fix: enable Chinese search with Pagefind extended binary`).

## Goals

- Use the baseline's Zola templates, Sass, JavaScript, page structure, dark
  visual system, documentation cards, navigation, language switching, search,
  and build checks without an alternative visual variant.
- Replace OpenStor identity, homepage content, navigation labels,
  documentation, diagrams, and repository links with authoritative Drycc
  equivalents.
- Deterministically process all 98 English and 98 Simplified Chinese source
  documents, including visible content stored in front matter, configuration,
  and i18n files.
- Preserve Drycc CLI commands, output, API fields, enum values, and platform
  behavior descriptions.
- Provide an original Drycc SVG logo and favicon suited to the baseline's dark,
  engineering-focused interface.
- Build and verify the site locally before any merge, push, or deployment.

## Non-goals

- Preserving the old Hugo/Docsy architecture, custom Hugo visual system, Hugo
  shortcodes, Hugo templates, or Hugo-specific configuration.
- Copying OpenStor product documentation, claims, repository links, logo, or
  release content into the Drycc site.
- Translating legacy release posts that currently contain English prose in the
  Chinese content tree.
- Preserving old `/docs/`, blog, PRINT, RSS, taxonomy, reading-time, lastmod,
  or light/dark-theme-toggle features. The baseline's single dark presentation
  and `/topics/` structure are authoritative.
- Preserving every old public URL. The OpenStor `/topics/` structure is the
  canonical structure.
- Deploying or publishing without an additional explicit instruction.

## Constraints

- Templates, Sass, and JavaScript remain byte-identical to the baseline except
  for documented brand, content, repository, localization, or integration
  changes. Do not introduce a second visual variant.
- Drycc product copy comes from tracked Drycc documentation. No invented CLI
  output, capability, release, or architecture claim is allowed.
- English and Chinese topic sets and navigation order must mirror each other.
  The baseline missing-translation fallback is retained only as a defensive
  mechanism and is not permission for an incomplete delivery.
- Historical MinIO names, commit messages, documentation references, and URLs
  in Drycc content are retained as upstream/historical facts.
- Pagefind Extended remains mandatory for Chinese segmentation. The baseline
  already includes the correct extended-binary deployment configuration.
- `drycc.dev` remains the production CNAME.
- Required release assets are never committed. Their actual download belongs
  to the tag release pipeline; local tests use deterministic fixtures instead.
- No generated `public/`, Zola cache, Node dependency, browser result, tool
  download, or temporary migration artifact is committed.

## Approaches

### Retain the custom Hugo theme

This preserves the rejected visual implementation and does not copy the current
OpenStor implementation. It is not selected.

### Copy the current OpenStor implementation and migrate Drycc content

This uses the exact Zola baseline and replaces only identity, content, and
required integrations. It is the selected approach.

### Copy only OpenStor visual styles into Hugo

This would not reproduce OpenStor behavior, structure, or build system. It is
not selected.

## Baseline implementation and provenance

Copy from the selected commit:

- `templates/` and `sass/`, including homepage, dark documentation layout,
  cards, navigation, search modal, breadcrumbs, and section handling.
- `static/assets/js/`, fonts, and baseline front-end behavior.
- Zola configuration, Pagefind configuration, build/check scripts, and current
  build/deployment references.
- Documentation templates and navigation macros.
- Provenance and license notices required by the baseline.

Do not copy OpenStor Markdown topics, OpenStor logo/product marks, OpenStor
repository links, or OpenStor-specific homepage/release text.

The existing Drycc Hugo configuration, layouts, assets, Docsy module files,
workspace files, and custom build scripts are removed rather than maintained
as a second site.

### Offline baseline manifest

Add `build/baseline-manifest.json` containing the baseline commit and the
expected SHA-256 for every copied template, Sass, and JavaScript file. Add
`build/check_baseline.py` to compare current files offline. Any changed file
must be listed in `build/baseline-diffs.json` with its baseline hash and a
brand/content/integration reason. An unlisted hash difference fails the check.

The baseline commit is the only provenance needed for this comparison; no
second copy of the upstream repository is committed.

## Drycc identity and logo

Create an original SVG logo family consisting of a compact mark and favicon:

- A rounded-square container silhouette suitable for the baseline header.
- A simple geometric terminal/container glyph built from a small number of
  flat shapes, readable at 16 px and 44 px.
- Cyan as the primary mark with a restrained emerald accent, compatible with
  the baseline's dark blue/emerald visual system.
- No text embedded in the mark, external font, raster image, or OpenStor glyph.
  The adjacent wordmark remains the text `Drycc`.

The logo is original to Drycc and must not be a recolored OpenStor mark.

## Complete source disposition

All 98 source documents in each language receive exactly one deterministic
 disposition. No source file is silently dropped and no additional standalone
topic is invented.

| Source class | Count per language | Disposition |
|---|---:|---|
| Root `_index.md` | 1 | Replaced by the baseline homepage data/template; not a topic. |
| `search.md` | 1 | Retired in favor of the baseline search page. |
| `docs/_index.md` | 1 | Becomes the baseline `content/topics/_index.md` section. |
| `docs/*/_index.md` | 10 | Absorbed into `_data/nav.yml` section metadata and generated landing links; no standalone topic. |
| `blog/_index.md`, `blog/news/_index.md`, `blog/releases/_index.md` | 3 | Absorbed into the release navigation section and its summary; no standalone topic. |
| `about/index.md`, `community/_index.md` | 2 | Become standalone topics with all visible structured content. |
| Regular `docs/**` pages | 63 | Become standalone topics. |
| `blog/releases/*.md` and `blog/news/*.md` | 17 | Become standalone release/news topics. |
| **Total source documents** | **98** | **82 standalone topics plus one `topics/_index.md` section and one homepage.** |

The expected generated topic set is exactly 82 standalone Markdown topics per
language, plus `topics/_index.md`. A test compares this count and every mapped
source disposition.

### Slug rules

- Regular docs use `<section>-<source-stem>` for every page, not only for
  collisions. Example: `quickstart-overview` and
  `contribution-guidelines-overview`.
- About becomes `about` and `zh-cn-about`; Community becomes `community` and
  `zh-cn-community`. The contribution guide becomes
  `contribution-guidelines-community`, so there is no collision.
- Release posts use `release-v<digits-separated-by-hyphens>`, for example
  `release-v1-8-1`. Dots are never used in release filenames.
- News posts use `news-<source-stem>`.
- Chinese topics prefix the mapped English slug with `zh-cn-`.
- Navigation order uses `(weight, language_neutral_source_path)` for every
  section and page, including tied weights.

This resolves all six known collision classes: Community, overview, Workflow,
applications, roadmap, and releases.

### About and Community content

Preserve all currently visible content, including content outside the Markdown
body:

- About hero, mission, vision, and values from YAML front matter.
- Community cards, links, descriptions, and labels sourced from Hugo
  configuration and i18n files.
- Localized titles, descriptions, and navigation entries.

The baseline-compatible topic template presents this structured content without
adding a new visual variant.

## Markdown and link conversion

- Convert YAML front matter to TOML. Preserve `title`, `description`, and native
  TOML `date` values for all blog/release posts.
- When `description` is missing, use the first meaningful body paragraph. For a
  bodyless index, use its existing `title` or `linkTitle`.
- Treat removal of body-level H1 headings as a defensive validation rule, not a
  claim that any remain in the current source.
- Convert alerts and pageinfo to a baseline-compatible `<aside
  class="docs-index-note">` with the original title and body. Info/primary use
  `role="note"`; warning/danger use `role="alert"`. The baseline offers a single
  neutral note style, so no severity-specific CSS is added and no color semantics
  are promised.
- Normalize indented code blocks to fenced blocks when needed to prevent Zola
  template parsing. Preserve every command character, including all four
  `{{index .data "tls.crt" | base64decode}}` examples. Add build assertions for
  literal `{{` and `{%` sequences in code.
- Rewrite inline and reference-style `.md` links, relative directory links
  without `.md`, and site-root-relative links using the same slug map. Preserve
  external URLs and static resources.
- Keep existing explicit ASCII heading IDs. For every non-ASCII heading or
  fragment reference, assign the corresponding English document's heading ID
  and rewrite all references consistently. The baseline's default anchor
  slugification remains unchanged.
- Extend `build/check_links.py` to validate both the target path and every
  `#fragment` against an HTML `id` in the target document. Tests include all
  currently known non-ASCII fragments and directory-style links.
- Copy current diagrams and security text resources to baseline-compatible
  static paths. Do not publish `Diagrams.graffle` and do not embed the legacy
  Deis-era `Git_Push_Flow.png` on the homepage.
- Preserve `static/docs/security/1d6a97d0.txt` and
  `static/zh-cn/docs/security/1d6a97d0.txt` at those exact URLs, even though
  the public key contents are identical.

## Homepage and navigation

Use the baseline homepage template and section order without visual redesign:

1. Hero with product description, primary actions, badges, and a real Drycc
   application quickstart.
2. Release area driven by actual Drycc release content and canonical GitHub
   links.
3. Capability cards for Build, Run, Connect, and Operate.
4. Source → Build → Release → Run and production/operations paths.
5. Documentation cards for Quickstart, installing Workflow, CLI, architecture,
   Controller API, and troubleshooting.
6. Final Quickstart and GitHub actions.

The quickstart uses commands from the current Deploy Your First App guide and
states running Workflow, CLI authentication, sample repo, SSH key, wildcard
DNS/gateway, and trusted TLS prerequisites. Required flags such as `--ptype=web`
are preserved. Optional addons are identified as a separately installed
Crossplane-based stack.

The main navigation uses baseline dropdowns for Drycc documentation groups,
download, search, language selection, and GitHub. The footer retains the
localized Terms of Service and Cookie Policy URLs and copyright start year 2015.

Update `docs/roadmap/releases.md` in both languages so its authoring
instructions point to the new `content/topics/release-*.md` and
`content/topics/zh-cn-release-*.md` paths and the selected release pipeline.

## Toolchain and release architecture

### Reproducible tools

- Use Zola v0.23.6 and Pagefind Extended v1.6.0 with pinned download URLs and
  SHA-256 checksums in the build scripts. The Pagefind Extended checksum comes
  from the selected baseline.
- Local development may bootstrap tools once into a git-ignored tools directory
  after checksum validation. CI/container images download and verify tools at
  image build time, never at container startup.
- Use GitHub Actions and GitHub Pages like the baseline. Keep no Woodpecker
  pipeline or container build system. `.github/workflows/deploy.yml` runs on
  pushes to `main`, pull requests, and manual dispatch, builds with the pinned
  Zola and Pagefind Extended tools, runs static, contract, release-gate, and
  browser checks, downloads the latest Workflow and CLI release assets into
  `public/` on non-pull-request runs, verifies `drycc.dev` CNAME and required
  assets, uploads the Pages artifact, and deploys the site.
- `AGENTS.md` and `README.md` describe the Zola structure, commands,
  navigation, build/test interface, GitHub Actions deployment, and release
  contract in the same delivery.

Local acceptance never requires live release downloads. It verifies the release
 gate using present/absent fixtures; the tag pipeline verifies the real assets.

## Search and localization

- Use the baseline English/Chinese language selector and defensive fallback.
- Pagefind Extended creates separate English and Chinese locale indexes.
- Exclude repeated navigation, PRINT-like generated content if any, search,
  404, and empty taxonomy output from indexing.
- Test English technical terms, Chinese single terms, Chinese compounds, and
  mixed CJK+ASCII queries with expected localized results.
- Include a query for English prose in a legacy Chinese release URL. It returns
  the `/zh-cn/` URL in the Chinese locale without being treated as a translation
  or displacing expected Chinese documentation results.
- Update `AGENTS.md` and `README.md` with the new authoring and language rules.

## Verification and acceptance

The implementation is complete only when all applicable checks pass locally:

- `zola build` with no template or Markdown parsing errors.
- `python3 build/check_links.py` with no missing target path or fragment.
- The existing chart-source contract tests are preserved and adapted to the new
  topic paths.
- Source disposition, exact topic counts, mirrored navigation, slug uniqueness,
  and baseline hash checks pass.
- No `openstor` or `OpenStor` product identity appears in generated output,
  except in the explicit license/provenance files `LICENSE*` and `NOTICE`.
  Build/design documents may mention the baseline, and historical MinIO
  references in Drycc content remain allowed.
- Every copied baseline template, Sass, and JavaScript file is either
  byte-identical or listed in `build/baseline-diffs.json`.
- All declared Pagefind Extended query fixtures pass.
- Browser checks pass at mobile and desktop sizes for homepage, documentation,
  navigation, search, code copying, language switching, and logo rendering.
- `public/CNAME` and both exact security-key URLs exist.
- Release-gate fixture tests correctly accept complete assets and reject
  missing assets. Real release assets are verified only by the tag pipeline.
- Any check not executed is explicitly reported as not verified.

## Implementation boundaries left to the builder

- Exact migration helper decomposition and test names.
- Exact geometric logo paths within the stated visual concept.
- Final English and Chinese homepage wording derived from tracked Drycc docs.
- Exact release fixture file layout and browser-runner installation details.
