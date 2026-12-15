#!/usr/bin/env python3
"""Copy canonical shared templates into self-contained skill packages, or check drift."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools import assai_common as common  # noqa: E402

GENERATED_HEADER = (
    "<!-- GENERATED FILE - DO NOT EDIT. "
    "Source: {source_dir}/{name}. "
    "Run: python3 tools/sync_shared.py -->\n\n"
)


def render_template(name: str, source_text: str, source_dir: str = "shared/templates") -> str:
    """Return the generated content for one synced template."""
    header = GENERATED_HEADER.format(source_dir=source_dir, name=name)
    return header + source_text.rstrip() + "\n"


def load_manifest(root: Path) -> dict:
    """Load and validate shared/sync-manifest.json. Raise ValueError on bad input."""
    path = root / "shared" / "sync-manifest.json"
    if not path.is_file():
        raise ValueError(f"missing manifest: {path}")
    try:
        manifest = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"manifest is not valid JSON: {exc}") from exc
    if not isinstance(manifest, dict):
        raise ValueError("manifest must be a JSON object")
    source_dir = manifest.get("source_dir")
    if not isinstance(source_dir, str) or not source_dir or Path(source_dir).is_absolute():
        raise ValueError("manifest.source_dir must be a relative path")
    source_path = (root / source_dir).resolve()
    try:
        source_path.relative_to(root.resolve())
    except ValueError as exc:
        raise ValueError("manifest.source_dir must stay inside the repository") from exc
    skills = manifest.get("skills")
    if not isinstance(skills, dict) or not skills:
        raise ValueError("manifest.skills must be a non-empty object")
    for skill, names in skills.items():
        if not isinstance(skill, str) or not common.NAME_RE.match(skill):
            raise ValueError(f"invalid skill name in manifest: {skill!r}")
        if not isinstance(names, list) or not names:
            raise ValueError(f"template list for '{skill}' must be a non-empty list")
        for name in names:
            if not isinstance(name, str) or not common.is_safe_relative_filename(name):
                raise ValueError(f"invalid template name in manifest for '{skill}': {name!r}")
    return manifest


def save_manifest(root: Path, manifest: dict) -> None:
    """Write the manifest with stable formatting."""
    path = root / "shared" / "sync-manifest.json"
    path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


def sync_repository(root: Path = common.ROOT, check: bool = False) -> tuple[list[str], list[str]]:
    """Sync templates, or check for drift. Return (problems, changed_paths)."""
    problems: list[str] = []
    try:
        manifest = load_manifest(root)
    except ValueError as exc:
        return [str(exc)], []
    source_dir_rel = manifest["source_dir"].rstrip("/")
    source_dir = root / source_dir_rel
    if not source_dir.is_dir():
        return [f"source directory does not exist: {source_dir_rel}"], []

    all_listed: set[str] = set()
    for names in manifest["skills"].values():
        all_listed.update(names)
    for name in sorted(all_listed):
        if not (source_dir / name).is_file():
            problems.append(f"manifest lists missing source template: {source_dir_rel}/{name}")

    changed: list[str] = []
    for skill, names in manifest["skills"].items():
        skill_dir = root / "skills" / skill
        rel_skill = f"skills/{skill}"
        if not skill_dir.is_dir():
            problems.append(f"manifest names missing skill directory: {rel_skill}")
            continue
        template_dir = skill_dir / "templates"
        if template_dir.exists() and not template_dir.is_dir():
            problems.append(f"{rel_skill}/templates exists but is not a directory")
            continue
        for name in names:
            source = source_dir / name
            if not source.is_file():
                continue
            try:
                source_text = source.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                problems.append(f"source template is not UTF-8: {source_dir_rel}/{name}")
                continue
            expected = render_template(name, source_text, source_dir_rel)
            target = template_dir / name
            rel_target = f"{rel_skill}/templates/{name}"
            exists = target.is_file()
            current = target.read_text(encoding="utf-8") if exists else None
            if current != expected:
                if check:
                    problems.append(
                        f"{rel_target} is missing or differs from {source_dir_rel}/{name} (run tools/sync_shared.py)"
                    )
                else:
                    template_dir.mkdir(parents=True, exist_ok=True)
                    target.write_text(expected, encoding="utf-8")
                    changed.append(rel_target)

        if template_dir.is_dir():
            for existing in sorted(template_dir.iterdir()):
                if existing.is_file() and existing.suffix.lower() == ".md" and existing.name not in names:
                    problems.append(
                        f"unlisted template file: {rel_skill}/templates/{existing.name} (add it to shared/sync-manifest.json)"
                    )

    if not check:
        skills_dir = root / "skills"
        if skills_dir.is_dir():
            for skill_dir in sorted(p for p in skills_dir.iterdir() if p.is_dir() and not p.name.startswith(".")):
                template_dir = skill_dir / "templates"
                if template_dir.is_dir() and skill_dir.name not in manifest["skills"]:
                    problems.append(
                        f"skill '{skill_dir.name}' has templates/ but is not listed in shared/sync-manifest.json"
                    )
    return problems, changed


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if generated copies differ")
    parser.add_argument("--root", type=Path, default=common.ROOT, help="Repository root")
    args = parser.parse_args(argv)
    root = args.root.resolve()
    problems, changed = sync_repository(root, check=args.check)
    if not args.check:
        for path in changed:
            print(f"updated {path}")
    for problem in problems:
        print(f"ERROR {problem}")
    if args.check:
        print(f"sync check: {len(problems)} problem(s)")
    else:
        print(f"sync: {len(changed)} file(s) updated, {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
