#!/usr/bin/env python3
"""Build per-skill zip bundles and a source archive for a release."""

from __future__ import annotations

import argparse
import re
import sys
import tarfile
import zipfile
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools import assai_common as common  # noqa: E402

VERSION_RE = re.compile(r"^[0-9]+(?:\.[0-9]+){2}(?:[-+][0-9A-Za-z.-]+)?$")
SKIP_PARTS = {".git", "__pycache__", ".pytest_cache", ".ruff_cache", "node_modules", ".DS_Store"}
SKIP_TOP = {"dist", ".git", ".venv", "venv", "node_modules", ".pytest_cache"}
SKIP_PATHS = {("tests", "harness", "out")}


def _skip(rel: Path) -> bool:
    if any(part in SKIP_PARTS for part in rel.parts):
        return True
    if rel.parts and rel.parts[0] in SKIP_TOP:
        return True
    for prefix in SKIP_PATHS:
        if rel.parts[: len(prefix)] == prefix:
            return True
    return False


def build_release(
    root: Path = common.ROOT,
    version: str = "0.1.0",
    output_dir: Path | None = None,
    allow_experimental: bool = False,
) -> list[Path]:
    """Build release artefacts. Return the list of created files."""
    root = root.resolve()
    if not VERSION_RE.match(version):
        raise ValueError("release version must be a semver string, for example 0.1.0")
    output_dir = (output_dir or root / "dist").resolve()
    skills_dir = root / "skills"
    if not skills_dir.is_dir():
        raise ValueError("skills directory is missing")
    skill_dirs = sorted(p for p in skills_dir.iterdir() if p.is_dir() and not p.name.startswith("."))
    if not skill_dirs:
        raise ValueError("no skills found")
    output_dir.mkdir(parents=True, exist_ok=True)
    artefacts: list[Path] = []
    for skill_dir in skill_dirs:
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            raise ValueError(f"skill has no SKILL.md: {skill_dir.name}")
        data, _, errors = common.parse_frontmatter(skill_md.read_text(encoding="utf-8"))
        if errors or not isinstance(data, dict):
            raise ValueError(f"bad frontmatter in {skill_dir.name}: {'; '.join(errors)}")
        if data.get("name") != skill_dir.name:
            raise ValueError(f"skill name does not match directory: {skill_dir.name}")
        metadata = data.get("metadata") or {}
        skill_version = str(metadata.get("version", ""))
        if not common.SEMVER_RE.match(skill_version):
            raise ValueError(f"bad skill version for {skill_dir.name}: {skill_version}")
        status = metadata.get("status")
        if status == "experimental" and not allow_experimental:
            raise ValueError(
                f"skill '{skill_dir.name}' is experimental; use --allow-experimental only for a dry run"
            )
        zip_path = output_dir / f"{skill_dir.name}-{skill_version}.zip"
        with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for path in sorted(p for p in skill_dir.rglob("*") if p.is_file()):
                rel = path.relative_to(skill_dir)
                if _skip(rel):
                    continue
                zf.write(path, f"{skill_dir.name}/{rel.as_posix()}")
            license_path = root / "LICENSE"
            if license_path.is_file():
                zf.write(license_path, f"{skill_dir.name}/LICENSE")
        artefacts.append(zip_path)

    tar_path = output_dir / f"scandium-assai-agent-skills-{version}.tar.gz"
    with tarfile.open(tar_path, "w:gz") as tf:
        for path in sorted(p for p in root.rglob("*") if p.is_file()):
            rel = path.relative_to(root)
            if _skip(rel):
                continue
            tf.add(path, f"scandium-assai-agent-skills-{version}/{rel.as_posix()}")
    artefacts.append(tar_path)
    return artefacts


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default="0.1.0")
    parser.add_argument("--root", type=Path, default=common.ROOT)
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--allow-experimental", action="store_true")
    args = parser.parse_args(argv)
    try:
        artefacts = build_release(
            args.root.resolve(),
            version=args.version,
            output_dir=args.output,
            allow_experimental=args.allow_experimental,
        )
    except ValueError as exc:
        print(f"ERROR {exc}")
        return 1
    for path in artefacts:
        print(f"built {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
