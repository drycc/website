"""Checks for generated HTML and the reusable standard-library HTML parser."""

import collections
import html
import pathlib
import re
import unittest
import urllib.parse
import xml.etree.ElementTree as ET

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
    parsed = urllib.parse.urlsplit(path)
    if language == "zh-cn" and not parsed.scheme and not parsed.netloc:
        if path.startswith("/"):
            return "/zh-cn" + path
        return "zh-cn/" + path
    return path


def generated_main(relative_path):
    source, _ = read_generated_page(relative_path)
    match = re.search(r"<main\b[^>]*>.*?</main>", source, flags=re.DOTALL)
    if match is None:
        raise AssertionError(f"{relative_path} has no main element")
    return match.group(0)


def generated_docs_article(relative_path):
    source, _ = read_generated_page(relative_path)
    match = re.search(
        r'<article\b(?=[^>]*\bdata-docs-article(?:\s|>))[^>]*>.*?</article>',
        source,
        flags=re.DOTALL,
    )
    if match is None:
        raise AssertionError(f"{relative_path} has no documentation article")
    return match.group(0)


def docs_nav_paths(document, parent, language="en"):
    location = f"desktop-{language}"
    return [
        element.get("data-docs-path")
        for element in document.with_attribute("data-docs-nav-item")
        if element.get("data-docs-nav-location") == location
        and element.get("data-docs-parent") == parent
    ]


def code_copy_containers(article_source):
    return list(
        re.finditer(
            r'<div\b(?=[^>]*\bdata-code-copy-container(?:\s|>))[^>]*>'
            r'(?P<toolbar>.*?)'
            r'(?P<pre><pre\b[^>]*><code\b[^>]*>.*?</code></pre>)'
            r'\s*</div>',
            article_source,
            flags=re.DOTALL,
        )
    )


def raw_element_text(source):
    return html.unescape(re.sub(r"<[^>]+>", "", source))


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
            ("index.html", "Dark: Toggle color theme"),
            ("zh-cn/index.html", "深色: 切换颜色主题"),
            ("docs/index.html", "Dark: Toggle color theme"),
            ("zh-cn/docs/index.html", "深色: 切换颜色主题"),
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


class LocalShortcodeTests(unittest.TestCase):
    def test_alerts_render_local_markup_for_all_tracked_argument_forms(self):
        cases = (
            (
                "docs/quickstart/deploy-an-app/index.html",
                ("info", "danger"),
                ("Note", "Note"),
                "/docs/users/ssh-keys/",
            ),
            (
                "zh-cn/docs/quickstart/deploy-an-app/index.html",
                ("info", "danger"),
                ("Note", "Note"),
                "/zh-cn/docs/users/ssh-keys/",
            ),
            (
                "docs/managing-workflow/postgres-major-upgrade/index.html",
                ("warning",),
                ("Downtime required",),
                None,
            ),
            (
                "zh-cn/docs/managing-workflow/postgres-major-upgrade/index.html",
                ("warning",),
                ("需要停机",),
                None,
            ),
            (
                "docs/troubleshooting/kubectl/index.html",
                ("primary",),
                ("Note",),
                None,
            ),
            (
                "zh-cn/docs/troubleshooting/kubectl/index.html",
                ("primary",),
                ("Note",),
                None,
            ),
        )
        for relative_path, colors, titles, required_link in cases:
            with self.subTest(path=relative_path):
                source, document = read_generated_page(relative_path)
                alerts = document.with_attribute("data-site-alert")
                self.assertEqual(
                    [element.get("data-site-alert") for element in alerts],
                    list(colors),
                )
                self.assertEqual(
                    [element.get("class") for element in alerts],
                    [f"site-alert site-alert--{color}" for color in colors],
                )
                self.assertTrue(all(element.get("role") == "note" for element in alerts))
                title_elements = document.with_attribute("data-site-alert-title")
                self.assertEqual(
                    [element.get("data-site-alert-title") for element in title_elements],
                    list(titles),
                )
                if required_link is not None:
                    self.assertIn(required_link, [link.get("href") for link in document.links])
                self.assertNotIn("{{%", source)
                self.assertNotIn("class=alert", source)
                self.assertNotIn("class=\"alert ", source)

    def test_pageinfo_renders_local_markup_in_both_languages(self):
        cases = (
            ("docs/index.html", "An Open, Unified, Lightweight"),
            ("zh-cn/docs/index.html", "一个开放、统一、轻量级"),
        )
        for relative_path, expected_text in cases:
            with self.subTest(path=relative_path):
                source, document = read_generated_page(relative_path)
                pageinfo = document.with_attribute("data-site-pageinfo")
                self.assertEqual(len(pageinfo), 1)
                self.assertEqual(pageinfo[0].get("data-site-pageinfo"), "primary")
                self.assertEqual(
                    pageinfo[0].get("class"), "site-pageinfo site-pageinfo--primary"
                )
                self.assertEqual(pageinfo[0].get("role"), "note")
                self.assertIn(expected_text, visible_text(generated_main(relative_path)))
                self.assertNotIn("pageinfo pageinfo-primary", source)
                self.assertNotIn("{{%", source)


