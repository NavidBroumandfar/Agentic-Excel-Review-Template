#!/usr/bin/env python3
"""Public-readiness text scan for tracked and unignored repository files."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

SKIP_SUFFIXES = {
    ".xlsx",
    ".xls",
    ".xlsm",
    ".png",
    ".jpg",
    ".jpeg",
    ".gif",
    ".ico",
    ".pdf",
    ".pyc",
}

PATTERNS = [
    (
        "legacy_brand",
        re.compile(r"\b(?:bio[ _-]?" + "mar" + r"io|" + "mar" + r"io)\b", re.I),
    ),
    (
        "private_user_path",
        re.compile(r"(?:/Users/" + "navid" + r"br|C:\\Users\\" + "navid" + r"br)", re.I),
    ),
    (
        "credential_material",
        re.compile(
            r"(?:"
            r"sk-[A-Za-z0-9_-]{20,}|"
            r"github_pat_[A-Za-z0-9_]{20,}|"
            r"ghp_[A-Za-z0-9]{20,}|"
            r"xox[baprs]-[A-Za-z0-9-]{20,}|"
            r"AIza[0-9A-Za-z_-]{20,}|"
            r"BEGIN (?:RSA|OPENSSH|DSA|EC|PRIVATE) KEY|"
            r"(?:api[_-]?" + "key" + r"|token|" + "pass" + "word" + r"|" + "se" + "cret" + r")\s*[:=]\s*['\"]?[A-Za-z0-9_./+=-]{16,}"
            r")",
            re.I,
        ),
    ),
    (
        "internal_project_residue",
        re.compile(
            r"(?:"
            r"enterprise\s+automation\s+project|"
            r"agentic\s+automation\s+project|"
            r"internal\s+apis?\b|"
            r"private\s+planning\s+source"
            r")",
            re.I,
        ),
    ),
]

ALLOW_MARKER = "public-scan: allow"
ALLOWABLE_FALSE_POSITIVE_LABELS = {"legacy_brand", "internal_project_residue"}


def candidate_files() -> list[Path]:
    result = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard"],
        cwd=ROOT,
        check=True,
        text=True,
        capture_output=True,
    )
    files = []
    for line in result.stdout.splitlines():
        path = ROOT / line
        if path.is_file() and path.suffix.lower() not in SKIP_SUFFIXES:
            files.append(path)
    return files


def scan_file(path: Path) -> list[tuple[str, int, str]]:
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        text = path.read_text(encoding="utf-8", errors="ignore")

    findings: list[tuple[str, int, str]] = []
    for line_number, line in enumerate(text.splitlines(), start=1):
        for label, pattern in PATTERNS:
            if pattern.search(line):
                if (
                    ALLOW_MARKER in line
                    and label in ALLOWABLE_FALSE_POSITIVE_LABELS
                ):
                    continue
                findings.append((label, line_number, line.strip()[:160]))
    return findings


def main() -> int:
    findings = []
    for path in candidate_files():
        for label, line_number, excerpt in scan_file(path):
            findings.append((path.relative_to(ROOT), label, line_number, excerpt))

    if findings:
        print("Public-readiness sanitation scan failed:")
        for path, label, line_number, excerpt in findings:
            print(f"- {path}:{line_number} [{label}] {excerpt}")
        return 1

    print("Public-readiness sanitation scan passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
