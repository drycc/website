# Drycc Site System Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace the Docsy presentation layer with a coherent, bilingual, engineering-focused Drycc website while preserving Hugo content, URLs, and release publishing.

**Architecture:** Hugo Extended renders project-owned layouts and shortcodes into static HTML. Project SCSS and small JavaScript modules provide the visual system and progressive enhancement; Pagefind Extended indexes the built site in separate English and Chinese locale indexes.

**Tech Stack:** Hugo Extended v0.151.0, Goldmark, SCSS, vanilla JavaScript, Node.js 22, Pagefind Extended via npm `pagefind`, Python `unittest`, Playwright, axe-core, Podman, Woodpecker.

**Spec:** `docs/specs/2026-12-25-drycc-site-system-design.md`

## Global Constraints

- Preserve the mirrored `content/en/` and `content/zh-cn/` trees, existing public content URLs, CLI/API fidelity, and release asset publishing.
- Use Hugo Extended v0.151.0 and production `baseURL: "https://www.drycc.cc/"`; local browser builds use `http://127.0.0.1:1313/`.
- Do not retain Docsy runtime dependencies, Bootstrap, jQuery, external fonts, icon CDNs, or runtime third-party requests.
- Use the npm package `pagefind` with its Extended platform binaries; commit `package-lock.json` and install with `npm ci`.
- Do not install browser binaries in the production release image or packages at container runtime.
- Repository-tracked implementation text and commits use English; homepage and UI content has equivalent English and Chinese versions.
- Never invent CLI output, releases, capabilities, or architecture claims. Omit unverified output.
- Keep `public/`, Hugo resources, dependencies, and browser artifacts generated and uncommitted.
- The required final gate is `make test` plus `make build`; any unrun check is reported as not verified.

## Review Focus

- Missing or unusual relative Markdown targets must resolve or fail the static gate rather than emit raw `.md` links; Task 1 and Task 2 own content and render-hook tests.
- Indented CLI blocks and mixed Chinese/ASCII prose must receive the same code and search behavior as fenced English blocks; Task 4 and Task 6 own these fixtures.
- English prose under legacy `/zh-cn/blog/releases/` URLs remains in the Chinese locale index without being mislabeled as translated; Task 6 owns the locale test.
- Repeated headings in compiled Controller API sections must not produce duplicate print IDs; Task 5 owns print fixtures.
- Linux amd64 optional binaries, bind-mounted source ownership, shallow Git history, and subpath asset URLs must not silently break release builds; Task 7 owns the container and release checks.

---

### Task 1: Content Integrity and Test Harness

**Files:**
- Create: `tests/content_integrity_test.py`
- Create: `tests/generated_site_test.py`
- Create: `tests/support/html_site.py`
- Modify: `content/en/docs/contribution-guidelines/overview.md`
- Modify: `content/zh-cn/docs/contribution-guidelines/overview.md`
- Modify: affected documentation files containing body-level H1 headings in both languages
- Modify: `content/en/_index.md`, `content/zh-cn/_index.md`, `content/en/about/index.md`, `content/zh-cn/about/index.md` front matter/content only for menu weights and the duplicate About paragraph
- Modify: `content/en/docs/_index.md`, `content/zh-cn/docs/_index.md` for explicit main-menu weight
- Modify: `hugo.yaml`
- Modify: `package.json`
- Modify: `.gitignore`
- Modify: `package-lock.json`
- Test: `tests/content_integrity_test.py`, `tests/generated_site_test.py`

**Interfaces:**
- Produces: `python3 -m unittest discover -s tests -p '*_test.py'` for offline content and generated-output tests.
- Produces: `npm run build:test`, which builds into `public/` with base URL `http://127.0.0.1:1313/`; later tasks add Pagefind to this command.
- Produces: reusable `HTMLParser` helpers in `tests/support/html_site.py` for links, IDs, landmarks, scripts, images, and attributes.

- [ ] **Step 1: Write failing content integrity tests**

Test that both language path sets are identical; no link target is `../troubleshooting/index.md`; no documentation body begins with an H1 after front matter; Docs has a lower main-menu weight than About; the Chinese About page has no adjacent duplicate paragraph; and `hugo.yaml` contains `hasCJKLanguage: true` and production `baseURL: "https://www.drycc.cc/"`.

- [ ] **Step 2: Run the new tests and confirm the expected failures**

Run: `python3 -m unittest tests.content_integrity_test -v`
Expected: FAIL on legacy troubleshooting targets, body H1s, tied menu weights, duplicate About prose, and missing configuration.