class DocumentationSiteTests(unittest.TestCase):
    def test_docs_navigation_is_recursive_and_opens_only_the_active_branch(self):
        cases = (
            ("docs/quickstart/deploy-an-app/index.html", "en"),
            ("zh-cn/docs/quickstart/deploy-an-app/index.html", "zh-cn"),
        )
        for relative_path, language in cases:
            with self.subTest(language=language):
                _, document = read_generated_page(relative_path)
                navs = [
                    element
                    for element in document.with_attribute("data-docs-nav")
                    if element.get("data-docs-nav-location") == f"desktop-{language}"
                ]
                self.assertEqual(len(navs), 1)
                self.assertEqual(navs[0].tag, "nav")
                self.assertTrue(navs[0].get("aria-label"))
                branches = {
                    element.get("data-docs-nav-branch"): "open" in element.attributes
                    for element in document.with_attribute("data-docs-nav-branch")
                    if element.get("data-docs-nav-location") == f"desktop-{language}"
                }
                self.assertTrue(branches["docs/quickstart"])
                self.assertFalse(branches["docs/applications"])
                self.assertFalse(branches["docs/installing-workflow"])
                current = [
                    element
                    for element in document.with_attribute("data-docs-nav-link")
                    if element.get("data-docs-nav-location") == f"desktop-{language}"
                    and element.get("aria-current") == "page"
                ]
                self.assertEqual(len(current), 1)
                self.assertEqual(
                    current[0].get("data-docs-path"), "docs/quickstart/deploy-an-app"
                )
                mobile_navs = [
                    element
                    for element in document.with_attribute("data-docs-mobile-nav")
                    if element.tag == "details"
                ]
                self.assertEqual(len(mobile_navs), 1)

    def test_docs_disclosure_controls_do_not_nest_links(self):
        for relative_path in (
            "docs/quickstart/install-cli-tools/index.html",
            "zh-cn/docs/quickstart/install-cli-tools/index.html",
        ):
            with self.subTest(path=relative_path):
                source, document = read_generated_page(relative_path)
                branches = document.with_attribute("data-docs-nav-branch")
                self.assertTrue(branches)
                for summary in re.findall(
                    r"<summary\b[^>]*>(.*?)</summary>", source, flags=re.DOTALL
                ):
                    self.assertNotRegex(summary, r"<a\b")

    def test_docs_navigation_orders_ties_by_language_neutral_content_path(self):
        expected = {
            "docs": [
                "docs/quickstart",
                "docs/understanding-workflow",
                "docs/installing-workflow",
                "docs/users",
                "docs/applications",
                "docs/managing-workflow",
                "docs/troubleshooting",
                "docs/roadmap",
                "docs/contribution-guidelines",
                "docs/reference-guide",
            ],
            "docs/quickstart": [
                "docs/quickstart/overview",
                "docs/quickstart/install-workflow",
                "docs/quickstart/install-cli-tools",
                "docs/quickstart/deploy-an-app",
            ],
            "docs/installing-workflow": [
                "docs/installing-workflow/system-requirements",
                "docs/installing-workflow/gateway",
                "docs/installing-workflow/workflow",
                "docs/installing-workflow/configuring-object-storage",
                "docs/installing-workflow/configuring-postgres",
                "docs/installing-workflow/configuring-registry",
            ],
            "docs/applications": [
                "docs/applications/deploying-apps",
                "docs/applications/using-buildpacks",
                "docs/applications/using-dockerfiles",
                "docs/applications/using-container-images",
                "docs/applications/managing-app-processes",
                "docs/applications/managing-app-configuration",
                "docs/applications/managing-app-metrics",
                "docs/applications/managing-app-lifecycle",
                "docs/applications/managing-app-volumes",
                "docs/applications/managing-app-gateway",
                "docs/applications/managing-app-resources",
                "docs/applications/inter-app-communication",
                "docs/applications/managing-resource-limits",
                "docs/applications/domains-and-routing",
                "docs/applications/ssl-certificates",
                "docs/applications/using-dryccpath",
                "docs/applications/managing-app-metadata",
            ],
            "docs/managing-workflow": [
                "docs/managing-workflow/tuning-component-settings",
                "docs/managing-workflow/configuring-dns",
                "docs/managing-workflow/deploy-hooks",
                "docs/managing-workflow/platform-logging",
                "docs/managing-workflow/platform-monitoring",
                "docs/managing-workflow/production-deployments",
                "docs/managing-workflow/upgrading-workflow",
                "docs/managing-workflow/postgres-major-upgrade",
            ],
        }
        fixture_pages = {
            "docs": "docs/index.html",
            "docs/quickstart": "docs/quickstart/index.html",
            "docs/installing-workflow": "docs/installing-workflow/index.html",
            "docs/applications": "docs/applications/deploying-apps/index.html",
            "docs/managing-workflow": "docs/managing-workflow/production-deployments/index.html",
        }
        for language in ("en", "zh-cn"):
            for parent, expected_paths in expected.items():
                with self.subTest(language=language, parent=parent):
                    _, document = read_generated_page(
                        localized_path(language, fixture_pages[parent]).lstrip("/")
                    )
                    self.assertEqual(
                        docs_nav_paths(document, parent, language), expected_paths
                    )

    def test_docs_breadcrumbs_and_toc_are_localized_and_unique(self):
        cases = (
            (
                "docs/quickstart/deploy-an-app/index.html",
                "en",
                "On this page",
                "#login-to-workflow",
                "Login to Workflow",
                "Quick Start",
            ),
            (
                "zh-cn/docs/quickstart/deploy-an-app/index.html",
                "zh-cn",
                "本页目录",
                "#登录到-workflow",
                "登录到 Workflow",
                "快速开始",
            ),
        )
        for relative_path, language, label, fragment, heading, section in cases:
            with self.subTest(language=language):
                source, document = read_generated_page(relative_path)
                breadcrumbs = document.with_attribute("data-docs-breadcrumb")
                self.assertEqual(
                    [element.get("data-docs-path") for element in breadcrumbs],
                    ["docs", "docs/quickstart", "docs/quickstart/deploy-an-app"],
                )
                self.assertEqual(breadcrumbs[-1].get("aria-current"), "page")
                breadcrumb_nav = document.with_attribute("data-docs-breadcrumbs")
                self.assertEqual(len(breadcrumb_nav), 1)
                self.assertTrue(breadcrumb_nav[0].get("aria-label"))
                self.assertIn(section, visible_text(source))
                for location in ("mobile", "desktop"):
                    toc = document.with_attribute("data-docs-toc", location)
                    self.assertEqual(len(toc), 1)
                    self.assertEqual(
                        toc[0].tag, "details" if location == "mobile" else "aside"
                    )
                self.assertEqual(
                    len(document.with_attribute("data-docs-toc-tree")), 2
                )
                self.assertIn(label, visible_text(source))
                toc_trees = re.findall(
                    r'<div\b(?=[^>]*\bdata-docs-toc-tree(?:\s|>))[^>]*>(.*?)</div>',
                    source,
                    flags=re.DOTALL,
                )
                self.assertEqual(len(toc_trees), 2)
                for tree in toc_trees:
                    tree_document = parse_html(tree)
                    self.assertIn(
                        fragment,
                        [
                            urllib.parse.unquote(link.get("href") or "")
                            for link in tree_document.links
                        ],
                    )
                    self.assertIn(heading, visible_text(tree))
                main_ids = parse_html(generated_main(relative_path)).ids
                self.assertEqual(len(main_ids), len(set(main_ids)))

    def test_docs_section_cards_use_the_shared_navigation_order(self):
        expected = {
            "docs/quickstart/index.html": [
                "docs/quickstart/overview",
                "docs/quickstart/install-workflow",
                "docs/quickstart/install-cli-tools",
                "docs/quickstart/deploy-an-app",
            ],
            "docs/installing-workflow/index.html": [
                "docs/installing-workflow/system-requirements",
                "docs/installing-workflow/gateway",
                "docs/installing-workflow/workflow",
                "docs/installing-workflow/configuring-object-storage",
                "docs/installing-workflow/configuring-postgres",
                "docs/installing-workflow/configuring-registry",
            ],
        }
        for language in ("en", "zh-cn"):
            for relative_path, expected_paths in expected.items():
                with self.subTest(language=language, path=relative_path):
                    _, document = read_generated_page(
                        localized_path(language, relative_path).lstrip("/")
                    )
                    cards = document.with_attribute("data-docs-card-path")
                    self.assertEqual(
                        [element.get("data-docs-card-path") for element in cards],
                        expected_paths,
                    )
                    self.assertTrue(
                        all(element.tag == "a" and element.get("href") for element in cards)
                    )

    def test_docs_pager_stays_in_section_and_uses_navigation_order(self):
        cases = (
            (
                "docs/quickstart/deploy-an-app/index.html",
                "/docs/quickstart/install-cli-tools/",
                None,
            ),
            (
                "docs/applications/deploying-apps/index.html",
                None,
                "/docs/applications/using-buildpacks/",
            ),
            (
                "docs/applications/managing-app-configuration/index.html",
                "/docs/applications/managing-app-processes/",
                "/docs/applications/managing-app-metrics/",
            ),
            (
                "docs/reference-guide/controller-api-v2-3/index.html",
                "/docs/reference-guide/controller-api-v2-2/",
                None,
            ),
        )
        for language in ("en", "zh-cn"):
            for relative_path, previous, next_ in cases:
                with self.subTest(language=language, path=relative_path):
                    _, document = read_generated_page(
                        localized_path(language, relative_path).lstrip("/")
                    )
                    pager = document.with_attribute("data-docs-pager")
                    self.assertEqual(len(pager), 1)
                    self.assertTrue(pager[0].get("aria-label"))
                    for direction, expected in (("previous", previous), ("next", next_)):
                        links = document.with_attribute("data-docs-pager-link", direction)
                        if expected is None:
                            self.assertEqual(links, [])
                        else:
                            self.assertEqual(len(links), 1)
                            self.assertEqual(
                                links[0].get("href"), localized_path(language, expected)
                            )
                            self.assertEqual(
                                links[0].get("rel"),
                                "prev" if direction == "previous" else "next",
                            )

    def test_docs_meta_links_to_source_edit_issue_and_lastmod_without_feedback(self):
        for language in ("en", "zh-cn"):
            with self.subTest(language=language):
                relative_path = localized_path(
                    language, "docs/applications/managing-app-configuration/index.html"
                ).lstrip("/")
                source, document = read_generated_page(relative_path)
                content_path = (
                    f"content/{language}/docs/applications/managing-app-configuration.md"
                )
                expected = {
                    "data-doc-source": f"https://github.com/drycc/website/blob/main/{content_path}",
                    "data-doc-edit": f"https://github.com/drycc/website/edit/main/{content_path}",
                }
                for attribute, href in expected.items():
                    links = document.with_attribute(attribute)
                    self.assertEqual(len(links), 1)
                    self.assertEqual(links[0].tag, "a")
                    self.assertEqual(links[0].get("href"), href)
                issue = document.with_attribute("data-doc-issue")
                self.assertEqual(len(issue), 1)
                issue_url = urllib.parse.urlsplit(issue[0].get("href"))
                self.assertEqual(issue_url.scheme, "https")
                self.assertEqual(issue_url.netloc, "github.com")
                self.assertEqual(issue_url.path, "/drycc/website/issues/new")
                issue_query = urllib.parse.parse_qs(issue_url.query)
                self.assertIn(content_path, issue_query.get("body", [""])[0])
                lastmod = document.with_attribute("data-doc-lastmod")
                self.assertEqual(len(lastmod), 1)
                self.assertEqual(lastmod[0].tag, "a")
                self.assertRegex(
                    lastmod[0].get("href"),
                    r"^https://github\.com/drycc/website/commit/[0-9a-f]{40}$",
                )
                times = document.with_attribute("data-doc-lastmod-time")
                self.assertEqual(len(times), 1)
                self.assertEqual(times[0].tag, "time")
                self.assertRegex(times[0].get("datetime"), r"^\d{4}-\d{2}-\d{2}$")
                self.assertEqual(document.with_attribute("data-doc-feedback"), [])
                self.assertNotRegex(
                    source, r"(?i)google(?:tagmanager|analytics)|data-doc-feedback"
                )

    def test_docs_code_containers_cover_every_fenced_and_indented_block(self):
        cases = (
            (
                "docs/applications/managing-app-configuration/index.html",
                "Copy code",
                "$ drycc help config\nManage environment variables that define app config",
                "$ drycc config set FOO=1 BAR=baz && drycc config pull\n$ cat .env\nFOO=1",
            ),
            (
                "zh-cn/docs/applications/managing-app-configuration/index.html",
                "复制代码",
                "$ drycc help config\n管理定义应用配置的环境变量",
                "$ drycc config set FOO=1 BAR=baz && drycc config pull\n$ cat .env\nFOO=1",
            ),
        )
        for relative_path, copy_label, indented_text, preserved_text in cases:
            with self.subTest(path=relative_path):
                article = generated_docs_article(relative_path)
                containers = code_copy_containers(article)
                all_pre = re.findall(r"<pre\b", article)
                self.assertGreaterEqual(len(containers), 10)
                self.assertEqual(len(containers), len(all_pre))
                code_texts = []
                for container in containers:
                    fragment = container.group(0)
                    document = parse_html(fragment)
                    buttons = document.with_attribute("data-code-copy")
                    self.assertEqual(len(buttons), 1)
                    self.assertEqual(buttons[0].tag, "button")
                    self.assertEqual(buttons[0].get("type"), "button")
                    self.assertEqual(buttons[0].get("aria-label"), copy_label)
                    self.assertIn("hidden", buttons[0].attributes)
                    statuses = document.with_attribute("data-code-copy-status")
                    self.assertEqual(len(statuses), 1)
                    self.assertEqual(statuses[0].get("role"), "status")
                    self.assertEqual(statuses[0].get("aria-live"), "polite")
                    code_texts.append(raw_element_text(container.group("pre")))
                self.assertTrue(
                    any(text.startswith(indented_text) for text in code_texts),
                    "the four-space-indented CLI block was not preserved",
                )
                self.assertTrue(
                    any(preserved_text in text for text in code_texts),
                    "copy-container generation changed code text or prompt characters",
                )
                remainder = article
                for container in reversed(containers):
                    remainder = (
                        remainder[: container.start()] + remainder[container.end() :]
                    )
                self.assertNotIn("<pre", remainder)

    def test_docs_long_api_reference_has_copy_controls_on_every_code_block(self):
        article = generated_docs_article(
            "docs/reference-guide/controller-api-v2-3/index.html"
        )
        containers = code_copy_containers(article)
        self.assertGreaterEqual(len(containers), 100)
        self.assertEqual(len(containers), len(re.findall(r"<pre\b", article)))
        code_texts = [raw_element_text(match.group("pre")) for match in containers]
        self.assertTrue(
            any(
                text.startswith(
                    "POST /v2/auth/register/ HTTP/1.1\nHost: drycc.example.com"
                )
                for text in code_texts
            )
        )
        self.assertTrue(
            any('"username": "test"' in text for text in code_texts)
        )

    def test_docs_copy_script_has_accessible_progressive_behavior_hooks(self):
        _, document = read_generated_page(
            "docs/applications/managing-app-configuration/index.html"
        )
        scripts = [
            element.get("src")
            for element in document.scripts
            if "/js/docs" in (element.get("src") or "")
        ]
        self.assertEqual(len(scripts), 1)
        script_path = PUBLIC / urllib.parse.urlsplit(scripts[0]).path.lstrip("/")
        self.assertTrue(script_path.is_file())
        script = script_path.read_text(encoding="utf-8")
        for behavior_hook in (
            "data-code-copy-container",
            "pre > code",
            "data-code-copy-status",
            "data-copy-state",
            "clipboard",
            "writeText",
            "execCommand",
            "textContent",
            "addEventListener",
            "hidden",
        ):
            self.assertIn(behavior_hook, script)
        homepage_source, _ = read_generated_page("index.html")
        self.assertNotIn("/js/docs", homepage_source)

    def test_docs_styles_keep_prose_readable_and_wide_content_scrollable(self):
        _, document = read_generated_page("docs/index.html")
        stylesheets = elements_matching(document, "link", rel="stylesheet")
        self.assertTrue(stylesheets)
        css = "\n".join(
            (PUBLIC / element.get("href").lstrip("/")).read_text(encoding="utf-8")
            for element in stylesheets
        )
        compact_css = css.replace(" ", "")
        self.assertIn("--measure:75ch", compact_css)
        for selector in (
            ".docs-layout",
            ".docs-nav",
            ".docs-breadcrumbs",
            ".docs-toc",
            ".docs-section-cards",
            ".docs-pager",
            ".docs-meta",
            ".docs-code",
        ):
            self.assertIn(selector, css)
        self.assertRegex(css, r"\.docs-prose\{[^}]*max-width:var\(--measure\)")
        self.assertRegex(css, r"\.docs-code\s+pre\{[^}]*overflow:auto")
        self.assertRegex(css, r"\.docs-prose\s+table\{[^}]*overflow-x:auto")
        self.assertIn("@media(min-width:64rem)", compact_css)


