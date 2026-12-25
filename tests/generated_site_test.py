"""Checks for generated HTML and the reusable standard-library HTML parser."""

import html
import pathlib
import re
import unittest
import urllib.parse

from tests.support.html_site import parse_html

ROOT = pathlib.Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
HOME_SECTIONS = ("hero", "capabilities", "workflow", "operations", "paths", "recent")
HOME_COMMANDS = (
    "git clone https://github.com/drycc/samples.git",
    "cd samples/buildpacks/python",
    "drycc create proper-barbecue",
    "git push drycc main",
    "drycc domains add proper-barbecue.example.com --ptype=web -a proper-barbecue",
    "curl --cacert drycc-ca.crt https://proper-barbecue.example.com",
    "drycc scale web=2 -a proper-barbecue",
)
HOME_CAPABILITY_PATHS = (
    "/docs/applications/using-buildpacks/",
    "/docs/applications/using-dockerfiles/",
    "/docs/applications/using-container-images/",
    "/docs/applications/managing-app-processes/",
    "/docs/applications/managing-app-lifecycle/",
    "/docs/applications/managing-app-configuration/",
    "/docs/applications/domains-and-routing/",
    "/docs/applications/ssl-certificates/",
    "/docs/applications/managing-app-gateway/",
    "/docs/applications/managing-app-metrics/",
    "/docs/applications/managing-app-processes/",
    "/docs/applications/managing-resource-limits/",
    "/docs/applications/managing-app-volumes/",
    "/docs/applications/managing-app-resources/",
)
HOME_WORKFLOW_PATHS = (
    "/docs/understanding-workflow/concepts/",
    "/docs/understanding-workflow/architecture/",
    "/docs/understanding-workflow/components/",
    "/docs/applications/deploying-apps/",
)
HOME_OPERATION_PATHS = (
    "/docs/managing-workflow/platform-monitoring/",
    "/docs/applications/ssl-certificates/",
    "/docs/applications/domains-and-routing/",
    "/docs/applications/managing-app-volumes/",
    "/docs/managing-workflow/upgrading-workflow/",
    "/docs/troubleshooting/",
)
HOME_DOCUMENTATION_PATHS = (
    "/docs/quickstart/",
    "/docs/quickstart/install-workflow/",
    "/docs/understanding-workflow/architecture/",
    "/docs/users/cli/",
    "/docs/reference-guide/controller-api-v2-3/",
    "/docs/managing-workflow/production-deployments/",
)
HOME_RECENT_PATHS = (
    "/blog/2025/04/15/drycc-workflow-v1.8.1/",
    "/blog/2024/09/14/drycc-workflow-v1.7.12/",
    "/blog/2024/07/19/drycc-workflow-v1.7.11/",
)


class HTMLSiteParserTests(unittest.TestCase):
    def test_parser_collects_html_elements_and_attributes(self):
        document = parse_html(
            """<!doctype html>
<html lang="en" data-theme="dark">
  <body>
    <header id="site-header">
      <nav aria-label="Main"><a id="docs" href="/docs/" data-kind="docs">Docs</a></nav>
    </header>
    <main id="content">
      <form role="search"><img src="/images/logo.svg" alt="Drycc"></form>
      <script src="/js/site.js" defer></script>
    </main>
  </body>
</html>"""
        )

        self.assertEqual(
            [link.attributes for link in document.links],
            [{"id": "docs", "href": "/docs/", "data-kind": "docs"}],
        )
        self.assertEqual(document.ids, ["site-header", "docs", "content"])
        self.assertEqual(
            [element.tag for element in document.landmarks],
            ["header", "nav", "main", "form"],
        )
        self.assertEqual(
            [script.get("src") for script in document.scripts], ["/js/site.js"]
        )
        self.assertEqual(
            [(image.get("src"), image.get("alt")) for image in document.images],
            [("/images/logo.svg", "Drycc")],
        )
        self.assertEqual(
            document.with_attribute("data-theme", "dark")[0].get("lang"), "en"
        )
        self.assertEqual(document.with_attribute("defer"), document.scripts)


def read_generated_page(relative_path):
    path = PUBLIC / relative_path
    if not path.is_file():
        raise AssertionError(
            f"{path.relative_to(ROOT)} is missing; run npm run build:test first"
        )
    source = path.read_text(encoding="utf-8")
    return source, parse_html(source)