- [ ] **Step 3: Repair only the identified content and configuration defects**

Change troubleshooting targets to `../troubleshooting/_index.md`; demote body H1s to H2 in both languages; remove the duplicate Chinese About paragraph; assign main-menu weights Docs 10, About 20, Blog 30, Community 40; add `hasCJKLanguage: true` and the production base URL. Rename package metadata from Docsy example values to Drycc website values, stop ignoring `package-lock.json`, and add the initial pinned formatting/test scripts without removing Docsy yet.

- [ ] **Step 4: Verify content tests and the existing Hugo build**

Run: `npm run build:test && python3 -m unittest tests.content_integrity_test tests.chart_sources_test -v`
Expected: PASS; Hugo builds with the existing theme.

- [ ] **Step 5: Commit the design, plan, harness, and content repairs**

```bash
git add docs tests content hugo.yaml package.json package-lock.json .gitignore
git commit -m "docs(website): add site system design and integrity checks"
```

### Task 2: Project-Owned Base Theme and URL Rendering

**Files:**
- Create: `layouts/_default/baseof.html`, `layouts/_default/single.html`, `layouts/_default/list.html`, `layouts/home.html`
- Create: `layouts/partials/site/{head,header,footer,seo,theme-script}.html`
- Create: `layouts/_markup/render-heading.html`, `layouts/_markup/render-link.html`
- Create: `assets/scss/main.scss` and focused token/base/component partials
- Create: `assets/js/site.js`
- Create: `i18n/en.toml`, `i18n/zh-cn.toml`
- Delete: `layouts/_default/_markup/render-heading.html`
- Modify: `tests/generated_site_test.py`
- Modify: `hugo.yaml`

**Interfaces:**
- Produces: shared partials `site/head`, `site/header`, `site/footer`, `site/seo`, and `site/theme-script` used by every later page type.
- Produces: CSS theme attributes `data-theme="light|dark"` on `<html>` and a `drycc-theme` localStorage preference.
- Produces: Markdown link rendering that resolves page/section targets and fragments through `.Page.GetPage`; unresolved targets fail the generated-output link test.
- Consumes: the HTML helpers and `npm run build:test` from Task 1.

- [ ] **Step 1: Add failing base-document and link-resolution tests**

Assert correct `lang`, localized title/description, canonical and hreflang URLs, local CSS/JS only, theme controls, no Docsy classes/assets, no external runtime URLs, and no `[i18n]` placeholders. Include generated-output cases for relative `.md`, section-directory, external, and fragment links.

- [ ] **Step 2: Run the generated-output tests against Docsy**

Run: `npm run build:test && python3 -m unittest tests.generated_site_test -v`
Expected: FAIL on project-owned theme, external assets, and new link/SEO contracts.

- [ ] **Step 3: Implement the base layouts, design tokens, navigation, footer, and theme behavior**

Use semantic landmarks and native disclosures. Apply the saved/system theme before paint, preserve navy brand surfaces, respect reduced motion, and supply complete bilingual UI strings. Set `markup.highlight.noClasses: false`, remove deprecated `pygments*` keys, and provide paired Chroma styles. Keep default list/single templates functional for every existing page while later tasks add specialized layouts.

- [ ] **Step 4: Implement heading and link render hooks**

Localize heading anchor labels. Resolve internal Markdown and section links with Hugo page lookup, preserve fragments and external URLs, and use language-aware relative permalinks. Do not silently emit a missing target.

- [ ] **Step 5: Run unit tests and verify the complete base theme**

Run: `npm run build:test && npm run test:unit`
Expected: PASS with no missing translation or template errors.

- [ ] **Step 6: Commit**

```bash
git add layouts assets i18n tests hugo.yaml
git commit -m "feat(website): add project-owned base theme"
```

### Task 3: Engineering-Focused Homepage

**Files:**
- Create: `data/homepage/en.yaml`, `data/homepage/zh-cn.yaml`
- Create: `layouts/partials/home/{hero,capabilities,workflow,operations,paths,recent}.html`
- Modify: `layouts/home.html`
- Modify: homepage SCSS partials
- Modify: `content/en/_index.md`, `content/zh-cn/_index.md` to remove Docsy blocks
- Modify: `tests/generated_site_test.py`, `tests/content_integrity_test.py`

