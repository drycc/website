# Drycc Site System Design

## Intent

Build a coherent, engineering-focused Drycc website that helps developers
evaluate the platform, run a real quickstart, and navigate long-form
documentation. The site must express Drycc's own identity: open,
Kubernetes-native, lightweight, direct, and friendly to developers.

The closest existing implementation is the current Hugo/Docsy site:
`content/en/_index.md`, `hugo.yaml`, `layouts/`, `assets/scss/`, and
`tests/chart_sources_test.py`. OpenStor is a semantic reference for
task-oriented homepage content and compact documentation navigation only;
its code, assets, text, and visual identity must not be copied.

## Goals

- Make the homepage explain what Drycc does, how deployment works, and where
  to start within the first viewport.
- Use real product commands, documented capabilities, and links to relevant
  guides instead of generic marketing claims.
- Establish a project-owned visual system for the homepage, documentation,
  blog, releases, community, about, search, and error pages.
- Provide compact documentation navigation, an in-page table of contents,
  accessible code copying, breadcrumbs, and previous/next navigation.
- Provide light and dark reading themes while retaining a dark navy brand
  hero and header.
- Provide language-aware offline search with Chinese segmentation.
- Preserve English and Simplified Chinese content, public URLs, RSS feeds,
  documentation section print output, and release publishing behavior.
- Make build, content, link, search, and browser checks reproducible and
  hermetic after declared dependencies are installed.

## Non-goals

- Changing Workflow, Controller, CLI, chart, or API behavior.
- Migrating to Zola, another static-site generator, or a client-side
  application framework.
- Rewriting the factual content of all documentation pages, or translating
  historical release and news posts solely to make legacy prose bilingual.
- Adding analytics, a comments backend, testimonials, customer logos, usage
  metrics, or other claims without authoritative data.
- Reproducing OpenStor's layout, text, cards, color palette, or assets.
- Adding a frontend framework, external web-font service, icon CDN, or
  runtime third-party request without a demonstrated requirement.

## Anti-goals

The change fails if it produces any of the following:

- A different theme demo rather than a recognizable Drycc site.
- A dense homepage filled with decorative cards but no useful task path.
- Invented CLI output, compatibility claims, release information, or links.
- Dark documentation with weaker long-form navigation than the current site.
- A large collection of Docsy overrides layered over an active Docsy theme.
- A visual redesign that breaks Chinese content, mobile navigation, existing
  documentation URLs, or release publishing.

## Constraints

- Hugo Extended remains the build engine. English and Simplified Chinese
  remain mirrored under `content/en/` and `content/zh-cn/`.
- Existing Markdown paths, front matter fields, section weights, permalinks,
  taxonomies, and public URL structure remain compatible unless a redirect
  is supplied.
- Repository-tracked code, comments, templates, tests, specifications, and
  plans use English. User-facing page translations use the appropriate
  content language.
- CLI commands, output, API fields, and enum values follow the platform API
  and CLI fidelity contracts. Examples come from the current documentation;
  unverified output is omitted rather than simulated.
- The Woodpecker release flow continues to download Workflow and CLI release
  assets and publish `public/` to the existing destination. It must fail before
  publishing when a required release asset or generated CNAME is missing.
- `public/`, Hugo resources, Node dependencies, and test caches remain
  generated artifacts and are not committed.
- Tests do not require external services or runtime network access.

## Approaches

### Deep Docsy customization

Retain Docsy layouts and override the major page types and styles. This has
lower initial template cost but leaves two competing sources of layout and
CSS rules. Theme upgrades can invalidate overrides, and the result remains
constrained by Docsy's defaults. This approach is not selected.

### Project-owned Hugo presentation system

Retain Hugo and the content model while moving presentation into
project-owned layouts, shortcodes, SCSS, and small JavaScript modules. Docsy
is removed after its used shortcodes and required outputs have compatible
local implementations. This gives one authoritative presentation system and
is the selected approach.

### Zola migration

Rebuild templates and functionality in Zola. This offers presentation
control but adds content, URL, taxonomy, feed, localization, and build
migration work without improving the resulting user experience over the
selected Hugo approach. This approach is not selected.

## Architecture

### Build and dependencies

