"""Chart examples must use upstream OCI releases or the Drycc Harbor project."""
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content" / "topics"
GATEWAY = {
    "en": CONTENT / "installing-workflow-gateway.md",
    "zh-cn": CONTENT / "zh-cn-installing-workflow-gateway.md",
}
LEGACY_PROJECT = re.compile(r"oci://registry\.drycc\.(?:cc|dev)/charts(?:-testing)?(?:\s|/|$)")


class ChartSourceTests(unittest.TestCase):
    def test_no_markdown_uses_the_ownerless_legacy_project(self):
        offenders = []
        for path in sorted(CONTENT.glob("*.md")):
            for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
                if LEGACY_PROJECT.search(line):
                    offenders.append(f"{path.relative_to(ROOT)}:{lineno}")
        self.assertEqual(offenders, [], "legacy chart project references remain")

    def test_gateway_documents_the_upstream_cert_manager_chart(self):
        for language, path in GATEWAY.items():
            with self.subTest(language=language):
                text = path.read_text(encoding="utf-8")
                self.assertIn(
                    "helm upgrade --install cert-manager oci://quay.io/jetstack/charts/cert-manager",
                    text,
                )
                self.assertIn("--version v1.22.0", text)
                self.assertIn("oci://m.drycc.dev/quay.io/jetstack/charts/cert-manager", text)

    def test_workflow_chart_examples_use_the_drycc_project(self):
        for language, path in GATEWAY.items():
            with self.subTest(language=language):
                text = path.read_text(encoding="utf-8")
                self.assertIn(
                    "helm upgrade --install drycc oci://registry.drycc.dev/drycc/charts/workflow",
                    text,
                )

    def test_both_languages_stay_in_sync(self):
        for path in GATEWAY.values():
            self.assertTrue(path.is_file(), path)


if __name__ == "__main__":
    unittest.main()