def elements_matching(document, tag, **attributes):
    return [
        element
        for element in document.elements
        if element.tag == tag
        and all(element.get(name) == value for name, value in attributes.items())
    ]


def title_text(source):
    match = re.search(r"<title>(.*?)</title>", source, flags=re.DOTALL)
    if match is None:
        raise AssertionError("generated document has no title element")
    return html.unescape(re.sub(r"<[^>]+>", "", match.group(1))).strip()


def localized_path(language, path):
    if language == "zh-cn" and path.startswith("/"):
        return "/zh-cn" + path
    return path


def generated_main(relative_path):
    source, _ = read_generated_page(relative_path)
    match = re.search(r"<main\b[^>]*>.*?</main>", source, flags=re.DOTALL)
    if match is None:
        raise AssertionError(f"{relative_path} has no main element")
    return match.group(0)


def home_section(main_source, name):
    match = re.search(
        rf'<section\b(?=[^>]*\bid=(?:"home-{re.escape(name)}"|home-{re.escape(name)}))[^>]*>.*?</section>',
        main_source,
        flags=re.DOTALL,
    )
    if match is None:
        raise AssertionError(f"homepage has no {name} section")
    return match.group(0)


def visible_text(source):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", source)).split())


def home_commands(source):
    commands = re.findall(
        r"<code\b(?=[^>]*\bdata-home-command(?:\s|>))[^>]*>(.*?)</code>",
        source,
        flags=re.DOTALL,
    )
    return [html.unescape(re.sub(r"<[^>]+>", "", command)).strip() for command in commands]


def attributed_hrefs(source, attribute):
    document = parse_html(source)
    return [
        element.get("href")
        for element in document.with_attribute(attribute)
        if element.tag == "a"
    ]


def generated_target(page_path, href):
    """Map an internal generated URL to its expected file in public/."""
    destination = urllib.parse.urlsplit(href)
    if destination.scheme or destination.netloc or not destination.path:
        return None
    path = urllib.parse.unquote(destination.path)
    if path.startswith("/"):
        target = PUBLIC / path.lstrip("/")
    else:
        target = page_path.parent / path
    target = pathlib.Path(target)
    if target.is_dir() or path.endswith("/"):
        return target / "index.html"
    if target.suffix:
        return target
    html_target = target / "index.html"
    return html_target if html_target.is_file() else target