**Interfaces:**
- Consumes: `.Site.Data.homepage[.Site.Language.Lang]` with keys `hero`, `capabilities`, `workflow`, `operations`, `paths`, and `recent`.
- `hero` contains localized `eyebrow`, `title`, `description`, `actions`, `prerequisites`, `commands`, and `badges`; each action/link has `label` and `url`.
- Capability groups are exactly `Build`, `Run`, `Connect`, and `Operate`, with localized descriptions and documentation destinations.

- [ ] **Step 1: Write failing homepage contract tests**

Assert the four capability groups, terminal region, prerequisite links, Source → Build → Release → Run stages, documentation paths, and recent posts. Assert presence of `git push drycc main` and `--ptype=web`, absence of the database-community claim, tawk card, legacy amd64/arm64 badge, fake output, and `Git_Push_Flow.png`. Compare English and Chinese section/link/command structure.

- [ ] **Step 2: Run the homepage tests**

Run: `npm run build:test && python3 -m unittest tests.generated_site_test -k homepage -v`
Expected: FAIL because the Docsy block homepage does not satisfy the new contract.

- [ ] **Step 3: Add localized homepage data and semantic partials**

Derive commands from Deploy Your First App. State repository, CLI authentication, TLS, and SSH-key prerequisites. Identify addons as optional and separately installed. Select recent posts by date in Hugo and label them as recent posts, not the newest upstream release.

- [ ] **Step 4: Implement responsive homepage styling**

Build the dark navy hero and terminal panel, compact capability labels, four task groups, semantic deployment flow, operation/documentation cards, and final CTA. Verify light/dark surfaces and mobile behavior without external fonts or icon libraries.

- [ ] **Step 5: Run all static tests**

Run: `npm run build:test && npm run test:unit`
Expected: PASS in both languages with identical command and link structure.

- [ ] **Step 6: Commit**

```bash
git add data layouts assets content tests
git commit -m "feat(website): redesign homepage around developer workflows"
```

### Task 4: Documentation Navigation, Reading, and Code

**Files:**
- Create: `layouts/docs/single.html`, `layouts/docs/list.html`
- Create: `layouts/partials/docs/{nav,breadcrumbs,toc,pager,meta}.html`
- Create: `layouts/_markup/render-codeblock.html`
- Create: `assets/js/docs.js` and documentation SCSS partials
- Modify: shared heading/link hooks and base partials as required
- Modify: `tests/generated_site_test.py`

**Interfaces:**
- Produces: recursive docs navigation ordered by `weight`, then language-neutral content path; active branches open by default.
- Produces: previous/next links within the current section using the same comparator.
- Produces: `data-code-copy` controls progressively attached to every article `pre > code`, including indented blocks.

- [ ] **Step 1: Add failing documentation tests**

Use Quickstart, Installing Workflow, Deploying Apps, Managing App Configuration, and Controller API v2.3 fixtures. Assert active-branch navigation, stable tied ordering, breadcrumbs, localized TOC, section cards, previous/next, source/edit/issue/lastmod links, and copy controls on both fenced and indented code.

- [ ] **Step 2: Run documentation tests**

Run: `npm run build:test && python3 -m unittest tests.generated_site_test -k docs -v`
Expected: FAIL on the new navigation and code contracts.

- [ ] **Step 3: Implement documentation layouts and navigation**

Generate the tree from Hugo content, not a manual slug-pair file. Use native disclosures for non-active branches and mobile nav/TOC. Keep prose near 70–80 characters and provide independently scrolling code/table containers.

- [ ] **Step 4: Implement code and contribution behavior**

Enhance all article `pre > code` blocks without changing their text, add accessible copy state, preserve localized heading anchors, and replace analytics-dependent feedback with edit and documentation-issue paths.

- [ ] **Step 5: Run documentation and regression tests**

Run: `npm run build:test && npm run test:unit`
Expected: PASS, including long API reference and tied-order fixtures.

- [ ] **Step 6: Commit**

```bash
git add layouts assets tests
git commit -m "feat(website): rebuild documentation navigation and reading"
```

### Task 5: Secondary Pages and Documentation Print Output

**Files:**
- Create: specialized About, Community, Blog, Release, Search, Taxonomy, 404, and PRINT layouts under `layouts/`
- Create: corresponding focused partials and SCSS as needed
- Modify: `content/en/about/index.md`, `content/zh-cn/about/index.md`, `content/en/community/_index.md`, `content/zh-cn/community/_index.md`
- Modify: `content/en/docs/_index.md`, `content/zh-cn/docs/_index.md` for documentation-only PRINT output
- Modify: `hugo.yaml`, `layouts/404.html`
- Modify: `tests/generated_site_test.py`

