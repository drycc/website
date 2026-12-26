"""Fixture tests for the tag release verification gate."""
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "verify-release.sh"


class ReleaseGateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.public = Path(self.temp.name) / "public"
        self.public.mkdir()
        (self.public / "CNAME").write_text("drycc.dev", encoding="utf-8")
        (self.public / "index.html").write_text("<html></html>", encoding="utf-8")
        (self.public / "zh-cn").mkdir()
        (self.public / "zh-cn" / "index.html").write_text("<html></html>", encoding="utf-8")
        (self.public / "topics").mkdir()
        (self.public / "topics" / "index.html").write_text("<html></html>", encoding="utf-8")
        (self.public / "topics" / "zh-cn").mkdir()
        (self.public / "topics" / "zh-cn" / "index.html").write_text(
            "<html></html>", encoding="utf-8"
        )
        (self.public / "pagefind").mkdir()
        (self.public / "pagefind" / "pagefind.js").write_text("// pagefind", encoding="utf-8")
        for rel in ("docs/security/1d6a97d0.txt", "zh-cn/docs/security/1d6a97d0.txt"):
            target = self.public / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / "static" / rel, target)

    def run_gate(self, *args):
        return subprocess.run(
            ["bash", str(SCRIPT), "--skip-tools", *args, str(self.public)],
            text=True,
            capture_output=True,
            timeout=30,
        )

    def test_complete_release_assets_pass(self):
        for asset in ("install.sh", "install-cli.sh", "uninstall.sh", "workflow-cli.txt"):
            (self.public / asset).write_text("asset", encoding="utf-8")
        result = self.run_gate("--release-assets")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_missing_required_release_asset_fails(self):
        (self.public / "install.sh").write_text("asset", encoding="utf-8")
        result = self.run_gate("--release-assets")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing required release asset", result.stderr)

    def test_wrong_cname_fails(self):
        (self.public / "CNAME").write_text("example.com", encoding="utf-8")
        result = self.run_gate()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("drycc.dev", result.stderr)

    def test_missing_security_resource_fails(self):
        (self.public / "docs/security/1d6a97d0.txt").unlink()
        result = self.run_gate()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("docs/security/1d6a97d0.txt", result.stderr)

    def test_changed_security_resource_fails(self):
        (self.public / "zh-cn/docs/security/1d6a97d0.txt").write_text("tampered", encoding="utf-8")
        result = self.run_gate()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("differs from its tracked source", result.stderr)


if __name__ == "__main__":
    unittest.main()
