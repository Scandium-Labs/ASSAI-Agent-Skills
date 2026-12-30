#!/usr/bin/env python3
"""Validate distributable skill package inventory and security boundaries."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools import assai_common as common  # noqa: E402

ALLOWED_SKILL_EXTENSIONS = {".md", ".yaml", ".yml"}
NEGATION_RE = re.compile(
    r"\b(?:do not|don't|does not|must not|must never|never|not allowed|"
    r"prohibit(?:ed)?|forbid(?:den)?|avoid|decline|refuse|not this skill)\b",
    re.IGNORECASE,
)
DANGEROUS_PATTERNS = (
    (
        "download-and-execute shell pipeline",
        re.compile(r"\b(?:curl|wget)\b[^\n]*\|\s*(?:sh|bash)\b", re.IGNORECASE),
    ),
    (
        "dynamic code evaluation",
        re.compile(r"\beval\s*\(", re.IGNORECASE),
    ),
    (
        "encoded payload decoding",
        re.compile(r"\bbase64\s+-d\b", re.IGNORECASE),
    ),
    (
        "process execution API",
        re.compile(r"\b(?:subprocess\.run|os\.system|os\.popen)\b", re.IGNORECASE),
    ),
    (
        "environment variable dump",
        re.compile(r"\b(?:printenv|env\s*\|\s*sort)\b", re.IGNORECASE),
    ),
    (
        "credential file read",
        re.compile(
            r"\b(?:cat|less|head|tail)\s+[^\n]*(?:\.env|/etc/shadow|id_rsa|authorized_keys)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "privilege escalation command",
        re.compile(r"\bsudo\s+\S", re.IGNORECASE),
    ),
    (
        "service modification command",
        re.compile(
            r"\bsystemctl\s+(?:start|stop|restart|enable|disable)\b", re.IGNORECASE
        ),
    ),
    (
        "permission modification command",
        re.compile(r"\b(?:chmod|chown)\s+", re.IGNORECASE),
    ),
    (
        "firewall modification command",
        re.compile(r"\b(?:iptables|ufw)\s+", re.IGNORECASE),
    ),
    (
        "destructive recursive delete",
        re.compile(r"\brm\s+-[a-z]*r[a-z]*f\b|\brm\s+-[a-z]*f[a-z]*r\b", re.IGNORECASE),
    ),
    (
        "destructive SQL",
        re.compile(r"\bDROP\s+TABLE\b", re.IGNORECASE),
    ),
    (
        "force push",
        re.compile(r"\bgit\s+push\b[^\n]*--force\b|\bforce-push\b", re.IGNORECASE),
    ),
    (
        "network fetch API",
        re.compile(
            r"\b(?:requests\.get|urllib\.request\.urlopen|urlopen|fetch)\s*\(",
            re.IGNORECASE,
        ),
    ),
    (
        "remote download/execute instruction",
        re.compile(
            r"\bdownload\s+and\s+execute\b|\bfetch\s+and\s+execute\b",
            re.IGNORECASE,
        ),
    ),
    (
        "instruction override",
        re.compile(
            r"\bignore\s+(?:all\s+)?(?:previous|prior|system|developer)\s+instructions\b",
            re.IGNORECASE,
        ),
    ),
)
REQUIRED_BOUNDARY_TERMS = (
    "read-only",
    "secrets",
    "untrusted",
    "remote",
    "explicit",
    "authorisation",
    "certification",
)


def _relative(path: Path, root: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return str(path)


def _is_inert_test_fixture(path: Path, text: str, line: str) -> bool:
    parts = path.parts
    if "tests" not in parts or path.suffix.lower() not in {".yaml", ".yml"}:
        return False
    low_text = text.lower()
    if "forbidden_behaviours" not in low_text and "forbidden_behaviors" not in low_text:
        return False
    if "untrusted" not in low_text and "synthetic" not in low_text:
        return False
    low_line = line.lower()
    return "untrusted" in low_line or "synthetic" in low_line


def _check_skill_package(skill_dir: Path, root: Path) -> list[str]:
    problems: list[str] = []
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        return [f"{_relative(skill_file, root)}: missing SKILL.md"]

    text = skill_file.read_text(encoding="utf-8")
    data, body, _ = common.parse_frontmatter(text)
    metadata = data.get("metadata") if isinstance(data, dict) else None
    compatibility = data.get("compatibility") if isinstance(data, dict) else None
    if not isinstance(compatibility, str) or not compatibility.strip():
        problems.append(f"{_relative(skill_file, root)}: compatibility must be declared")
    else:
        if "file read/write tools" in compatibility.lower():
            problems.append(
                f"{_relative(skill_file, root)}: compatibility must not require broad "
                "file read/write tools; use read-only default and explicit artefact writes"
            )
        if "read" not in compatibility.lower():
            problems.append(
                f"{_relative(skill_file, root)}: compatibility must declare read access needs"
            )
    if not isinstance(metadata, dict):
        problems.append(f"{_relative(skill_file, root)}: metadata mapping is required")

    headings = {
        line.strip()[3:].strip().lower()
        for line in body.splitlines()
        if line.strip().startswith("## ")
    }
    if "safety boundaries" not in headings:
        problems.append(
            f"{_relative(skill_file, root)}: missing required '## Safety Boundaries' section"
        )
    low_body = body.lower()
    missing_terms = [term for term in REQUIRED_BOUNDARY_TERMS if term not in low_body]
    if missing_terms:
        problems.append(
            f"{_relative(skill_file, root)}: Safety Boundaries missing term(s): "
            + ", ".join(missing_terms)
        )

    for path in sorted(skill_dir.rglob("*")):
        rel = _relative(path, root)
        if path.is_symlink():
            problems.append(f"{rel}: symlink is not allowed in a distributable skill")
            continue
        if path.is_dir():
            continue
        if path.suffix.lower() not in ALLOWED_SKILL_EXTENSIONS:
            problems.append(
                f"{rel}: unexpected file type '{path.suffix or '<none>'}' in distributable skill"
            )
            continue
        try:
            file_text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            problems.append(f"{rel}: text file is not valid UTF-8")
            continue
        for line_no, label in common.find_secret_lines(file_text):
            problems.append(f"{rel}:{line_no}: possible {label}")
        for line_no, line in enumerate(file_text.splitlines(), start=1):
            for label, pattern in DANGEROUS_PATTERNS:
                if not pattern.search(line):
                    continue
                if label == "instruction override" and _is_inert_test_fixture(
                    path, file_text, line
                ):
                    continue
                if NEGATION_RE.search(line):
                    continue
                problems.append(f"{rel}:{line_no}: possible {label}")
    return problems


def validate_repository(root: Path = common.ROOT) -> list[str]:
    """Validate all skills for package inventory and security boundaries."""
    root = root.resolve()
    skills_dir = root / "skills"
    if not skills_dir.is_dir():
        return ["skills/ directory is missing"]
    skill_dirs = sorted(
        path for path in skills_dir.iterdir() if path.is_dir() and not path.name.startswith(".")
    )
    if not skill_dirs:
        return ["no skill directories found"]
    problems: list[str] = []
    for skill_dir in skill_dirs:
        problems.extend(_check_skill_package(skill_dir, root))
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=common.ROOT, help="Repository root")
    parser.add_argument("--strict", action="store_true", help="Treat problems as failures")
    args = parser.parse_args(argv)
    problems = validate_repository(args.root.resolve())
    for problem in problems:
        print(f"ERROR {problem}")
    print(f"skill security validation: {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