**Interfaces:**
- Produces: HTML/RSS for normal sections and HTML/PRINT/RSS only for documentation sections.
- Produces: print ID namespacing derived from each page's language-neutral relative path, applied to heading IDs and matching local fragments.
- Consumes: shared header/footer/SEO and documentation content ordering from Tasks 2–4.

- [ ] **Step 1: Add failing secondary-page and print tests**

Assert non-Docsy About/Community content, populated community actions, localized blog/release lists and RSS, search/404 landmarks, taxonomy empty states, no blog/community PRINT output, and zero duplicate IDs in every generated documentation PRINT page.

- [ ] **Step 2: Run secondary-page tests**

Run: `npm run build:test && python3 -m unittest tests.generated_site_test -k 'secondary or print' -v`
Expected: FAIL on missing layouts and print integrity.

- [ ] **Step 3: Implement secondary layouts and localized content**

Replace About blocks with semantic sections; populate Community from configured Drycc links and semantic SVG icon IDs; implement blog/news/release lists and posts, dates, descriptions, RSS, empty taxonomies, search shell, and branded 404.

- [ ] **Step 4: Implement documentation-only PRINT with unique anchors**

Compile descendant pages in navigation order, namespace each page's IDs/local fragments using a stable path-derived prefix, strip interactive controls, and add print CSS with visible resolved link destinations.

- [ ] **Step 5: Run all static tests**

Run: `npm run build:test && npm run test:unit`
Expected: PASS with no duplicate print IDs or missing secondary layout warnings.

- [ ] **Step 6: Commit**

```bash
git add layouts assets content hugo.yaml tests
git commit -m "feat(website): unify secondary pages and documentation printing"
```

### Task 6: Pagefind Extended Search and Browser Harness

**Files:**
- Create: `pagefind.yml`, `playwright.config.mjs`, `tests/browser/search.spec.mjs`, `tests/browser/support.mjs`
- Create: `assets/js/search.js` and search partial/layout styles
- Modify: `package.json`, `package-lock.json`
- Modify: base, print, search, 404, and taxonomy templates for Pagefind boundaries
- Modify: build scripts to run Pagefind after Hugo

**Interfaces:**
- Produces: `npm run build:test` = local-baseURL Hugo build followed by pinned Extended `pagefind --site public`.
- Produces: `npm run test:browser` = Playwright against `http://127.0.0.1:1313/`, with a local static server started by Playwright.
- Produces: locale-scoped search using relative Pagefind bundle URLs and `data-pagefind-body` on exactly one indexable region per indexable page.

- [ ] **Step 1: Add failing search and indexing tests**

Statically assert PRINT/search/404/empty-taxonomy exclusions and local bundle paths. In Playwright, query English `healthchecks` and `Controller API`, Chinese `健康检查`, `应用配置`, and mixed `安装 Workflow` / `配置 Postgres`; assert expected localized pages and URL locale isolation. Assert no result URL contains `-print/`, `/search/`, or `/404.html`.

- [ ] **Step 2: Run the search tests before implementation**

Run: `npm run build:test && npm run test:browser -- --grep search`
Expected: FAIL because Pagefind assets and the new search interface are absent.

- [ ] **Step 3: Install and configure pinned Pagefind Extended and Playwright**

Regenerate the lockfile with `npm install --save-dev --save-exact pagefind@1.6.0 @playwright/test@1.65.1` and commit it. Configure index boundaries, language detection, and relative bundle loading; do not download assets during test execution.

- [ ] **Step 4: Implement the localized search interface**

Provide keyboard-accessible modal/page search, snippets, loading/no-results states, and a no-JavaScript documentation fallback. Keep legacy English-prose Chinese release URLs in the Chinese locale index.

- [ ] **Step 5: Run search and static tests**

Run: `npm run build:test && npm run test:unit && npm run test:browser -- --grep search`
Expected: PASS, including Chinese compound and mixed CJK+ASCII queries.

- [ ] **Step 6: Commit**

```bash
git add pagefind.yml playwright.config.mjs tests assets layouts package.json package-lock.json
git commit -m "feat(website): add localized offline search"
```

### Task 7: Docsy Removal and Reproducible Release Pipeline