class GeneratedSiteTests(unittest.TestCase):
    def test_generated_home_pages_have_language_and_main_landmark(self):
        for relative_path, language in (("index.html", "en"), ("zh-cn/index.html", "zh-cn")):
            with self.subTest(language=language):
                _, document = read_generated_page(relative_path)
                html_elements = elements_matching(document, "html")
                self.assertEqual(len(html_elements), 1)
                self.assertEqual(html_elements[0].get("lang"), language)
                self.assertTrue(
                    any(element.tag == "main" for element in document.landmarks),
                    "generated homepage has no main landmark",
                )

    def test_regular_pages_have_localized_metadata_and_language_alternates(self):
        cases = (
            {
                "path": "docs/quickstart/deploy-an-app/index.html",
                "language": "en",
                "title": "Deploy Your First App | Drycc",
                "description": "Deploy an application using the Drycc CLI.",
                "canonical": "http://127.0.0.1:1313/docs/quickstart/deploy-an-app/",
                "en": "http://127.0.0.1:1313/docs/quickstart/deploy-an-app/",
                "zh-cn": "http://127.0.0.1:1313/zh-cn/docs/quickstart/deploy-an-app/",
            },
            {
                "path": "zh-cn/docs/quickstart/deploy-an-app/index.html",
                "language": "zh-cn",
                "title": "部署您的第一个应用 | Drycc",
                "description": "使用 drycc cli 部署应用程序。",
                "canonical": "http://127.0.0.1:1313/zh-cn/docs/quickstart/deploy-an-app/",
                "en": "http://127.0.0.1:1313/docs/quickstart/deploy-an-app/",
                "zh-cn": "http://127.0.0.1:1313/zh-cn/docs/quickstart/deploy-an-app/",
            },
        )
        for case in cases:
            with self.subTest(language=case["language"]):
                source, document = read_generated_page(case["path"])
                root = elements_matching(document, "html")[0]
                self.assertEqual(root.get("lang"), case["language"])
                self.assertIn(root.get("data-theme"), {"light", "dark"})
                self.assertEqual(title_text(source), case["title"])
                descriptions = elements_matching(document, "meta", name="description")
                self.assertEqual(
                    [element.get("content") for element in descriptions],
                    [case["description"]],
                )
                canonical = elements_matching(document, "link", rel="canonical")
                self.assertEqual(
                    [element.get("href") for element in canonical], [case["canonical"]]
                )
                open_graph_urls = elements_matching(document, "meta", property="og:url")
                self.assertEqual(
                    [element.get("content") for element in open_graph_urls],
                    [case["canonical"]],
                )
                for language in ("en", "zh-cn"):
                    alternate = elements_matching(
                        document, "link", rel="alternate", hreflang=language
                    )
                    self.assertEqual(
                        [element.get("href") for element in alternate], [case[language]]
                    )

    def test_shared_shell_uses_semantic_landmarks_and_native_disclosures(self):
        cases = (
            ("index.html", "Toggle color theme"),
            ("zh-cn/index.html", "切换颜色主题"),
            ("docs/index.html", "Toggle color theme"),
            ("zh-cn/docs/index.html", "切换颜色主题"),
        )
        for relative_path, theme_label in cases:
            with self.subTest(path=relative_path):
                source, document = read_generated_page(relative_path)
                for tag in ("header", "nav", "main", "footer"):
                    self.assertTrue(
                        elements_matching(document, tag), f"missing {tag} landmark"
                    )
                self.assertTrue(elements_matching(document, "details"))
                self.assertTrue(elements_matching(document, "summary"))
                theme_buttons = document.with_attribute("data-theme-toggle")
                self.assertEqual(len(theme_buttons), 1)
                self.assertEqual(theme_buttons[0].tag, "button")
                self.assertEqual(theme_buttons[0].get("type"), "button")
                self.assertEqual(theme_buttons[0].get("aria-label"), theme_label)
                self.assertIn("drycc-theme", source)
                self.assertIn("prefers-color-scheme", source)
                stylesheet = re.search(r"\brel=(?:\"stylesheet\"|'stylesheet'|stylesheet)\b", source)
                self.assertIsNotNone(stylesheet)
                self.assertLess(source.find("drycc-theme"), stylesheet.start())

    def test_footer_legal_links_are_localized_and_preserve_destinations(self):
        terms_url = "https://legal.doopai.com/#/cloud-services-terms"
        cookies_url = "https://legal.doopai.com/#/doopai-cookie-policy"
        cases = (
            (
                "index.html",
                "Drycc Authors | Terms of Service | Cookies | All rights reserved.",
            ),
            (
                "zh-cn/index.html",
                "Drycc 作者 | 服务条款 | Cookie 政策 | 保留所有权利。",
            ),
        )
        for relative_path, expected_legal_text in cases:
            with self.subTest(path=relative_path):
                source, _ = read_generated_page(relative_path)
                legal = re.search(
                    r'<div class=(?:"site-footer__legal"|site-footer__legal)>(.*?)</div>',
                    source,
                    flags=re.DOTALL,
                )
                self.assertIsNotNone(legal, "generated page has no legal footer")
                legal_text = " ".join(
                    html.unescape(re.sub(r"<[^>]+>", " ", legal.group(1))).split()
                )
                self.assertTrue(
                    legal_text.endswith(expected_legal_text),
                    f"unexpected legal footer text: {legal_text}",
                )
                legal_links = parse_html(legal.group(1)).links
                self.assertEqual(
                    [link.get("href") for link in legal_links],
                    [terms_url, cookies_url],
                )

    def test_generated_pages_use_only_existing_local_runtime_assets(self):
        missing = []
        external = []
        forbidden = []
        placeholders = []
        pages = sorted(PUBLIC.rglob("*.html"))
        self.assertTrue(pages, "no generated HTML; run npm run build:test first")
        for path in pages:
            source = path.read_text(encoding="utf-8")
            relative_path = path.relative_to(PUBLIC).as_posix()
            if "[i18n]" in source:
                placeholders.append(relative_path)
            document = parse_html(source)
            resources = []
            resources.extend((element, "src") for element in document.scripts if element.get("src"))
            resources.extend(
                (element, attribute)
                for element in document.elements
                if element.tag in {"img", "iframe", "audio", "video"}
                for attribute in ("src", "poster")
                if element.get(attribute)
            )
            resources.extend(
                (element, "src")
                for element in document.elements
                if element.tag == "source" and element.get("src")
            )
            resources.extend(
                (element, "href")
                for element in document.elements
                if element.tag == "link"
                and set((element.get("rel") or "").split()).intersection(
                    {"stylesheet", "preload", "modulepreload", "preconnect", "icon"}
                )
                and element.get("href")
            )
            for element, attribute in resources:
                url = element.get(attribute)
                parsed = urllib.parse.urlsplit(url)
                if parsed.scheme in {"http", "https"} or parsed.netloc:
                    external.append(f"{relative_path}: {url}")
                    continue
                if parsed.scheme:
                    continue
                target = generated_target(path, url)
                if target is not None and not target.is_file():
                    missing.append(f"{relative_path}: {url}")
                if re.search(r"docsy|bootstrap|jquery|lunr", url, flags=re.IGNORECASE):
                    forbidden.append(f"{relative_path}: {url}")
        self.assertFalse(external, "external runtime assets:\n" + "\n".join(external[:20]))
        self.assertFalse(forbidden, "legacy runtime assets:\n" + "\n".join(forbidden[:20]))
        self.assertFalse(missing, "missing local assets:\n" + "\n".join(missing[:20]))
        self.assertFalse(placeholders, "missing translations: " + ", ".join(placeholders[:20]))
        for relative_path in ("index.html", "docs/index.html", "zh-cn/docs/index.html"):
            _, document = read_generated_page(relative_path)
            self.assertTrue(
                elements_matching(document, "link", rel="stylesheet"),
                f"{relative_path} has no local stylesheet",
            )
            self.assertTrue(
                any(
                    "/js/site" in (script.get("src") or "")
                    for script in document.scripts
                ),
                f"{relative_path} does not load the project site script",
            )

    def test_project_shell_and_ordinary_pages_have_no_docsy_markup(self):
        ordinary_pages = (
            "docs/index.html",
            "docs/quickstart/deploy-an-app/index.html",
            "blog/index.html",
            "blog/2018/10/06/welcome-to-drycc/index.html",
            "zh-cn/docs/index.html",
            "zh-cn/docs/quickstart/deploy-an-app/index.html",
        )
        for relative_path in ordinary_pages:
            with self.subTest(path=relative_path):
                _, document = read_generated_page(relative_path)
                docsy_classes = sorted(
                    {
                        class_name
                        for element in document.elements
                        for class_name in (element.get("class") or "").split()
                        if class_name.startswith("td-")
                    }
                )
                self.assertFalse(docsy_classes)
        for relative_path in ("index.html", "about/index.html", "zh-cn/index.html"):
            with self.subTest(shared_shell=relative_path):
                _, document = read_generated_page(relative_path)
                for element in document.elements:
                    if element.tag in {"header", "footer"}:
                        self.assertNotIn("td-", element.get("class") or "")

    def test_heading_anchors_are_accessible_and_localized(self):
        cases = (
            (
                "docs/quickstart/deploy-an-app/index.html",
                "Link to this heading",
                "#determine-your-platform-domain-and-hostname-values",
            ),
            (
                "zh-cn/docs/quickstart/deploy-an-app/index.html",
                "链接到此标题",
                "#确定平台域名和主机名值",
            ),
        )
        for relative_path, label, first_fragment in cases:
            with self.subTest(path=relative_path):
                _, document = read_generated_page(relative_path)
                anchors = elements_matching(document, "a", **{"class": "site-heading-anchor"})
                headings = [
                    element
                    for element in document.elements
                    if element.tag == "h2" and element.get("id")
                ]
                self.assertEqual(len(anchors), len(headings))
                self.assertTrue(anchors)
                self.assertEqual(
                    urllib.parse.unquote(anchors[0].get("href")), first_fragment
                )
                for anchor in anchors:
                    self.assertEqual(anchor.get("aria-label"), label)

    def test_markdown_links_resolve_pages_sections_external_urls_and_fragments(self):
        cases = (
            (
                "docs/quickstart/deploy-an-app/index.html",
                "/docs/users/cli/#tls-certificate-verification",
                "/docs/users/ssh-keys/",
                "/docs/troubleshooting/",
            ),
            (
                "zh-cn/docs/quickstart/deploy-an-app/index.html",
                "/zh-cn/docs/users/cli/#tls-证书校验",
                "/zh-cn/docs/users/ssh-keys/",
                "/zh-cn/docs/troubleshooting/",
            ),
        )
        for relative_path, page_fragment, page, section in cases:
            with self.subTest(path=relative_path):
                _, document = read_generated_page(relative_path)
                links = [urllib.parse.unquote(link.get("href") or "") for link in document.links]
                self.assertIn(page_fragment, links)
                self.assertIn(page, links)
                self.assertIn(section, links)
                self.assertIn("https://github.com/drycc/samples", links)
        _, cli_document = read_generated_page("docs/users/cli/index.html")
        self.assertIn(
            "#tls-certificate-verification",
            [link.get("href") for link in cli_document.links],
        )
        for relative_path, resource in (
            (
                "docs/managing-workflow/production-deployments/index.html",
                "/docs/security/1d6a97d0.txt",
            ),
            (
                "zh-cn/docs/managing-workflow/production-deployments/index.html",
                "/zh-cn/docs/security/1d6a97d0.txt",
            ),
        ):
            with self.subTest(static_resource=relative_path):
                _, document = read_generated_page(relative_path)
                self.assertIn(resource, [link.get("href") for link in document.links])
                self.assertTrue((PUBLIC / resource.lstrip("/")).is_file())

    def test_generated_internal_links_resolve_to_published_files(self):
        unresolved = []
        for path in sorted(PUBLIC.rglob("*.html")):
            document = parse_html(path.read_text(encoding="utf-8"))
            for link in document.links:
                href = link.get("href") or ""
                parsed = urllib.parse.urlsplit(href)
                if parsed.scheme or parsed.netloc or not parsed.path:
                    continue
                target = generated_target(path, href)
                if target is None:
                    continue
                relative_path = path.relative_to(PUBLIC).as_posix()
                if urllib.parse.unquote(parsed.path).endswith(".md"):
                    unresolved.append(f"{relative_path}: raw Markdown target {href}")
                elif not target.is_file():
                    unresolved.append(f"{relative_path}: missing target {href}")
        self.assertFalse(
            unresolved,
            f"{len(unresolved)} unresolved internal links:\n" + "\n".join(unresolved[:30]),
        )

    def test_homepage_hero_has_an_accessible_documented_quickstart(self):
        prerequisite_paths = (
            "https://github.com/drycc/samples",
            "/docs/quickstart/deploy-an-app/",
            "/docs/managing-workflow/configuring-dns/",
            "/docs/users/cli/",
            "/docs/users/ssh-keys/",
        )
        action_paths = (
            "/docs/quickstart/",
            "/docs/",
            "https://github.com/drycc/workflow",
        )
        badge_paths = HOME_CAPABILITY_PATHS[:3] + (
            "/docs/applications/managing-app-gateway/",
        )
        for relative_path, language in (("index.html", "en"), ("zh-cn/index.html", "zh-cn")):
            with self.subTest(language=language):
                hero = home_section(generated_main(relative_path), "hero")
                document = parse_html(hero)
                terminals = document.with_attribute("data-home-terminal")
                self.assertEqual(len(terminals), 1)
                self.assertEqual(terminals[0].get("role"), "region")
                self.assertTrue(terminals[0].get("aria-label"))
                copy_buttons = document.with_attribute("data-home-copy")
                self.assertEqual(len(copy_buttons), 1)
                self.assertEqual(copy_buttons[0].tag, "button")
                self.assertEqual(copy_buttons[0].get("type"), "button")
                self.assertEqual(home_commands(hero), list(HOME_COMMANDS))
                self.assertIn("git push drycc main", home_commands(hero))
                self.assertIn("--ptype=web", home_commands(hero)[4])
                self.assertIn("--cacert drycc-ca.crt", home_commands(hero)[5])
                self.assertEqual(
                    attributed_hrefs(hero, "data-home-prerequisite"),
                    [localized_path(language, path) for path in prerequisite_paths],
                )
                self.assertEqual(
                    attributed_hrefs(hero, "data-home-action"),
                    [localized_path(language, path) for path in action_paths],
                )
                self.assertEqual(
                    attributed_hrefs(hero, "data-home-badge"),
                    [localized_path(language, path) for path in badge_paths],
                )
                text = visible_text(hero)
                if language == "en":
                    self.assertIn("running Drycc Workflow", text)
                    self.assertIn("installed CLI", text)
                    self.assertIn("wildcard DNS", text)
                    self.assertIn("platform gateway", text)
                    self.assertIn("does not install Workflow", text)
                else:
                    self.assertIn("正在运行的 Drycc Workflow", text)
                    self.assertIn("已安装 CLI", text)
                    self.assertIn("通配符 DNS", text)
                    self.assertIn("平台网关", text)
                    self.assertIn("不会安装 Workflow", text)
                for invented_output in (
                    "Creating application",
                    "Git remote drycc added",
                    "-----&gt;",
                    "Powered by Drycc",
                    "Scaling processes",
                    "done in 36s",
                    "NAME RELEASE STATE",
                ):
                    self.assertNotIn(invented_output, hero)

    def test_homepage_capabilities_link_to_guides_and_scope_optional_addons(self):
        for relative_path, language in (("index.html", "en"), ("zh-cn/index.html", "zh-cn")):
            with self.subTest(language=language):
                capabilities = home_section(generated_main(relative_path), "capabilities")
                document = parse_html(capabilities)
                self.assertEqual(
                    [element.get("data-capability-group") for element in document.with_attribute("data-capability-group")],
                    ["Build", "Run", "Connect", "Operate"],
                )
                self.assertEqual(
                    attributed_hrefs(capabilities, "data-home-capability-link"),
                    [localized_path(language, path) for path in HOME_CAPABILITY_PATHS],
                )
                text = visible_text(capabilities)
                self.assertIn("Crossplane", text)
                if language == "en":
                    for phrase in ("optional", "does not install", "separately"):
                        self.assertIn(phrase, text)
                else:
                    for phrase in ("可选", "不会安装", "单独"):
                        self.assertIn(phrase, text)

    def test_homepage_workflow_operations_and_documentation_paths(self):
        cases = (
            ("workflow", "data-home-workflow-link", HOME_WORKFLOW_PATHS),
            ("operations", "data-home-operation-link", HOME_OPERATION_PATHS),
            ("paths", "data-home-path-link", HOME_DOCUMENTATION_PATHS),
        )
        for relative_path, language in (("index.html", "en"), ("zh-cn/index.html", "zh-cn")):
            with self.subTest(language=language):
                main = generated_main(relative_path)
                workflow = home_section(main, "workflow")
                workflow_document = parse_html(workflow)
                self.assertEqual(len(workflow_document.with_attribute("data-home-workflow")), 1)
                self.assertEqual(workflow_document.with_attribute("data-home-workflow")[0].tag, "ol")
                self.assertEqual(
                    [element.get("data-workflow-stage") for element in workflow_document.with_attribute("data-workflow-stage")],
                    ["Source", "Build", "Release", "Run"],
                )
                for section, attribute, paths in cases:
                    with self.subTest(section=section):
                        fragment = home_section(main, section)
                        self.assertEqual(
                            attributed_hrefs(fragment, attribute),
                            [localized_path(language, path) for path in paths],
                        )

    def test_homepage_recent_posts_are_date_ordered_and_have_final_actions(self):
        for relative_path, language, heading in (
            ("index.html", "en", "Recent posts"),
            ("zh-cn/index.html", "zh-cn", "近期文章"),
        ):
            with self.subTest(language=language):
                recent = home_section(generated_main(relative_path), "recent")
                self.assertIn(heading, visible_text(recent))
                self.assertEqual(
                    attributed_hrefs(recent, "data-home-recent-post"),
                    [localized_path(language, path) for path in HOME_RECENT_PATHS],
                )
                self.assertEqual(
                    [element.get("datetime") for element in parse_html(recent).elements if element.tag == "time"],
                    ["2025-04-15", "2024-09-14", "2024-07-19"],
                )
                self.assertEqual(
                    attributed_hrefs(recent, "data-home-recent-link"),
                    [
                        localized_path(language, "/blog/releases/"),
                        "https://github.com/drycc/workflow/releases",
                    ],
                )
                self.assertEqual(
                    attributed_hrefs(recent, "data-home-cta-link"),
                    [
                        localized_path(language, path)
                        for path in (
                            "/docs/quickstart/",
                            "/community/",
                            "/docs/contribution-guidelines/overview/",
                        )
                    ],
                )
                self.assertNotRegex(visible_text(recent), r"(?i)\b(?:latest|newest)\s+(?:upstream\s+)?release\b")

    def test_homepage_languages_preserve_section_command_and_link_structure(self):
        mains = {
            language: generated_main(path)
            for path, language in (("index.html", "en"), ("zh-cn/index.html", "zh-cn"))
        }
        structures = {}
        links = {}
        for language, main in mains.items():
            document = parse_html(main)
            structures[language] = [
                element.get("data-home-section")
                for element in document.with_attribute("data-home-section")
            ]
            self.assertEqual(structures[language], list(HOME_SECTIONS))
            self.assertEqual(home_commands(main), list(HOME_COMMANDS))
            links[language] = [link.get("href") for link in document.links]
            for href in links[language]:
                if href.startswith("/"):
                    if language == "zh-cn":
                        self.assertTrue(href.startswith("/zh-cn/"), href)
                    else:
                        self.assertFalse(href.startswith("/zh-cn/"), href)
        self.assertEqual(structures["en"], structures["zh-cn"])
        self.assertEqual(home_commands(mains["en"]), home_commands(mains["zh-cn"]))
        normalized_chinese_links = [
            href.removeprefix("/zh-cn") if href.startswith("/zh-cn/") else href
            for href in links["zh-cn"]
        ]
        self.assertEqual(links["en"], normalized_chinese_links)

    def test_homepage_excludes_legacy_claims_cards_badges_and_diagrams(self):
        for relative_path in ("index.html", "zh-cn/index.html"):
            with self.subTest(path=relative_path):
                main = generated_main(relative_path)
                for forbidden in (
                    "leading database open source community",
                    "数据库开源社区",
                    "tawk",
                    "amd64",
                    "arm64",
                    "x86",
                    "multiarch",
                    "git_push_flow.png",
                ):
                    self.assertNotIn(forbidden, main.lower())
                docsy_classes = [
                    class_name
                    for element in parse_html(main).elements
                    for class_name in (element.get("class") or "").split()
                    if class_name.startswith("td-")
                ]
                self.assertEqual(docsy_classes, [])

    def test_homepage_styles_cover_responsive_layout_and_theme_surfaces(self):
        source, document = read_generated_page("index.html")
        stylesheets = elements_matching(document, "link", rel="stylesheet")
        self.assertTrue(stylesheets)
        css = "\n".join(
            (PUBLIC / element.get("href").lstrip("/")).read_text(encoding="utf-8")
            for element in stylesheets
        )
        for selector in (
            ".home-hero",
            ".home-terminal",
            ".home-capabilities",
            ".home-workflow",
            ".home-operations",
            ".home-paths",
            ".home-recent",
        ):
            self.assertIn(selector, css)
        self.assertIn("var(--color-brand)", css)
        self.assertIn("var(--color-surface)", css)
        self.assertRegex(css, r"@media\s*\(min-width:")
        self.assertIn("overflow-x:auto", css.replace(" ", ""))
        self.assertNotIn("@font-face", css)
        self.assertNotIn("Git_Push_Flow.png", source)

    def test_chroma_output_uses_classes_with_paired_theme_styles(self):
        _, document = read_generated_page("docs/quickstart/install-workflow/index.html")
        chroma = [
            element
            for element in document.elements
            if "chroma" in (element.get("class") or "").split()
        ]
        self.assertTrue(chroma, "highlighted code has no Chroma classes")
        inline_highlight_styles = [
            element.get("style")
            for element in document.elements
            if element.tag in {"pre", "span"}
            and "color:" in (element.get("style") or "")
        ]
        self.assertFalse(inline_highlight_styles)
        stylesheets = elements_matching(document, "link", rel="stylesheet")
        self.assertTrue(stylesheets)
        css = "\n".join(
            (PUBLIC / element.get("href").lstrip("/")).read_text(encoding="utf-8")
            for element in stylesheets
        )
        self.assertIn(".chroma", css)
        self.assertRegex(css, r"\[data-theme=(?:\"dark\"|'dark'|dark)\]")


if __name__ == "__main__":
    unittest.main()
