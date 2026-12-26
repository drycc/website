"""Validate internal links, static asset paths, and fragments in the generated site."""
from __future__ import annotations

import html
import re
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "public"
ATTR = re.compile(r'(?:href|src)\s*=\s*(?:"([^"]*)"|\'([^\']*)\'|([^\s>]+))')
ID_ATTR = re.compile(r'\b(?:id|name)\s*=\s*(?:"([^"]*)"|\'([^\']*)\'|([^\s>]+))')
SKIP_SCHEMES = ("http://", "https://", "mailto:", "tel:", "javascript:", "data:", "//")


def read_attr(match):
    for group in match.groups():
        if group is not None:
            return html.unescape(group)
    return ""


def normalize_target(source: Path, raw_path: str):
    if raw_path.startswith("/"):
        path = ROOT / raw_path.lstrip("/")
    else:
        path = (source.parent / raw_path).resolve()
    if raw_path.endswith("/"):
        path = path / "index.html"
    elif path.is_dir():
        path = path / "index.html"
    return path


def main():
    if not ROOT.is_dir():
        print("check_links.py: public/ not found, run zola build first", file=sys.stderr)
        return 1
    pages = sorted(ROOT.rglob("*.html"))
    ids_cache = {}
    problems = set()
    checked = 0

    def ids_for(path: Path):
        key = str(path)
        if key not in ids_cache:
            try:
                text = path.read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError):
                ids_cache[key] = set()
            else:
                ids_cache[key] = {read_attr(m) for m in ID_ATTR.finditer(text)}
        return ids_cache[key]

    for page in pages:
        try:
            source = page.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for match in ATTR.finditer(source):
            target = read_attr(match).strip()
            if not target or target.startswith("#") or target.startswith(SKIP_SCHEMES):
                continue
            if "{{" in target or "{%" in target or "}}" in target or "%}" in target:
                continue
            parsed = urllib.parse.urlsplit(target)
            if parsed.scheme or parsed.netloc:
                continue
            raw_path = urllib.parse.unquote(parsed.path)
            if not raw_path:
                continue
            if raw_path.startswith("/pagefind/"):
                continue
            if raw_path.endswith(".md"):
                problems.add((str(page.relative_to(ROOT)), target, "raw markdown link"))
                continue
            resolved = normalize_target(page, raw_path)
            checked += 1
            if not resolved.is_file():
                problems.add((str(page.relative_to(ROOT)), target, "missing target"))
                continue
            if parsed.fragment:
                fragment = urllib.parse.unquote(parsed.fragment)
                if resolved.suffix == ".html" and fragment not in ids_for(resolved):
                    problems.add(
                        (str(page.relative_to(ROOT)), target, f"missing fragment #{fragment}")
                    )
    if problems:
        for page, target, reason in sorted(problems):
            print(f"{page}: {reason}: {target}")
        print(f"check_links: {len(problems)} broken link(s)")
        return 1
    print(f"check_links: OK ({checked} internal links checked)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
