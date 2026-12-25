"""Offline integrity checks for the mirrored Hugo content trees."""

from collections import Counter
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
LANGUAGES = ("en", "zh-cn")
HOMEPAGE_DATA_KEYS = ("hero", "capabilities", "workflow", "operations", "paths", "recent")
LEGACY_TROUBLESHOOTING_TARGET = "../troubleshooting/index.md"
INLINE_LINK = re.compile(r"\[[^\]]+\]\(\s*<?([^\s>)]+)")
REFERENCE_LINK = re.compile(r"^\s{0,3}\[[^\]]+\]:\s*<?([^\s>]+)")
MAIN_MENU_WEIGHT = re.compile(
    r"^menu:\s*\{\s*main:\s*\{\s*weight:\s*(\d+)\s*\}\s*\}\s*$",
    re.MULTILINE,
)


def top_level_yaml_keys(path):
    return [
        match.group(1)
        for line in path.read_text(encoding="utf-8").splitlines()
        if (match := re.match(r"^([a-z][a-z0-9_]*):\s*$", line))
    ]


def body_lines(path):
    """Return Markdown body lines without their YAML front matter."""
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return lines
    for index, line in enumerate(lines[1:], start=1):
        if line.strip() in {"---", "..."}:
            return lines[index + 1 :]
    return lines


def content_paths(language):
    root = CONTENT / language
    return {
        path.relative_to(root).as_posix()
        for path in root.rglob("*")
        if path.is_file()
    }


def main_menu_weight(language, relative_path):
    text = (CONTENT / language / relative_path).read_text(encoding="utf-8")
    match = MAIN_MENU_WEIGHT.search(text)
    if match is None:
        return None
    return int(match.group(1))


class ContentIntegrityTests(unittest.TestCase):
    def test_language_content_path_sets_are_identical(self):
        english_paths = content_paths("en")
        chinese_paths = content_paths("zh-cn")
        self.assertEqual(
            sorted(english_paths - chinese_paths),
            [],
            "content paths missing from zh-cn",
        )
        self.assertEqual(
            sorted(chinese_paths - english_paths),
            [],
            "content paths missing from en",
        )

    def test_no_markdown_link_uses_the_legacy_troubleshooting_target(self):
        offenders = []
        for path in CONTENT.rglob("*.md"):
            for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                targets = [match.group(1) for match in INLINE_LINK.finditer(line)]
                reference = REFERENCE_LINK.match(line)
                if reference:
                    targets.append(reference.group(1))
                if LEGACY_TROUBLESHOOTING_TARGET in targets:
                    offenders.append(f"{path.relative_to(ROOT)}:{lineno}")
        self.assertEqual(offenders, [], "legacy troubleshooting link targets remain")

    def test_documentation_bodies_have_no_h1_headings(self):
        offenders = []
        for language in LANGUAGES:
            for path in (CONTENT / language / "docs").rglob("*.md"):
                fence = None
                for lineno, line in enumerate(body_lines(path), 1):
                    fence_match = re.match(r"^\s{0,3}(`{3,}|~{3,})", line)
                    if fence_match:
                        marker = fence_match.group(1)
                        if fence is None:
                            fence = (marker[0], len(marker))
                        elif marker[0] == fence[0] and len(marker) >= fence[1]:
                            fence = None
                        continue
                    if fence is None and re.match(r"^#\s+", line):
                        offenders.append(f"{path.relative_to(ROOT)}:{lineno}: {line}")
        self.assertEqual(offenders, [], "body-level H1 headings remain")

    def test_docs_has_a_lower_main_menu_weight_than_about(self):
        for language in LANGUAGES:
            with self.subTest(language=language):
                docs_weight = main_menu_weight(language, "docs/_index.md")
                about_weight = main_menu_weight(language, "about/index.md")
                self.assertEqual(docs_weight, 10)
                self.assertEqual(about_weight, 20)
                self.assertLess(docs_weight, about_weight)

    def test_chinese_about_has_no_duplicate_paragraph(self):
        path = CONTENT / "zh-cn" / "about" / "index.md"
        blocks = re.split(r"\n\s*\n", "\n".join(body_lines(path)))
        paragraphs = []
        for block in blocks:
            normalized = re.sub(r"\s+", " ", block.strip())
            if normalized and not normalized.startswith(("{{%", "{{<", "{.")):
                paragraphs.append(normalized)
        duplicates = sorted(
            paragraph for paragraph, count in Counter(paragraphs).items() if count > 1
        )
        self.assertEqual(duplicates, [], "duplicate Chinese About prose remains")

    def test_homepage_data_files_expose_the_shared_section_contract(self):
        for language in LANGUAGES:
            with self.subTest(language=language):
                path = ROOT / "data" / "homepage" / f"{language}.yaml"
                self.assertTrue(path.is_file(), f"missing {path.relative_to(ROOT)}")
                self.assertEqual(top_level_yaml_keys(path), list(HOMEPAGE_DATA_KEYS))

    def test_homepage_markdown_has_no_docsy_blocks(self):
        for language in LANGUAGES:
            with self.subTest(language=language):
                homepage = (CONTENT / language / "_index.md").read_text(encoding="utf-8")
                self.assertNotRegex(homepage, r"\{\{[<%]\s*blocks/")

    def test_hugo_has_cjk_support_and_the_production_base_url(self):
        config = (ROOT / "hugo.yaml").read_text(encoding="utf-8")
        for setting in ('baseURL: "https://www.drycc.cc/"', "hasCJKLanguage: true"):
            with self.subTest(setting=setting):
                self.assertIn(setting, config)


if __name__ == "__main__":
    unittest.main()