- Use Hugo Extended, project-owned HTML templates, SCSS compiled through
  Hugo Pipes, and vanilla JavaScript. Do not use Bootstrap, jQuery, React,
  Vue, or a CSS utility framework.
- Align local and container builds on Hugo Extended v0.151.0. A container
  build must not accidentally select a different npm-provided `hugo` binary
  through `node_modules/.bin` path shadowing.
- Commit `package-lock.json` and use `npm ci` for reproducible Node
  dependencies. Remove it from `.gitignore`.
- Remove the Docsy module import and workspace after local replacements cover
  every used feature. Remove unused Docsy-only dependencies and scripts in
  the same delivery.
- Pin the npm package named `pagefind`; its platform-specific optional
  dependencies provide the Extended binary. There is no separate
  `pagefind-extended` npm package. Standard Pagefind is not sufficient because
  the site requires Chinese segmentation. Verify the locked optional binary
  inside the Linux amd64 release container as well as on the development host.
- Use one canonical production build command for Hugo and Pagefind. Install
  release build dependencies while building the container image, outside the
  bind-mounted source directory; never run an unpinned package installation
  when the container starts. `make build`, the container entry point, and
  Woodpecker must all invoke this command.
- Configure Git safe-directory handling for the exact container mount path.
  Release verification must fetch enough Git history for accurate `.Lastmod`
  values or hide those values explicitly when history is unavailable.
- Keep production build dependencies separate from browser-test dependencies.
  Playwright/Chromium or equivalent browser tooling belongs only in the
  development and verification environment, never in the release image.
- Update `docker-compose.yaml` and `netlify.toml` for the project-owned build
  and development commands. Add a non-tag Woodpecker verification pipeline
  for build, static, link, search, and browser checks alongside the existing
  tag-only publishing pipeline.
- Use system UI and monospace font stacks. Use the existing Drycc SVG logo
  and project-owned inline SVG icons.
- Keep npm scripts for development, production build, indexing, content
  tests, link tests, and browser tests.

### Project-owned layout boundaries

The implementation owns at least these layouts and components:

- Base document, header, footer, language selector, theme selector, search,
  mobile navigation, SEO metadata, and 404 page.
- Homepage, documentation section and page, blog/news/release lists and
  posts, community, about, search, taxonomy, RSS, and print layouts.
- Documentation tree, breadcrumbs, in-page TOC, section cards, code blocks,
  previous/next links, source/edit/issue links, and last-modified metadata.
- Local `alert` and `pageinfo` shortcodes compatible with the arguments
  already used in tracked Markdown.
- Modern `layouts/_markup/` heading, link, and code render hooks. The link
  hook resolves relative Markdown pages, section paths, and fragments through
  Hugo page lookup while preserving external links and fragments. Generated
  HTML is still checked independently because a missing target must not emit
  a raw `.md` URL.
- A complete bilingual UI string table in standard `i18n/en.toml` and
  `i18n/zh-cn.toml` files, including localized accessibility labels. Do not
  rely on the old Docsy `module.mounts` to discover nested translation files.
- Semantic icon identifiers mapped to project-owned inline SVGs. Do not render
  the existing FontAwesome class names from `params.links.*.icon`.
- Progressive enhancement for every article `<pre><code>` block, including
  both fenced and four-space-indented Markdown code blocks. Fenced-code render
  hooks alone are insufficient.

The homepage and About page no longer depend on Docsy `blocks/*` shortcodes.
No tracked content may retain a Docsy-only shortcode when the Docsy module is
removed. Remove the obsolete Docsy workspace files, unused background SVGs,
empty `content/fileList.txt`, Docsy-only configuration parameters, and unused
npm scripts and packages.
Replace the legacy Docsy-coupled 404 and heading templates rather than
retaining their CSS classes or unlocalized labels. Remove `config.yaml` with
the Docsy test configuration, keep `hugo.yaml` as the only site configuration,
and update the `AGENTS.md` technology overview and directory listing in the
same delivery.

## Visual system

### Identity and tokens

- Define shared CSS custom properties for color, surfaces, borders,
  typography, spacing, radius, content widths, and focus states.
- Use Drycc navy (`#081B4B`) as the principal brand surface. Use cyan
  (`#3FB1E5`) and green (`#38BB4C`) as restrained functional accents; logo
  red (`#FF2F57`) is not a general-purpose action color.
