#!/usr/bin/env python3
"""Scan repository text files for common secret patterns."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools import assai_common as common  # noqa: E402

SKIP_DIRS = {
    ".git",
    "node_modules",
    ".venv",
    "venv",
    "__pycache__",
    ".pytest_cache",
    ".ruff_cache",
    "dist",
    "out",
}
SKIP_REL_PREFIXES = {("tests", "harness", "out")}


def _skip(rel: Path) -> bool:
    if any(part in SKIP_DIRS for part in rel.parts):
        return True
    return any(rel.parts[: len(prefix)] == prefix for prefix in SKIP_REL_PREFIXES)


def scan_file(path: Path) -> list[tuple[int, str]]:
    """Return secret hits in one file, skipping binary or very large files."""
    try:
        if path.stat().st_size > 5 * 1024 * 1024:
            return []
        raw = path.read_bytes()
    except OSError:
        return []
    if b"\x00" in raw[:2048]:
        return []
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        return []
    return common.find_secret_lines(text)


def scan_repository(root: Path = common.ROOT) -> list[str]:
    """Scan all text files for secret patterns and return problem strings."""
    root = root.resolve()
    problems: list[str] = []
    for path in sorted(p for p in root.rglob("*") if p.is_file()):
        rel = path.relative_to(root)
        if _skip(rel):
            continue
        for line, label in scan_file(path):
            problems.append(f"{rel.as_posix()}:{line}: possible {label}")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=common.ROOT)
    args = parser.parse_args(argv)
    problems = scan_repository(args.root)
    for problem in problems:
        print(f"ERROR {problem}")
    print(f"secret scan: {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
