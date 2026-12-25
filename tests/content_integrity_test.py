"""Offline integrity checks for the mirrored Hugo content trees."""

from collections import Counter
import json
import pathlib
import re
import subprocess
import tempfile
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
        self.assertRegex(
            config,
            r"(?m)^baseURL:\s*['\"]https://www\.drycc\.cc/['\"]\s*$",
        )
        self.assertRegex(config, r"(?m)^hasCJKLanguage:\s*true\s*$")


class RemovalAndReleaseContractTests(unittest.TestCase):
    REQUIRED_RELEASE_ASSETS = (
        "install.sh",
        "install-cli.sh",
        "uninstall.sh",
        "workflow-cli.txt",
    )

    def test_docsy_and_legacy_theme_artifacts_are_removed(self):
        obsolete_paths = (
            "go.sum",
            "docsy.work",
            "docsy.work.sum",
            "config.yaml",
            "content/fileList.txt",
            "content/en/featured-background.svg",
            "content/zh-cn/featured-background.svg",
            "content/en/about/featured-background.svg",
            "content/zh-cn/about/featured-background.svg",
            "i18n/en/en.toml",
            "i18n/zh-cn/zh-cn.toml",
        )
        self.assertEqual(
            [path for path in obsolete_paths if (ROOT / path).exists()],
            [],
            "obsolete theme artifacts remain",
        )
        hugo_config = (ROOT / "hugo.yaml").read_text(encoding="utf-8")
        go_module = (ROOT / "go.mod").read_text(encoding="utf-8")
        for source in (hugo_config, go_module):
            self.assertNotRegex(source, r"(?i)docsy|fontawesome|fortawesome")
        for docsy_only_setting in (
            "offlineSearch",
            "taxonomyCloud",
            "prism_syntax_highlighting",
            "archived_version",
            "url_latest_version",
            "readingtime",
            "feedback",
        ):
            self.assertNotIn(docsy_only_setting, hugo_config)

    def test_only_project_owned_shortcodes_and_standard_i18n_remain(self):
        for relative_path in (
            "layouts/shortcodes/alert.html",
            "layouts/shortcodes/pageinfo.html",
            "i18n/en.toml",
            "i18n/zh-cn.toml",
        ):
            self.assertTrue((ROOT / relative_path).is_file(), relative_path)
        shortcodes = set()
        for path in CONTENT.rglob("*.md"):
            shortcodes.update(
                match.group(1).lstrip("/")
                for match in re.finditer(
                    r"\{\{[<%]\s*(/?[a-zA-Z0-9_/-]+)",
                    path.read_text(encoding="utf-8"),
                )
            )
        self.assertEqual(shortcodes, {"alert", "pageinfo"})
        for relative_path in ("package.json", "package-lock.json", "go.mod"):
            source = (ROOT / relative_path).read_text(encoding="utf-8")
            self.assertNotRegex(source, r"(?i)font[ -]?awesome|fortawesome")

    def test_locked_dependencies_and_hugo_version_are_reproducible(self):
        tracked = subprocess.run(
            ["git", "ls-files", "--error-unmatch", "package-lock.json"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(tracked.returncode, 0, tracked.stderr)
        package = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
        lock = json.loads((ROOT / "package-lock.json").read_text(encoding="utf-8"))
        self.assertEqual(lock["lockfileVersion"], 3)
        for section in ("dependencies", "devDependencies", "optionalDependencies"):
            self.assertEqual(
                lock["packages"][""].get(section, {}),
                package.get(section, {}),
                f"package-lock.json is out of sync for {section}",
            )
        declared = {
            name
            for section in ("dependencies", "devDependencies", "optionalDependencies")
            for name in package.get(section, {})
        }
        self.assertNotIn("hugo-extended", declared)
        self.assertNotIn("hugo-extended", lock["packages"])
        self.assertIn("pagefind", package.get("dependencies", {}))
        self.assertEqual(package.get("dependencies", {}).get("pagefind"), "1.6.0")
        self.assertIn('extended: true', (ROOT / "hugo.yaml").read_text(encoding="utf-8"))
        self.assertRegex(
            (ROOT / "hugo.yaml").read_text(encoding="utf-8"),
            r"(?m)^\s*min:\s*['\"]0\.151\.0['\"]\s*$",
        )
        for relative_path in ("Dockerfile", "netlify.toml"):
            self.assertIn("0.151.0", (ROOT / relative_path).read_text(encoding="utf-8"))

    def test_container_and_ci_files_never_install_packages_at_runtime(self):
        for relative_path in (
            "Dockerfile",
            "Makefile",
            "docker-compose.yaml",
            "netlify.toml",
            ".woodpecker/publish-docs.yml",
            ".woodpecker/verify.yml",
        ):
            self.assertTrue((ROOT / relative_path).is_file(), relative_path)
            source = (ROOT / relative_path).read_text(encoding="utf-8")
            with self.subTest(path=relative_path):
                self.assertNotIn("npm install", source)
                self.assertNotRegex(source, r"(?m)^\s*(?:RUN\s+)?npm\s+install(?:\s|$)")
        dockerfile = (ROOT / "Dockerfile").read_text(encoding="utf-8")
        self.assertIn("npm ci --omit=dev", dockerfile)
        self.assertIn("/opt/drycc/website", dockerfile)
        self.assertIn("safe.directory /src", dockerfile)
        self.assertNotRegex(dockerfile, r"safe\.directory\s+['\"]?\*")
        self.assertIn("AS test", dockerfile)
        production, test = dockerfile.split("AS test", 1)
        self.assertNotIn("playwright install", production.lower())
        self.assertIn("test ! -e node_modules/@playwright/test/package.json", production)
        self.assertIn("playwright install --with-deps chromium", test)
        self.assertIn("npm run build:production", production)

    def test_container_never_uses_bind_mounted_node_dependencies(self):
        makefile = (ROOT / "Makefile").read_text(encoding="utf-8")
        self.assertIn("-v /src/node_modules", makefile)
        compose = (ROOT / "docker-compose.yaml").read_text(encoding="utf-8")
        self.assertIn("- /src/node_modules", compose)
        verifier = (ROOT / "scripts" / "verify-release.sh").read_text(encoding="utf-8")
        self.assertIn('binary.startsWith("/src/")', verifier)

    def test_test_profile_disables_npm_update_network_checks(self):
        npmrc = ROOT / ".npmrc"
        self.assertTrue(npmrc.is_file(), ".npmrc is missing")
        self.assertIn("update-notifier=false", npmrc.read_text(encoding="utf-8"))

    def test_compose_can_mount_worktree_git_metadata_read_only(self):
        compose = (ROOT / "docker-compose.yaml").read_text(encoding="utf-8")
        self.assertIn("GIT_COMMON_DIR", compose)
        self.assertIn(":ro", compose)

    def populated_release_directory(self, directory):
        public = pathlib.Path(directory) / "public"
        for relative_path in (
            "docs/security/1d6a97d0.txt",
            "zh-cn/docs/security/1d6a97d0.txt",
        ):
            target = public / relative_path
            target.parent.mkdir(parents=True, exist_ok=True)
            language = "zh-cn" if relative_path.startswith("zh-cn/") else "en"
            source_path = relative_path.removeprefix("zh-cn/")
            target.write_bytes((CONTENT / language / source_path).read_bytes())
        (public / "pagefind").mkdir(parents=True, exist_ok=True)
        (public / "pagefind" / "pagefind.js").write_text("// index\n", encoding="utf-8")
        (public / "CNAME").write_text("www.drycc.cc\n", encoding="utf-8")
        for asset in self.REQUIRED_RELEASE_ASSETS:
            (public / asset).write_text("release asset\n", encoding="utf-8")
        return public

    def verify_release(self, public):
        return subprocess.run(
            [
                "bash",
                str(ROOT / "scripts" / "verify-release.sh"),
                "--skip-tools",
                "--release-assets",
                str(public),
            ],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )

    def test_release_verification_requires_cname_security_and_downloads(self):
        with tempfile.TemporaryDirectory() as directory:
            public = self.populated_release_directory(directory)
            result = self.verify_release(public)
            self.assertEqual(result.returncode, 0, result.stderr)
            required_paths = (
                "CNAME",
                "docs/security/1d6a97d0.txt",
                "zh-cn/docs/security/1d6a97d0.txt",
                *self.REQUIRED_RELEASE_ASSETS,
            )
            for relative_path in required_paths:
                with self.subTest(missing=relative_path):
                    target = public / relative_path
                    original = target.read_bytes()
                    target.unlink()
                    result = self.verify_release(public)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn(relative_path, result.stderr)
                    target.write_bytes(original)
            (public / "CNAME").write_text("drycc.cc\n", encoding="utf-8")
            result = self.verify_release(public)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("www.drycc.cc", result.stderr)

    def test_woodpecker_verifies_non_tag_changes_and_assets_before_publish(self):
        verify_path = ROOT / ".woodpecker" / "verify.yml"
        self.assertTrue(verify_path.is_file(), "non-tag verification pipeline is missing")
        verify = verify_path.read_text(encoding="utf-8")
        self.assertIn("make test", verify)
        self.assertIn("make build", verify)
        self.assertIn("pull_request", verify)
        self.assertNotRegex(verify, r"(?m)^\s*-\s*tag\s*$")
        publish = (ROOT / ".woodpecker" / "publish-docs.yml").read_text(encoding="utf-8")
        build, publish_step = publish.split("- name: publish-docs", 1)
        self.assertIn("--release-assets", build)
        self.assertIn("www.drycc.cc", build)
        self.assertNotIn("drone-git-push", build)
        self.assertIn("git@github.com:drycc/www.drycc.cc.git", publish_step)


if __name__ == "__main__":
    unittest.main()
