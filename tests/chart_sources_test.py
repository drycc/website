"""Chart examples must use upstream OCI releases or the drycc Harbor project.

Runs offline against the tracked Markdown sources (both languages); the Hugo
``public/`` tree is a build artifact and is never edited by hand.
"""
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
LANGUAGES = ("en", "zh-cn")
GATEWAY = "docs/installing-workflow/gateway.md"
LEGACY_PROJECT = re.compile(r"oci://registry\.drycc\.cc/charts(?:-testing)?(?:\s|/|$)")


class ChartSourceTests(unittest.TestCase):
    def test_no_markdown_uses_the_ownerless_legacy_project(self):
        offenders = []
        for path in CONTENT.rglob("*.md"):
            for lineno, line in enumerate(path.read_text().splitlines(), start=1):
                if LEGACY_PROJECT.search(line):
                    offenders.append(f"{path.relative_to(ROOT)}:{lineno}")
        self.assertEqual(offenders, [], "legacy chart project references remain")

    def test_gateway_documents_the_upstream_cert_manager_chart(self):
        for lang in LANGUAGES:
            with self.subTest(language=lang):
                text = (CONTENT / lang / GATEWAY).read_text()
                self.assertIn(
                    "helm upgrade --install cert-manager oci://quay.io/jetstack/charts/cert-manager",
                    text,
                )
                self.assertIn("--version v1.22.0", text)
                self.assertIn("oci://m.drycc.cc/quay.io/jetstack/charts/cert-manager", text)

    def test_workflow_chart_examples_use_the_drycc_project(self):
        for lang in LANGUAGES:
            with self.subTest(language=lang):
                text = (CONTENT / lang / GATEWAY).read_text()
                self.assertIn(
                    "helm upgrade --install drycc oci://registry.drycc.cc/drycc/charts/workflow",
                    text,
                )

    def test_both_languages_stay_in_sync(self):
        self.assertTrue((CONTENT / "en" / GATEWAY).is_file())
        self.assertTrue((CONTENT / "zh-cn" / GATEWAY).is_file())


if __name__ == "__main__":
    unittest.main()
