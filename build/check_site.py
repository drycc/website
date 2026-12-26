"""Verify Drycc site structure, navigation mirroring, and generated output contracts."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
PUBLIC = ROOT / "public"
DISPOSITION = ROOT / "build" / "source-disposition.json"
NAV = ROOT / "_data" / "nav.yml"
TEXT_SUFFIXES = {
    ".html",
    ".js",
    ".css",
    ".json",
    ".xml",
    ".txt",
    ".svg",
    ".md",
    ".yaml",
    ".yml",
    ".toml",
}
EXPECTED_SECTION_ORDER = [
    "quickstart",
    "understanding-workflow",
    "installing-workflow",
    "users",
    "applications",
    "managing-workflow",
    "troubleshooting",
    "roadmap",
    "contribution-guidelines",
    "reference-guide",
    "project",
    "releases",
]
KNOWN_TIE_ORDERS = {
    "applications": [
        "applications-managing-app-configuration",
        "applications-managing-app-metrics",
    ],
    "installing-workflow": [
        "installing-workflow-gateway",
        "installing-workflow-workflow",
    ],
    "managing-workflow": [
        "managing-workflow-production-deployments",
        "managing-workflow-upgrading-workflow",
    ],
}


def parse_scalar(value: str):
    value = value.strip()
    if value.startswith('"'):
        return json.loads(value)
    if value == "true":
        return True
    if value == "false":
        return False
    return value


def parse_nav(text: str):
    languages = []
    sections = []
    mode = None
    language = None
    section = None
    topic = None
    in_prompt = False
    in_topics = False
    in_matches = False
    for raw in text.splitlines():
        line = raw.rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line == "languages:":
            mode = "languages"
            continue
        if line == "sections:":
            mode = "sections"
            continue
        indent = len(line) - len(line.lstrip(" "))
        stripped = line.strip()
        if mode == "languages":
            if indent == 2 and stripped.startswith("- "):
                language = {}
                languages.append(language)
                in_prompt = in_matches = False
                key, _, value = stripped[2:].partition(":")
                language[key.strip()] = parse_scalar(value)
            elif indent == 4 and language is not None:
                if stripped == "prompt:":
                    in_prompt = True
                    in_matches = False
                    language["prompt"] = {}
                elif stripped == "matches:":
                    in_matches = True
                    in_prompt = False
                    language["matches"] = []
                else:
                    in_prompt = in_matches = False
                    key, _, value = stripped.partition(":")
                    language[key.strip()] = parse_scalar(value)
            elif indent >= 6:
                if in_matches:
                    language["matches"].append(parse_scalar(stripped.lstrip("- ")))
                elif in_prompt:
                    key, _, value = stripped.partition(":")
                    language["prompt"][key.strip()] = parse_scalar(value)
        elif mode == "sections":
            if indent == 2 and stripped.startswith("- "):
                section = {"topics": []}
                sections.append(section)
                topic = None
                in_topics = False
                key, _, value = stripped[2:].partition(":")
                section[key.strip()] = parse_scalar(value)
            elif indent == 4 and section is not None:
                if stripped == "topics:":
                    in_topics = True
                else:
                    in_topics = False
                    key, _, value = stripped.partition(":")
                    section[key.strip()] = parse_scalar(value)
            elif in_topics and indent == 6 and stripped.startswith("- "):
                topic = {}
                section["topics"].append(topic)
                key, _, value = stripped[2:].partition(":")
                topic[key.strip()] = parse_scalar(value)
            elif in_topics and indent >= 6 and topic is not None:
                key, _, value = stripped.partition(":")
                topic[key.strip()] = parse_scalar(value)
    return {"languages": languages, "sections": sections}


def fail(problems, message):
    problems.append(message)


def check_structure(problems):
    disposition = json.loads(DISPOSITION.read_text(encoding="utf-8"))
    expected_counts = {
        "topic": 82,
        "homepage": 1,
        "retired": 1,
        "docs-index": 1,
        "section-metadata": 13,
    }
    for lang in ("en", "zh-cn"):
        data = disposition["languages"][lang]
        if data["source_count"] != 98:
            fail(problems, f"{lang}: expected 98 source documents, got {data['source_count']}")
        if data["topic_count"] != 82 or len(data["topics"]) != 82:
            fail(problems, f"{lang}: expected 82 topics, got {len(data['topics'])}")
        counts = {}
        for kind in data["dispositions"].values():
            counts[kind] = counts.get(kind, 0) + 1
        if counts != expected_counts:
            fail(problems, f"{lang}: disposition counts {counts} != {expected_counts}")
        if len(set(data["topics"].values())) != 82:
            fail(problems, f"{lang}: topic slugs are not unique")
        for source, slug in data["topics"].items():
            if not (CONTENT / "topics" / f"{slug}.md").is_file():
                fail(problems, f"{lang}: missing topic file for {source} -> {slug}")
    topic_dir = CONTENT / "topics"
    english = sorted(p.name for p in topic_dir.glob("*.md") if not p.name.startswith("zh-cn"))
    chinese = sorted(p.name for p in topic_dir.glob("zh-cn*.md") if p.name != "zh-cn.md")
    if len(english) != 83:
        fail(problems, f"expected 82 English topics plus _index.md, found {len(english)}")
    if len(chinese) != 82:
        fail(problems, f"expected 82 Chinese topics, found {len(chinese)}")
    if not (topic_dir / "zh-cn.md").is_file():
        fail(problems, "missing content/topics/zh-cn.md")

    nav = parse_nav(NAV.read_text(encoding="utf-8"))
    if [lang["code"] for lang in nav["languages"]] != ["en", "zh"]:
        fail(problems, "unexpected nav languages")
    section_ids = [section["id"] for section in nav["sections"]]
    if section_ids != EXPECTED_SECTION_ORDER:
        fail(problems, f"section order changed: {section_ids}")
    nav_en = []
    nav_zh = []
    for section in nav["sections"]:
        for key in (
            "id",
            "title_en",
            "title_zh",
            "summary_en",
            "summary_zh",
            "landing_en",
            "landing_zh",
        ):
            if not str(section.get(key, "")).strip():
                fail(problems, f"section {section.get('id')} missing {key}")
        for key in ("landing_en", "landing_zh"):
            if not (topic_dir / f"{section[key]}.md").is_file():
                fail(problems, f"section {section['id']} landing missing: {section[key]}")
        if not section["topics"]:
            fail(problems, f"section {section['id']} has no topics")
        for topic in section["topics"]:
            if not topic.get("en") or not topic.get("zh"):
                fail(problems, f"section {section['id']} has an untranslated topic: {topic}")
                continue
            nav_en.append(topic["en"])
            nav_zh.append(topic["zh"])
            if not (topic_dir / f"{topic['en']}.md").is_file():
                fail(problems, f"missing English nav topic: {topic['en']}")
            if not (topic_dir / f"{topic['zh']}.md").is_file():
                fail(problems, f"missing Chinese nav topic: {topic['zh']}")
            if topic["zh"] != f"zh-cn-{topic['en']}":
                fail(problems, f"topic slug pair is not mirrored: {topic}")
        if section["id"] in KNOWN_TIE_ORDERS:
            slugs = [topic["en"] for topic in section["topics"]]
            expected = KNOWN_TIE_ORDERS[section["id"]]
            positions = [slugs.index(slug) for slug in expected if slug in slugs]
            if positions != sorted(positions):
                fail(problems, f"tied topic order regressed in section {section['id']}")
    if len(nav_en) != 82 or len(set(nav_en)) != 82:
        fail(problems, "navigation does not list 82 unique English topics")
    if len(nav_zh) != 82 or len(set(nav_zh)) != 82:
        fail(problems, "navigation does not list 82 unique Chinese topics")
    expected_en = set(disposition["languages"]["en"]["topics"].values())
    expected_zh = set(disposition["languages"]["zh-cn"]["topics"].values())
    if set(nav_en) != expected_en:
        fail(problems, "navigation English topic set differs from source disposition")
    if set(nav_zh) != expected_zh:
        fail(problems, "navigation Chinese topic set differs from source disposition")
    releases_section = next(
        (section for section in nav["sections"] if section["id"] == "releases"), None
    )
    if releases_section:
        release_versions = []
        for topic in releases_section["topics"]:
            match = re.fullmatch(r"release-v(\d+)-(\d+)-(\d+)", topic["en"])
            if match:
                release_versions.append(tuple(int(part) for part in match.groups()))
        if release_versions != sorted(release_versions):
            fail(problems, f"releases section is not in version order: {release_versions}")
    notice = ROOT / "NOTICE"
    if notice.is_file():
        notice_text = notice.read_text(encoding="utf-8")
        if notice_text.startswith("OpenStor Website") or "openstor/migrator" in notice_text:
            fail(problems, "NOTICE still contains unadapted OpenStor Website provenance")


def check_generated(problems):
    if not PUBLIC.is_dir():
        fail(problems, "public/ is missing; run the site build first")
        return
    if (PUBLIC / "CNAME").read_text(encoding="utf-8") != "drycc.dev":
        fail(problems, "public/CNAME does not contain drycc.dev")
    for rel in ("docs/security/1d6a97d0.txt", "zh-cn/docs/security/1d6a97d0.txt"):
        built = PUBLIC / rel
        if not built.is_file() or built.read_bytes() != (ROOT / "static" / rel).read_bytes():
            fail(problems, f"missing or changed security resource: public/{rel}")
    for rel in (
        "index.html",
        "zh-cn/index.html",
        "topics/index.html",
        "topics/zh-cn/index.html",
        "topics/quickstart-overview/index.html",
        "topics/zh-cn-quickstart-overview/index.html",
        "search/index.html",
        "404.html",
        "pagefind/pagefind.js",
    ):
        if not (PUBLIC / rel).is_file():
            fail(problems, f"missing generated file: public/{rel}")
    homepage = PUBLIC / "index.html"
    if homepage.is_file():
        text = homepage.read_text(encoding="utf-8")
        for required in (
            "Deploy and scale an application",
            "git clone https://github.com/drycc/samples.git",
            "drycc domains add proper-barbecue.example.com --ptype=web -a proper-barbecue",
            "Source → Build → Release → Run",
            "Quickstart",
            "Controller API",
        ):
            if required not in text:
                fail(problems, f"homepage missing required content: {required}")
        if "amd64/arm64" in text:
            fail(problems, "homepage reintroduced the undocumented architecture badge")
    for rel in (
        "topics/users-cli/index.html",
        "topics/zh-cn-users-cli/index.html",
        "topics/quickstart-install-workflow/index.html",
        "topics/zh-cn-quickstart-install-workflow/index.html",
    ):
        path = PUBLIC / rel
        if not path.is_file():
            fail(problems, f"missing generated page: {rel}")
            continue
        text = path.read_text(encoding="utf-8")
        if "{{index .data" not in text:
            fail(problems, f"{rel} lost the literal Go template example")
        if "{% raw %}" in text or "{% endraw %}" in text:
            fail(problems, f"{rel} leaked raw template markers into generated HTML")
    zh_home = PUBLIC / "zh-cn/index.html"
    if zh_home.is_file():
        zh_text = zh_home.read_text(encoding="utf-8")
        for required in (
            'lang="zh-CN"',
            "在 Kubernetes 上构建、部署并扩展应用。",
            "drycc create proper-barbecue",
            "打开快速开始",
            "/topics/zh-cn-quickstart-overview/",
            "drycc.dev/",
        ):
            if required not in zh_text:
                fail(problems, f"Chinese homepage missing required content: {required}")
    for rel, required in (
        ("topics/index.html", "Welcome to Drycc"),
        ("topics/zh-cn/index.html", "欢迎使用 Drycc"),
    ):
        path = PUBLIC / rel
        if path.is_file() and required not in path.read_text(encoding="utf-8"):
            fail(problems, f"{rel} missing required intro content: {required}")
    zh_topic = PUBLIC / "topics/zh-cn-quickstart-overview/index.html"
    en_topic = PUBLIC / "topics/quickstart-overview/index.html"
    if zh_topic.is_file() and 'lang="zh-CN"' not in zh_topic.read_text(encoding="utf-8"):
        fail(problems, "Chinese topic does not declare lang=zh-CN")
    if en_topic.is_file() and 'lang="en"' not in en_topic.read_text(encoding="utf-8"):
        fail(problems, "English topic does not declare lang=en")
    for path in PUBLIC.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        if path.name.startswith("LICENSE") or path.name == "NOTICE":
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        if "openstor" in text.lower():
            fail(problems, f"baseline product identity leaked into public/{path.relative_to(PUBLIC)}")
            break


def main():
    problems = []
    check_structure(problems)
    check_generated(problems)
    if problems:
        for problem in problems:
            print(f"check_site: {problem}")
        return 1
    print("check_site: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
