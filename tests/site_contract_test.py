"""Run the static site contract checks as part of the unit test suite."""
import json
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class SiteContractTests(unittest.TestCase):
    def test_source_disposition_counts(self):
        data = json.loads((ROOT / "build/source-disposition.json").read_text(encoding="utf-8"))
        self.assertEqual(data["expected_topic_count_per_language"], 82)
        for lang in ("en", "zh-cn"):
            entry = data["languages"][lang]
            self.assertEqual(entry["source_count"], 98)
            self.assertEqual(entry["topic_count"], 82)
            self.assertEqual(len(entry["topics"]), 82)
            self.assertEqual(len(entry["dispositions"]), 98)

    def test_baseline_manifest_and_diffs(self):
        result = subprocess.run(
            ["python3", "build/check_baseline.py"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            timeout=30,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_site_structure_and_generated_contracts(self):
        result = subprocess.run(
            ["python3", "build/check_site.py"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            timeout=60,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_links_and_fragments(self):
        result = subprocess.run(
            ["python3", "build/check_links.py"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            timeout=60,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
