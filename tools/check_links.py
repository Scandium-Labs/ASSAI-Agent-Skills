#!/usr/bin/env python3
"""Check relative Markdown links in this repository."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from urllib.parse import unquote

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools import assai_common as common  # noqa: E402

SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", ".pytest_cache", ".ruff_cache"}


def iter_markdown_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for path in root.rglob("*.md"):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        files.append(path)
    return sorted(files)


def check_links(root: Path = common.ROOT) -> list[str]:
    """Return one problem string per broken relative Markdown link."""
    root = root.resolve()
    problems: list[str] = []
    for md_path in iter_markdown_files(root):
        text = md_path.read_text(encoding="utf-8")
        rel_source = str(md_path.relative_to(root))
        for target in common.iter_markdown_links(text):
            raw_target = target.strip()
            if not raw_target or raw_target.startswith(("#", "/")):
                continue
            if "://" in raw_target or raw_target.startswith("mailto:") or raw_target.startswith("tel:"):
                continue
            clean = raw_target.split("#", 1)[0].split("?", 1)[0]
            if not clean:
                continue
            clean = unquote(clean)
            resolved = (md_path.parent / clean).resolve()
            try:
                resolved.relative_to(root)
            except ValueError:
                problems.append(f"{rel_source}: link leaves the repository: {raw_target}")
                continue
            if not resolved.exists():
                problems.append(f"{rel_source}: broken relative link: {raw_target}")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=common.ROOT, help="Repository root")
    args = parser.parse_args(argv)
    problems = check_links(args.root.resolve())
    for problem in problems:
        print(f"ERROR {problem}")
    print(f"link check: {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