class SecondarySiteTests(unittest.TestCase):
    def assert_shared_shell(self, document):
        self.assertTrue(elements_matching(document, "header", **{"class": "site-header"}))
        self.assertTrue(elements_matching(document, "nav"))
        self.assertTrue(elements_matching(document, "main"))
        self.assertTrue(elements_matching(document, "footer", **{"class": "site-footer"}))

    def test_secondary_about_pages_have_localized_semantic_sections(self):
        cases = (
            ("about/index.html", "About Drycc", "Mission", "Vision", "Core values"),
            ("zh-cn/about/index.html", "关于 Drycc", "使命", "愿景", "核心价值观"),
        )
        for relative_path, hero, mission, vision, values in cases:
            with self.subTest(path=relative_path):
                source, document = read_generated_page(relative_path)
                main = generated_main(relative_path)
                self.assert_shared_shell(document)
                self.assertEqual(
                    len(parse_html(main).with_attribute("data-about-hero")), 1
                )
                self.assertEqual(
                    [
                        element.get("data-about-section")
                        for element in parse_html(main).with_attribute("data-about-section")
                    ],
                    ["mission", "vision", "values"],
                )
                self.assertEqual(
                    len(parse_html(main).with_attribute("data-about-value")), 4
                )
                text = visible_text(main)
                for expected in (hero, mission, vision, values):
                    self.assertIn(expected, text)
                self.assertNotIn("blocks/", source)
                self.assertFalse(
                    [
                        class_name
                        for element in parse_html(main).elements
                        for class_name in (element.get("class") or "").split()
                        if class_name.startswith("td-")
                        or class_name in {"mt-5", "text-center"}
                    ]
                )

    def test_secondary_community_actions_use_configured_links_and_svg_icons(self):
        expected = (
            ("forum", "https://github.com/orgs/drycc/discussions"),
            ("video", "https://www.youtube.com/@drycc-community"),
            ("social", "https://www.reddit.com/r/drycc"),
            ("github", "https://github.com/drycc"),
            ("addons", "https://github.com/drycc-addons"),
            ("contribution", "/docs/contribution-guidelines/overview/"),
            ("issues", "https://github.com/drycc/workflow/issues"),
        )
        for relative_path, language in (
            ("community/index.html", "en"),
            ("zh-cn/community/index.html", "zh-cn"),
        ):
            with self.subTest(language=language):
                _, document = read_generated_page(relative_path)
                self.assert_shared_shell(document)
                actions = document.with_attribute("data-community-action")
                self.assertEqual(
                    [action.get("data-community-action") for action in actions],
                    [name for name, _ in expected],
                )
                self.assertEqual(
                    [action.get("href") for action in actions],
                    [localized_path(language, href) for _, href in expected],
                )
                self.assertTrue(all(action.tag == "a" for action in actions))
                self.assertEqual(
                    [
                        icon.get("data-icon")
                        for icon in document.with_attribute("data-icon")
                        if icon.tag == "svg"
                    ],
                    [name for name, _ in expected],
                )
                text = visible_text(generated_main(relative_path))
                if language == "en":
                    self.assertIn("Join the discussion", text)
                    self.assertIn("contribution guide", text)
                else:
                    self.assertIn("参与讨论", text)
                    self.assertIn("贡献指南", text)
                self.assertNotRegex(
                    generated_main(relative_path), r'class=(?:"[^"]*\bfa(?:b|r)?\b|\S*fa-)'
                )

    def test_secondary_configured_footer_actions_are_localized(self):
        for language, contribution, issues in (
            ("en", "Contribution guide", "Issue tracker"),
            ("zh-cn", "贡献指南", "问题跟踪"),
        ):
            with self.subTest(language=language):
                relative_path = localized_path(language, "community/index.html").lstrip("/")
                source, _ = read_generated_page(relative_path)
                footer = re.search(
                    r'<footer\b(?=[^>]*\bclass=(?:"site-footer"|site-footer))[^>]*>.*?</footer>',
                    source,
                    flags=re.DOTALL,
                )
                self.assertIsNotNone(footer)
                text = visible_text(footer.group(0))
                self.assertIn(contribution, text)
                self.assertIn(issues, text)
                self.assertIn(
                    localized_path(language, "/docs/contribution-guidelines/overview/"),
                    [link.get("href") for link in parse_html(footer.group(0)).links],
                )

    def test_secondary_blog_lists_have_localized_navigation_dates_and_descriptions(self):
        cases = (
            ("blog/index.html", "blog", ["v1.8.1", "v1.7.12", "v1.7.11"]),
            ("blog/news/index.html", "news", ["welcome-to-drycc"]),
            ("blog/releases/index.html", "releases", ["v1.8.1", "v1.7.12", "v1.7.11"]),
        )
        for language in ("en", "zh-cn"):
            for relative_path, section, expected_names in cases:
                with self.subTest(language=language, section=section):
                    localized = localized_path(language, relative_path).lstrip("/")
                    _, document = read_generated_page(localized)
                    self.assert_shared_shell(document)
                    cards = document.with_attribute("data-post-card")
                    self.assertEqual(
                        [card.get("data-post-name") for card in cards[:3]],
                        expected_names,
                    )
                    times = [element for element in document.elements if element.tag == "time"]
                    self.assertTrue(times)
                    self.assertEqual(
                        [element.get("datetime") for element in times[: len(expected_names)]],
                        ["2025-04-15", "2024-09-14", "2024-07-19"][: len(expected_names)]
                        if section != "news"
                        else ["2018-10-06"],
                    )
                    feed = document.with_attribute("data-feed-link")
                    self.assertEqual(len(feed), 1)
                    feed_path = relative_path.removesuffix("index.html") + "index.xml"
                    self.assertEqual(
                        feed[0].get("href"),
                        "/" + localized_path(language, feed_path),
                    )
                    text = visible_text(generated_main(localized))
                    self.assertIn("New Drycc Workflow Release v1.8.1" if section != "news" else "Drycc", text)
                    self.assertIn("Read more" if language == "en" else "阅读全文", text)
                    if section == "blog":
                        sections = document.with_attribute("data-blog-section-link")
                        self.assertEqual(
                            [element.get("data-blog-section-link") for element in sections],
                            ["news", "releases"],
                        )
                        self.assertEqual(
                            [element.get("href") for element in sections],
                            [
                                localized_path(language, "/blog/news/"),
                                localized_path(language, "/blog/releases/"),
                            ],
                        )

    def test_secondary_blog_posts_have_dates_descriptions_and_section_links(self):
        cases = (
            (
                "blog/2018/10/06/welcome-to-drycc/index.html",
                "news",
                "2018-10-06",
                "Welcome to Drycc",
            ),
            (
                "blog/2025/04/15/drycc-workflow-v1.8.1/index.html",
                "releases",
                "2025-04-15",
                "New Drycc Workflow Release v1.8.1",
            ),
        )
        for language in ("en", "zh-cn"):
            for relative_path, section, date, description in cases:
                with self.subTest(language=language, section=section):
                    if language == "zh-cn" and section == "news":
                        relative_path = relative_path.replace(
                            "welcome-to-drycc", "欢迎使用-drycc"
                        )
                        description = "Drycc Workflow 是一个开放、统一、轻量级、更简单的容器即服务 (CaaS)。"
                    localized = localized_path(language, relative_path).lstrip("/")
                    _, document = read_generated_page(localized)
                    self.assert_shared_shell(document)
                    posts = document.with_attribute("data-blog-post")
                    self.assertEqual(len(posts), 1)
                    self.assertEqual(posts[0].tag, "article")
                    times = [element for element in document.elements if element.tag == "time"]
                    self.assertEqual([time.get("datetime") for time in times], [date])
                    self.assertIn(description, visible_text(generated_main(localized)))
                    section_links = document.with_attribute("data-post-section")
                    self.assertEqual(len(section_links), 1)
                    self.assertEqual(
                        section_links[0].get("href"),
                        localized_path(language, f"/blog/{section}/"),
                    )
                    feed = document.with_attribute("data-feed-link")
                    self.assertEqual(
                        [element.get("href") for element in feed],
                        [localized_path(language, f"/blog/{section}/index.xml")],
                    )

    def test_secondary_blog_feeds_are_populated_and_localized(self):
        recent_links = [
            "/blog/2025/04/15/drycc-workflow-v1.8.1/",
            "/blog/2024/09/14/drycc-workflow-v1.7.12/",
            "/blog/2024/07/19/drycc-workflow-v1.7.11/",
        ]
        for language, blog_title, news_title, release_title in (
            ("en", "Blog", "News", "Release"),
            ("zh-cn", "博客", "新闻", "发布"),
        ):
            for section, title, expected_count in (
                ("blog", blog_title, 3),
                ("blog/news", news_title, 1),
                ("blog/releases", release_title, 3),
            ):
                with self.subTest(language=language, section=section):
                    feed_path = localized_path(language, f"{section}/index.xml")
                    feed_file = PUBLIC / feed_path
                    self.assertTrue(feed_file.is_file(), f"missing {feed_path}")
                    root = ET.fromstring(feed_file.read_text(encoding="utf-8"))
                    channel = root.find("channel")
                    self.assertIsNotNone(channel)
                    self.assertEqual(channel.findtext("title"), f"{title} | Drycc")
                    self.assertEqual(channel.findtext("language"), language)
                    self.assertTrue(channel.findtext("description"))
                    atom = channel.find("{http://www.w3.org/2005/Atom}link")
                    self.assertIsNotNone(atom)
                    self.assertEqual(
                        atom.get("href"),
                        f"http://127.0.0.1:1313/{feed_path}",
                    )
                    items = channel.findall("item")
                    self.assertGreaterEqual(len(items), expected_count)
                    if section == "blog/news":
                        self.assertEqual(len(items), 1)
                        expected_slug = (
                            "welcome-to-drycc" if language == "en" else "欢迎使用-drycc"
                        )
                        self.assertIn(
                            expected_slug,
                            urllib.parse.unquote(items[0].findtext("link")),
                        )
                    else:
                        self.assertEqual(
                            [item.findtext("link") for item in items[:3]],
                            [
                                "http://127.0.0.1:1313" + localized_path(language, link)
                                for link in recent_links
                            ],
                        )
                        self.assertEqual(
                            items[0].findtext("description"),
                            "New Drycc Workflow Release v1.8.1",
                        )
                    self.assertTrue(items[0].findtext("pubDate"))

    def test_secondary_search_and_404_pages_use_the_shared_localized_shell(self):
        for language in ("en", "zh-cn"):
            with self.subTest(language=language, page="search"):
                relative_path = localized_path(language, "search/index.html").lstrip("/")
                _, document = read_generated_page(relative_path)
                self.assert_shared_shell(document)
                forms = elements_matching(document, "form", role="search")
                self.assertEqual(len(forms), 1)
                inputs = elements_matching(document, "input", type="search")
                self.assertEqual(len(inputs), 1)
                self.assertEqual(inputs[0].get("name"), "q")
                self.assertTrue(inputs[0].get("id"))
                self.assertEqual(len(document.with_attribute("data-search-results")), 1)
                self.assertEqual(len(document.with_attribute("data-search-empty")), 1)
                fallback = document.with_attribute("data-search-fallback")
                self.assertEqual(
                    [element.get("href") for element in fallback],
                    [localized_path(language, "/docs/")],
                )
            with self.subTest(language=language, page="404"):
                relative_path = localized_path(language, "404.html")
                _, document = read_generated_page(relative_path)
                self.assert_shared_shell(document)
                self.assertEqual(len(document.with_attribute("data-error-page")), 1)
                actions = document.with_attribute("data-error-action")
                self.assertEqual(
                    [element.get("href") for element in actions],
                    [
                        localized_path(language, "/"),
                        localized_path(language, "/docs/"),
                        localized_path(language, "/search/"),
                    ],
                )
                text = visible_text(generated_main(relative_path))
                self.assertIn("Page not found" if language == "en" else "页面未找到", text)

    def test_secondary_404_social_titles_are_localized(self):
        cases = (
            ("en", "Page not found | Drycc"),
            ("zh-cn", "页面未找到 | Drycc"),
        )
        for language, expected_title in cases:
            with self.subTest(language=language):
                relative_path = localized_path(language, "404.html")
                _, document = read_generated_page(relative_path)
                for attributes in (
                    {"property": "og:title"},
                    {"name": "twitter:title"},
                ):
                    metadata = elements_matching(document, "meta", **attributes)
                    self.assertEqual(
                        [element.get("content") for element in metadata],
                        [expected_title],
                    )

    def test_secondary_empty_taxonomies_have_explicit_localized_states(self):
        for language in ("en", "zh-cn"):
            for taxonomy in ("tags", "categories"):
                with self.subTest(language=language, taxonomy=taxonomy):
                    relative_path = localized_path(language, f"{taxonomy}/index.html").lstrip("/")
                    _, document = read_generated_page(relative_path)
                    self.assert_shared_shell(document)
                    empty = document.with_attribute("data-taxonomy-empty")
                    self.assertEqual(len(empty), 1)
                    text = visible_text(generated_main(relative_path))
                    self.assertIn(
                        "No terms have been assigned"
                        if language == "en"
                        else "尚未分配任何词条",
                        text,
                    )
                    self.assertIn(
                        "Tags" if language == "en" and taxonomy == "tags"
                        else "Categories" if language == "en"
                        else "标签" if taxonomy == "tags"
                        else "分类",
                        text,
                    )