- Meet WCAG AA contrast for normal text, actions, focus indicators, and code.
  Do not place body text directly over decorative gradients.
- Use system sans-serif for prose and system monospace for commands, code,
  state labels, and compact engineering metadata.
- Remove deprecated top-level `pygments*` settings and set
  `markup.highlight.noClasses: false`. Provide paired light and dark Chroma
  token styles driven by the theme; inline light-theme token colors are not
  acceptable in dark mode.
- Keep decoration subordinate to content. Avoid the current full-viewport
  wave background, oversized thin headline, and repetitive generic icon
  cards.

### Theme behavior

- Support light and dark content themes. Initial selection follows the
  operating-system preference; an explicit visitor selection is stored
  locally and applied before first paint to avoid a theme flash.
- The homepage hero, primary navigation, and footer retain the Drycc navy
  identity in both themes. Reading surfaces, cards, code, and documentation
  sidebars use the selected theme.
- Provide a keyboard-accessible theme control with an accessible name and
  visible focus. The site remains usable when JavaScript is unavailable.
- Respect reduced-motion preferences. No essential information depends on
  animation.

### Responsive behavior

- Design mobile first and validate at minimum 360 px, 768 px, 1024 px, and
  1440 px viewports.
- The desktop documentation view uses navigation, article, and TOC columns
  when space permits. Smaller screens expose navigation and TOC through
  native, keyboard-accessible disclosure controls.
- No page may introduce horizontal viewport overflow. Wide code blocks and
  tables scroll within their own containers.
- Touch targets, navigation dismissal, focus order, and disclosure states
  remain usable on mobile and with a keyboard.

## Homepage information architecture

Homepage copy and command data live in language-specific data files, while
`content/<language>/_index.md` retains page metadata. Both languages use the
same template and section order.

### Hero and quickstart

The hero serves an application developer who already has access to a running
Drycc Workflow installation and an installed CLI. Beside the terminal panel,
state the sample-repository, authenticated CLI, trusted-TLS, and SSH-key
prerequisites and link to their guides. It must not imply that `drycc create`
installs the platform. Cluster installation is a separate operator journey
with a direct Install Workflow link in the documentation-path section.

The first viewport contains:

- An eyebrow identifying Drycc as open-source, Kubernetes-native CaaS.
- A concise heading about building, deploying, and scaling applications on
  Kubernetes.
- A short factual description of Workflow and the Twelve-Factor application
  model.
- Primary Quickstart, secondary Documentation, and GitHub actions.
- A terminal-style application quickstart derived from the tracked Deploy
  Your First App and CLI guides. Use a short, coherent subset of sample clone,
  create, `git push drycc main`, domain, request, and scale commands rather
  than unrelated fragments. Preserve mandatory flags verbatim, including
  `--ptype=web` for `drycc domains add`; include the required CA or insecure
  option whenever a TLS command is shown for the default self-signed profile.
  The copy action copies commands without prompts or output.
- A compact set of capability labels backed by tracked documentation, such as
  Buildpacks, Dockerfiles, Container Images, and Gateway API. Do not use the
  legacy amd64/arm64 badge unless architecture support is documented in an
  authoritative guide in the same delivery.

The terminal panel is an accessible labeled region, not an image. Any shown
output must be verified against the real CLI; otherwise the panel shows only
commands and links to the expected next step.

### Product capabilities

Use four task-oriented groups with direct documentation links:

1. **Build**: Buildpacks, Dockerfiles, and container images.
2. **Run**: Procfiles, process scaling, releases, rollback, and health checks.
3. **Connect**: domains, certificates, Gateway API, services, and routes.
4. **Operate**: metrics, logging, resource limits, volumes, and optional
   Crossplane-based addons.

Each group states a concrete outcome and links to the authoritative guide.
The addons description must state that the Workflow installer does not install
the separate addon stack. All localized homepage and About links use Hugo's
language-aware URL functions rather than hardcoded English paths.
Do not use the existing database-community claim, unsupported platform
claims, or generic cards without destinations.

### Deployment model

Present the Source → Build → Release → Run flow as semantic HTML with a
text equivalent. Connect each stage to Concepts, Architecture, Components,
or Deploying Apps documentation. Use existing architecture diagrams only
when they are current and legible at the rendered size.

### Operations and documentation paths

