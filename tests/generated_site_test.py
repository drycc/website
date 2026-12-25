"""Checks for generated HTML and the reusable standard-library HTML parser."""

import pathlib
import unittest

from tests.support.html_site import parse_html

ROOT = pathlib.Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"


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


class GeneratedSiteTests(unittest.TestCase):
    def test_generated_home_pages_have_language_and_main_landmark(self):
        for relative_path, language in (("index.html", "en"), ("zh-cn/index.html", "zh-cn")):
            with self.subTest(language=language):
                path = PUBLIC / relative_path
                self.assertTrue(
                    path.is_file(),
                    f"{path.relative_to(ROOT)} is missing; run npm run build:test first",
                )
                document = parse_html(path.read_text(encoding="utf-8"))
                html_elements = [element for element in document.elements if element.tag == "html"]
                self.assertEqual(len(html_elements), 1)
                self.assertEqual(html_elements[0].get("lang"), language)
                self.assertTrue(
                    any(element.tag == "main" for element in document.landmarks),
                    "generated homepage has no main landmark",
                )


if __name__ == "__main__":
    unittest.main()