class SearchIndexingTests(unittest.TestCase):
    @staticmethod
    def excluded_paths():
        paths = set()
        for language in ("en", "zh-cn"):
            for path in (
                "search/index.html",
                "404.html",
                "tags/index.html",
                "categories/index.html",
                "-print/docs/reference-guide/index.html",
            ):
                paths.add(localized_path(language, path).lstrip("/"))
        return paths

    def test_search_exclusions_ignore_the_entire_main_region(self):
        for relative_path in sorted(self.excluded_paths()):
            with self.subTest(path=relative_path):
                read_generated_page(relative_path)
                main = parse_html(generated_main(relative_path))
                self.assertEqual(main.with_attribute("data-pagefind-body"), [])
                regions = elements_matching(main, "main")
                self.assertEqual(len(regions), 1)
                self.assertEqual(regions[0].get("data-pagefind-ignore"), "all")

    def test_search_indexable_pages_have_one_scoped_content_region(self):
        excluded = self.excluded_paths()
        violations = []
        checked = 0
        for path in sorted(PUBLIC.rglob("*.html")):
            relative_path = path.relative_to(PUBLIC).as_posix()
            if relative_path in excluded or "-print" in path.parts:
                continue
            _, document = read_generated_page(relative_path)
            if not elements_matching(document, "main"):
                continue
            checked += 1
            main = parse_html(generated_main(relative_path))
            regions = main.with_attribute("data-pagefind-body")
            if len(regions) != 1 or regions[0].tag not in {"main", "article"}:
                violations.append(f"{relative_path}: {len(regions)} indexable regions")
                continue
            if "docs" in path.parts and "data-docs-article" not in regions[0].attributes:
                violations.append(f"{relative_path}: documentation chrome is not excluded")
            for element in document.elements:
                classes = (element.get("class") or "").split()
                if {"site-header", "site-footer", "pagination"}.intersection(classes):
                    if element.get("data-pagefind-ignore") != "all":
                        violations.append(f"{relative_path}: repeated chrome is indexable")
        self.assertGreater(checked, 100)
        self.assertFalse(violations, "\n".join(violations[:30]))

    def test_search_page_uses_local_pagefind_assets_and_exposes_states(self):
        for language in ("en", "zh-cn"):
            with self.subTest(language=language):
                relative_path = localized_path(language, "search/index.html").lstrip("/")
                _, document = read_generated_page(relative_path)
                pages = document.with_attribute("data-search-page")
                self.assertEqual(len(pages), 1)
                bundle = pages[0].get("data-pagefind-bundle")
                self.assertEqual(bundle, "/pagefind/")
                self.assertFalse(urllib.parse.urlsplit(bundle).scheme)
                self.assertFalse(urllib.parse.urlsplit(bundle).netloc)
                scripts = [
                    element
                    for element in document.scripts
                    if "/js/search" in (element.get("src") or "")
                ]
                self.assertEqual(len(scripts), 1)
                script_url = urllib.parse.urlsplit(scripts[0].get("src"))
                self.assertFalse(script_url.scheme)
                self.assertFalse(script_url.netloc)
                self.assertTrue((PUBLIC / script_url.path.lstrip("/")).is_file())
                self.assertEqual(len(document.with_attribute("data-search-loading")), 1)
                self.assertEqual(len(document.with_attribute("data-search-error")), 1)
        self.assertTrue((PUBLIC / "pagefind" / "pagefind.js").is_file())