Include compact sections for:

- Production concerns: observability, TLS, domains, storage, upgrades, and
  troubleshooting.
- Documentation paths for Quickstart, Architecture, CLI, Controller API, and
  production deployment.
- Recent release and news posts selected from Hugo content by date. Label
  these as recent posts rather than claiming they are the newest upstream
  release. Link to the complete release list and canonical GitHub releases.
- A final Quickstart action and community/contribution links.

Remove empty slogan-only sections and support/chat cards from the primary
product narrative. Community and support channels remain available on the
Community page and footer.

## Documentation behavior

### Navigation and discovery

- Generate the left navigation from Hugo sections and pages, ordered by
  weight and then a language-neutral content path or filename. Do not use the
  localized title as the tie-breaker and do not introduce a manually
  synchronized slug-pair navigation file. Set explicit main-menu weights so
  Docs precedes About. Add ordering fixtures for currently tied installation,
  application, operations, and top-level navigation items.
- Expand the active branch by default and let visitors independently expand
  other section branches. Preserve navigation state only when doing so does
  not hide the active page.
- Render breadcrumbs and localized section index cards.
- Render `.TableOfContents` for regular documentation pages with multiple
  useful headings. Place it in the wide-screen right rail and in a mobile
  disclosure above the article.
- Provide previous/next links within the current documentation section using
  the same ordering as the section navigation.
- Preserve accessible, localized heading anchors. Add copy buttons and
  overflow containers to all fenced and indented article code blocks without
  altering the code text or prompt characters.

### Reading and contribution

- Keep prose near a readable 70–80 character measure, with distinct rules for
  wide tables and API examples.
- Preserve source, edit, documentation issue, and last-modified links using
  the configured Drycc repository and branch.
- Replace the non-functional analytics-dependent Yes/No feedback widget with
  direct documentation issue and edit paths.
- Retain current-page print styling and scope Hugo's compiled section PRINT
  output to documentation sections only; do not generate empty print outputs
  for blog, community, or taxonomy sections. Print views omit navigation and
  interactive controls and resolve visible link destinations.
- Namespace each compiled page's heading IDs and matching local fragments in
  section print output, strip interactive self-link controls, and test every
  generated print page for duplicate IDs. Correct body-level H1 headings that
  conflict with the project page-title convention in both languages.
- Preserve image rendering, alerts, pageinfo, inline code, tables, and raw
  HTML already used by tracked documentation.

## Other page types

- **About:** replace Docsy blocks with a branded page hero and semantic
  sections for mission, vision, and values in both languages.
- **Community:** present the configured forum, GitHub, addons, video, social,
  contribution, and issue-reporting paths as actionable groups. Do not leave
  an empty placeholder page.
- **Blog and releases:** provide localized list and post layouts, dates,
  descriptions, section navigation, and RSS links.
- **Search:** provide an offline Pagefind interface scoped to the active
  language, with keyboard access, useful snippets, and a no-results state.
- **Taxonomy and 404:** use the same base layout, navigation, search, and
  footer as the rest of the site. Tags and categories retain explicit empty
  states because no tracked page currently assigns them; empty taxonomy pages
  are excluded from Pagefind.
- Set `hasCJKLanguage: true` for correct Chinese summaries and word counts.
  Drop the reading-time indicator rather than presenting a misleading or
  low-value measurement.

## Search and localization

- Set the production `baseURL` to `https://www.drycc.cc/`. Use `.RelPermalink`
  and `relURL` for in-page links and static or Pagefind assets; use absolute
  `.Permalink` values for canonical, `hreflang`, Open Graph, sitemap, and RSS
  URLs. Local development and browser builds override `baseURL` with their
  local origin so no runtime request leaves the test server.
- Set correct `lang`, localized metadata, and `hreflang` alternates for pages
  with translations. Preserve existing Hugo language-switch behavior.
- Scope `data-pagefind-body` to the single indexable article or homepage main
  region. Mark compiled PRINT pages, search, 404, and empty taxonomy output
  with `data-pagefind-ignore="all"`; repeated headers, footers, sidebars, and
  interactive controls are excluded. A doc page must never compete with its
  compiled `-print/` compilation in search results.
- Resolve Pagefind's bundle path relative to the current site base rather than
  hardcoding `/pagefind/`.
