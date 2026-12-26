"""Verify copied baseline files match the manifest or a documented diff."""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "build" / "baseline-manifest.json"
DIFFS = ROOT / "build" / "baseline-diffs.json"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    diffs = json.loads(DIFFS.read_text(encoding="utf-8"))
    problems = []
    if manifest.get("baseline") != diffs.get("baseline"):
        problems.append("baseline commit differs between manifest and diffs")
    for rel, expected in sorted(manifest["files"].items()):
        path = ROOT / rel
        if not path.is_file():
            problems.append(f"missing baseline file: {rel}")
            continue
        actual = sha256(path)
        if actual == expected:
            if rel in diffs.get("files", {}):
                problems.append(f"unchanged file listed in baseline diffs: {rel}")
            continue
        entry = diffs.get("files", {}).get(rel)
        if not entry:
            problems.append(f"changed baseline file without documented diff: {rel}")
            continue
        if entry.get("baseline_sha256") != expected:
            problems.append(f"baseline hash mismatch in diff record: {rel}")
        if not str(entry.get("reason", "")).strip():
            problems.append(f"empty diff reason for: {rel}")
    for rel in diffs.get("files", {}):
        if rel not in manifest["files"]:
            problems.append(f"diff record refers to unmanifested file: {rel}")
    if problems:
        for problem in problems:
            print(f"check_baseline: {problem}")
        return 1
    print(
        "check_baseline: OK "
        f"({len(manifest['files'])} baseline files, {len(diffs.get('files', {}))} documented diffs)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