class DocumentationPrintTests(unittest.TestCase):
    def expected_print_paths(self):
        expected = set()
        for language in ("en", "zh-cn"):
            language_prefix = pathlib.Path() if language == "en" else pathlib.Path(language)
            docs_root = ROOT / "content" / language / "docs"
            for source in docs_root.rglob("_index.md"):
                section = source.parent.relative_to(docs_root)
                expected.add(
                    language_prefix / "-print" / "docs" / section / "index.html"
                )
        return expected

    def test_print_output_is_scoped_to_documentation_sections_only(self):
        actual = {
            path.relative_to(PUBLIC)
            for path in PUBLIC.rglob("index.html")
            if "-print" in path.parts
        }
        self.assertEqual(actual, self.expected_print_paths())
        for language in ("en", "zh-cn"):
            for section in ("blog", "blog/news", "blog/releases", "community"):
                path = pathlib.Path(localized_path(language, f"-print/{section}/index.html"))
                self.assertNotIn(path, actual)

    def test_print_section_links_are_localized_and_documentation_specific(self):
        for language in ("en", "zh-cn"):
            for section in ("docs", "docs/reference-guide"):
                with self.subTest(language=language, section=section):
                    relative_path = localized_path(
                        language, f"{section}/index.html"
                    ).lstrip("/")
                    _, document = read_generated_page(relative_path)
                    links = document.with_attribute("data-doc-print-link")
                    self.assertEqual(len(links), 1)
                    self.assertEqual(
                        links[0].get("href"),
                        localized_path(language, f"/-print/{section}/"),
                    )
                    self.assertIn(
                        "Print this section" if language == "en" else "打印本小节",
                        visible_text(generated_main(relative_path)),
                    )
            for page in ("docs/quickstart/deploy-an-app", "blog", "community"):
                with self.subTest(language=language, no_print=page):
                    relative_path = localized_path(language, f"{page}/index.html").lstrip("/")
                    _, document = read_generated_page(relative_path)
                    self.assertEqual(document.with_attribute("data-doc-print-link"), [])

    def test_print_compilation_preserves_navigation_order_and_namespaces_fragments(self):
        expected_pages = [
            "docs/reference-guide",
            "docs/reference-guide/creating-a-self-signed-ssl-certificate",
            "docs/reference-guide/terms",
            "docs/reference-guide/controller-api-v2-0",
            "docs/reference-guide/controller-api-v2-1",
            "docs/reference-guide/controller-api-v2-2",
            "docs/reference-guide/controller-api-v2-3",
        ]
        for language in ("en", "zh-cn"):
            with self.subTest(language=language):
                relative_path = localized_path(
                    language, "-print/docs/reference-guide/index.html"
                ).lstrip("/")
                _, document = read_generated_page(relative_path)
                self.assertEqual(
                    [
                        element.get("data-print-page-path")
                        for element in document.with_attribute("data-print-page-path")
                    ],
                    expected_pages,
                )
                authentication = "authentication" if language == "en" else "认证"
                for version in ("v2-0", "v2-1", "v2-2", "v2-3"):
                    self.assertIn(
                        f"print-docs-reference-guide-controller-api-{version}-{authentication}",
                        document.ids,
                    )
                self.assertIn("print-docs-reference-guide-terms-workspace", document.ids)
                self.assertIn(
                    "#print-docs-reference-guide-terms-workspace",
                    [
                        urllib.parse.unquote(link.get("href") or "")
                        for link in document.links
                    ],
                )

    def test_print_pages_have_unique_ids_no_controls_and_usable_links(self):
        print_paths = sorted(self.expected_print_paths())
        self.assertTrue(print_paths)
        for relative_path in print_paths:
            with self.subTest(path=relative_path.as_posix()):
                self.assertTrue((PUBLIC / relative_path).is_file())
                _, document = read_generated_page(relative_path.as_posix())
                counts = collections.Counter(document.ids)
                duplicates = sorted(identifier for identifier, count in counts.items() if count > 1)
                self.assertFalse(duplicates, f"duplicate IDs: {duplicates[:20]}")
                for tag in ("button", "input", "select", "textarea", "details", "summary", "nav"):
                    self.assertFalse(elements_matching(document, tag), f"unexpected {tag}")
                self.assertFalse(document.with_attribute("data-code-copy"))
                self.assertFalse(document.with_attribute("data-theme-toggle"))
                self.assertFalse(
                    [
                        element
                        for element in document.elements
                        if "site-heading-anchor" in (element.get("class") or "").split()
                    ]
                )
                ids = set(document.ids)
                for link in document.links:
                    href = link.get("href") or ""
                    if href.startswith("#"):
                        self.assertIn(urllib.parse.unquote(href[1:]), ids)
                    else:
                        parsed = urllib.parse.urlsplit(href)
                        self.assertIn(parsed.scheme, {"http", "https", "mailto"}, href)

    def test_print_styles_hide_controls_and_reveal_link_destinations(self):
        _, document = read_generated_page("docs/index.html")
        stylesheets = elements_matching(document, "link", rel="stylesheet")
        css = "\n".join(
            (PUBLIC / element.get("href").lstrip("/")).read_text(encoding="utf-8")
            for element in stylesheets
        )
        compact = css.replace(" ", "")
        self.assertIn("@mediaprint", compact)
        self.assertIn(".docs-print-main", css)
        self.assertIn("attr(href)", css)
        self.assertIn(".site-heading-anchor", css)
        self.assertIn(".docs-code__toolbar", css)
        self.assertIn("display:none", compact)


if __name__ == "__main__":
    unittest.main()