- Pagefind reads language from the generated HTML and creates separate
  English and Chinese indexes. Search queries run only against the active
  locale index by default. Locale isolation is defined by URL: English search
  returns no `/zh-cn/` result and Chinese search returns only `/zh-cn/`
  results. English prose in a legacy Chinese release URL is not reclassified.
- Search acceptance includes English technical terms, CLI command names, and
  tracked Chinese queries `健康检查`, `应用配置`, `安装 Workflow`, and
  `配置 Postgres`. Verify expected localized pages and remember that Extended
  Pagefind performs dictionary segmentation, not arbitrary substring matching.
- The site remains navigable when Pagefind or JavaScript is unavailable.

## Verification and acceptance

### Build and static checks

The complete local test profile must:

- Build both languages with Hugo and index the result with Pagefind Extended.
- Run the existing chart-source tests unchanged.
- Verify that English and Chinese Markdown path sets remain identical.
- Verify that no Docsy-only shortcode, missing translation placeholder,
  unresolved internal link, missing local asset, or generated HTML template
  error remains. Repair the existing `../troubleshooting/index.md` references
  and incorrect relative section links in both languages as part of this
  requirement.
- Verify required homepage sections, documentation TOC, language alternates,
  RSS, print output, and search assets exist. Production `hreflang`, canonical,
  Open Graph, sitemap, and RSS URLs are absolute `https://www.drycc.cc/` URLs.
- Verify `public/CNAME` contains `www.drycc.cc`, and both localized
  `docs/security/1d6a97d0.txt` resources are published.
- Assert zero duplicate IDs in every compiled documentation PRINT page and
  assert Pagefind results contain no `-print/`, search, 404, or empty taxonomy
  URL.
- Run without contacting external services.

### Browser checks

Browser checks run against the locally generated site and cover:

- English and Chinese homepage, a regular documentation page, a long API
  reference page, blog/release lists, community, search, and 404.
- Desktop and mobile navigation, active documentation branches, disclosures,
  theme selection and persistence, code copying, and keyboard focus.
- Search queries in both languages and locale-specific results, including the
  declared Chinese single-term, compound, and mixed CJK+ASCII fixtures.
- Automated accessibility checks, including WCAG AA contrast rules, in both
  light and dark themes; manually review any result that automation cannot
  determine.
- A JavaScript-disabled run verifying navigation, native disclosures, readable
  content, and the documented non-search fallback path.
- Absence of horizontal overflow, broken images, console errors, and external
  runtime requests.
- Light and dark themes at the declared viewport sizes, including Chroma code
  samples rather than text surfaces alone.

Use deterministic local fixtures and browser automation installed through
the declared development toolchain. Capture screenshots for design review,
but do not rely on brittle whole-image equality as the only assertion.

### Content acceptance

- Homepage commands and links match the current tracked guides, including
  repository, SSH-key, TLS, and process-type prerequisites and flags.
- Every homepage capability has a valid documentation destination; optional
  addons are identified as a separately installed Crossplane-based stack.
- Repair pre-existing internal-link and bilingual navigation defects needed
  for the new templates without expanding into general documentation rewrites.
- Do not embed the legacy `Git_Push_Flow.png` diagram; its Deis-era component
  and branch labels do not describe the current platform.
- No unverified output, release claim, or platform capability is introduced.
- English and Chinese pages created or substantively reworked in this
  delivery have equivalent sections, actions, code examples, and links, with
  prose translated rather than command output.
- Historical posts whose Chinese files already contain English prose remain
  available in their existing form. They retain working lists, URLs, feeds,
  and language navigation; this delivery does not certify them as translated
  and does not expand into a bulk translation project.

The work is complete only when these checks pass locally and any check that
cannot run is reported explicitly as not verified.

## Implementation boundaries left to the builder

- Exact template and partial decomposition within the declared architecture.
- Exact SCSS file decomposition and component names within the shared token
  system.
- Choice of pinned browser automation runner supported by the Node toolchain
  and the accessibility-rule integration used for automated contrast checks.
- Final English and Chinese wording, provided it follows the information
  architecture and content fidelity rules.
- Precise spacing, typography scale, and responsive breakpoints after browser
  review at the required viewports.
- Whether existing architecture diagrams are retained, based on their
  accuracy and legibility.