**Files:**
- Create: `layouts/shortcodes/alert.html`, `layouts/shortcodes/pageinfo.html`
- Modify: `hugo.yaml`, `go.mod`, `package.json`, `package-lock.json`, `Dockerfile`, `Makefile`, `docker-compose.yaml`, `netlify.toml`, `.woodpecker/publish-docs.yml`, `AGENTS.md`
- Create: `.woodpecker/verify.yml`
- Delete: `go.sum`, `docsy.work`, `docsy.work.sum`, `config.yaml`, unused Docsy background SVGs, `content/fileList.txt`, and obsolete nested i18n files
- Modify: `tests/content_integrity_test.py`, `tests/generated_site_test.py`

**Interfaces:**
- Produces: `npm run build:production` as the canonical Hugo + Pagefind release command.
- Produces: shared `make test-style`, `make test-unit`, and `make test` targets using a test image target with browser dependencies; `make build` uses the production target without browser dependencies.
- Produces: compatible local rendering for the existing `alert` and `pageinfo` argument forms.

- [ ] **Step 1: Add failing removal and release-contract tests**

Assert no Docsy import/workspace/shortcode remains, no old nested i18n or FontAwesome dependency remains, local alerts render in both languages, lockfile is tracked, container files contain no runtime `npm install`, and release verification checks `CNAME` plus both security text resources.

- [ ] **Step 2: Run removal tests**

Run: `npm run test:unit -- --failfast`
Expected: FAIL on remaining Docsy and release-pipeline contracts.

- [ ] **Step 3: Replace shortcodes and remove Docsy artifacts**

Implement local alert/pageinfo rendering, remove the Docsy module and workspace/configuration residue, delete `config.yaml` and obsolete assets, and update `AGENTS.md` to describe the project-owned Hugo architecture and new test/build commands.

- [ ] **Step 4: Make container and CI builds deterministic**

Install locked Node dependencies at image build time outside the bind mount, pin Hugo v0.151.0, configure only the exact Git mount as safe, and invoke the canonical build command. Add a separate test image target with Playwright/Chromium. Map `test-style` to pinned formatting checks, `test-unit` to offline Python checks, and `test` to the complete unit/browser gate. Update Compose, Netlify, and Woodpecker; add non-tag verification and fail publishing if required release assets or `public/CNAME` are absent.

- [ ] **Step 5: Run the full container-independent test profile**

Run: `npm ci && npm test`
Expected: PASS with no network access during test execution.

- [ ] **Step 6: Build and test through the actual container targets**

Run: `make test && make build`
Expected: PASS; Linux amd64 Pagefind Extended, Git metadata, Hugo version, CNAME, and security assets are verified.

- [ ] **Step 7: Commit**

```bash
git add layouts hugo.yaml go.mod package.json package-lock.json Dockerfile Makefile docker-compose.yaml netlify.toml .woodpecker AGENTS.md tests
git add -u
git commit -m "feat(website): remove Docsy and verify release builds"
```

### Task 8: Accessibility, Responsive Browser Gate, and Final Review

**Files:**
- Create: `tests/browser/{navigation,theme,code,accessibility,responsive}.spec.mjs`
- Modify: `package.json`, `package-lock.json`, Playwright support helpers
- Modify: any layout/SCSS/JS for defects exposed by the browser gate
- Modify: `tests/generated_site_test.py` for final static regressions

**Interfaces:**
- Consumes: the complete production-like local site and Playwright harness from Tasks 2–7.
- Produces: `npm test` as the complete unit/browser gate and deterministic screenshots under the ignored Playwright output directory.

- [ ] **Step 1: Add the remaining failing browser checks**

Cover English/Chinese home, regular docs, long API docs, blog/releases, community, search, and 404 at 360, 768, 1024, and 1440 px. Test mobile disclosures, keyboard focus, theme persistence, code copying, no-JavaScript navigation/fallback, console errors, broken images, external requests, and horizontal overflow.

- [ ] **Step 2: Add automated accessibility checks**

Install a pinned axe-core Playwright integration and run WCAG AA rules in light and dark themes, including Chroma samples. Record and manually review rules automation cannot determine.

- [ ] **Step 3: Run the browser gate and fix each demonstrated defect**

Run: `npm run test:browser`
Expected: initial FAIL only for reproducible defects; fix the owning layout/style/script and rerun the affected spec before moving to the next defect.

- [ ] **Step 4: Run every final verification path**

Run: `npm ci && npm test && make test && make build`
Expected: PASS. Inspect screenshots for both languages and themes; report any visual or platform check not actually executed.

- [ ] **Step 5: Commit the verified implementation**

```bash
git add assets layouts tests package.json package-lock.json playwright.config.mjs
git commit -m "test(website): verify accessible responsive site behavior"
```
