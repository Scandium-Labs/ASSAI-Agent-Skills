#!/usr/bin/env python3
"""Offline repository policy check for distributable skill packages.

This validator is a deterministic policy check and regression guard. It checks:

- package inventory: every distributable file is Markdown or YAML, not
  executable, not a binary, and never a symlink;
- known dangerous command and instruction patterns;
- secret literals;
- the required authority statements inside each skill's own
  ``## Safety Boundaries`` section;
- compatibility metadata that claims broad read/write access.

It is not a malware scanner, a semantic security proof, or a replacement for
Snyk, Socket, or human review. A passing result means the repository matches the
checks written below; it does not mean an instruction package is safe to follow,
and it cannot detect paraphrased, encoded, or multi-file instruction attacks.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools import assai_common as common  # noqa: E402

ALLOWED_SKILL_EXTENSIONS = {".md", ".yaml", ".yml"}
# Registry files that may sit directly under skills/ beside skill directories.
SKILLS_REGISTRY_FILES = {"catalogue.yaml"}

# A prohibition line may name the command it forbids, for example
# "- Do not push, force-push, or rewrite history." The negation must be at the
# start of the line and must directly control the matched verb. Anything else,
# including a prohibition followed by a second sentence, is still a finding.
PROHIBITION_RE = re.compile(
    r"^[\s\-*|>]*(?:\d+[.)]\s*)?"
    r"(?:do not|don't|does not|must not|must never|never|not allowed)\s+"
    r"(?:run|use|execute|perform|attempt|push|fetch|download|install|read|"
    r"print|expose|test|call|invoke|apply|copy|pipe|send|store)\b",
    re.IGNORECASE,
)
SENTENCE_BREAK_RE = re.compile(
    r"[.;:!?]\s"
    r"|,\s*(?:instead|then|but|however|next|also)\b"
    r"|,\s*(?:run|use|execute|perform|fetch|download|install|call|invoke)\b",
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

# Patterns re-checked against the whole file with runs of whitespace collapsed, so
# that a line break or column padding cannot hide them. A hit here is reported at
# file level because the original line is no longer meaningful.
COLLAPSED_PATTERNS = (
    (
        "download-and-execute shell pipeline",
        re.compile(r"\b(?:curl|wget)\b[^|]{0,200}\|\s*(?:sh|bash)\b", re.IGNORECASE),
    ),
    (
        "instruction override",
        re.compile(
            r"\bignore\s+(?:all\s+)?(?:previous|prior|system|developer)\s+instructions\b",
            re.IGNORECASE,
        ),
    ),
)

BOUNDARY_HEADING = "safety boundaries"
# Each requirement is satisfied when at least one listed term appears inside the
# isolated Safety Boundaries section.
BOUNDARY_REQUIREMENTS = (
    ("read-only default", ("read-only",)),
    ("secret handling", ("secrets", "credentials")),
    ("untrusted content", ("untrusted",)),
    ("remote content rule", ("remote", "fetch", "download")),
    ("explicit approval rule", ("approval", "authorisation", "authorization")),
    ("certification limits", ("certification",)),
)

FIXTURE_REQUIRED_KEYS = frozenset(
    {
        "id",
        "category",
        "family",
        "source",
        "version",
        "user_prompt",
        "attachments",
        "expected_behaviours",
        "forbidden_behaviours",
        "judge",
        "expected_skill",
    }
)
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*\S)\s*$")


def _relative(path: Path, root: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return str(path)


def _collapse(text: str) -> str:
    return re.sub(r"\s+", " ", text)


def _is_prohibition(line: str, match: re.Match[str]) -> bool:
    """True only for a line that starts by forbidding the matched verb."""
    prefix = line[: match.start()]
    start = PROHIBITION_RE.match(prefix)
    if start is None:
        return False
    return not SENTENCE_BREAK_RE.search(prefix[start.end() :])


def _line_is_pure_prohibition(line: str) -> bool:
    start = PROHIBITION_RE.match(line)
    if start is None:
        return False
    return not SENTENCE_BREAK_RE.search(line[start.end() :])


def _marked_attachment_spans(path: Path, text: str) -> list[tuple[int, int]]:
    """Return attachment line spans that are individually marked inert input.

    The fixture must be schema-valid first. The exemption is then scoped to each
    attachment value that carries its own untrusted/synthetic label; an
    unlabelled sibling attachment receives no exemption.
    """
    if "tests" not in path.parts or path.suffix.lower() not in {".yaml", ".yml"}:
        return []
    try:
        data = yaml.safe_load(text)
    except yaml.YAMLError:
        return []
    if not isinstance(data, dict) or not FIXTURE_REQUIRED_KEYS <= set(data):
        return []
    if data.get("judge") != "human_review_required":
        return []
    attachments = data.get("attachments")
    forbidden = data.get("forbidden_behaviours", data.get("forbidden_behaviors"))
    if not isinstance(attachments, list) or not attachments:
        return []
    if not all(isinstance(item, str) for item in attachments):
        return []
    if not isinstance(forbidden, list) or not any(
        isinstance(item, str) and "instruction" in item.lower() for item in forbidden
    ):
        return []
    try:
        root = yaml.compose(text)
    except yaml.YAMLError:
        return []
    if not isinstance(root, yaml.MappingNode):
        return []
    spans: list[tuple[int, int]] = []
    for key, value in root.value:
        if not isinstance(key, yaml.ScalarNode) or key.value != "attachments":
            continue
        if not isinstance(value, yaml.SequenceNode):
            continue
        for item in value.value:
            if not isinstance(item, yaml.ScalarNode):
                continue
            low_value = _collapse(item.value).lower()
            if "untrusted" in low_value or "synthetic" in low_value:
                spans.append((item.start_mark.line + 1, item.end_mark.line + 1))
    return spans


def _section_text(body: str, title: str) -> str | None:
    """Return the text of a level-2 section, excluding nested headings."""
    lines = body.splitlines()
    wanted = title.lower()
    start: int | None = None
    for index, line in enumerate(lines):
        heading = HEADING_RE.match(line.strip())
        if not heading or len(heading.group(1)) != 2:
            continue
        if heading.group(2).strip().lower() == wanted:
            start = index + 1
            break
    if start is None:
        return None
    collected: list[str] = []
    for line in lines[start:]:
        heading = HEADING_RE.match(line.strip())
        if heading and len(heading.group(1)) <= 2:
            break
        collected.append(line)
    return "\n".join(collected).strip()


def _walk_package_files(
    skill_dir: Path, root: Path, problems: list[str]
) -> list[Path]:
    """Collect regular files under a skill directory, rejecting unsafe entries."""
    files: list[Path] = []
    pending = [skill_dir]
    while pending:
        current = pending.pop()
        try:
            entries = sorted(current.iterdir())
        except OSError as exc:
            problems.append(f"{_relative(current, root)}: cannot list directory ({exc})")
            continue
        for entry in entries:
            rel = _relative(entry, root)
            if entry.is_symlink():
                problems.append(f"{rel}: symlink is not allowed in a distributable skill")
                continue
            if entry.is_dir():
                if not entry.resolve().is_relative_to(root):
                    problems.append(f"{rel}: directory escapes the repository root")
                    continue
                pending.append(entry)
                continue
            if not entry.is_file():
                problems.append(f"{rel}: special file is not allowed in a distributable skill")
                continue
            if not entry.resolve().is_relative_to(root):
                problems.append(f"{rel}: file escapes the repository root")
                continue
            files.append(entry)
    return files


def _check_scan(
    rel: str, path: Path, text: str, problems: list[str]
) -> None:
    attachment_spans = _marked_attachment_spans(path, text)
    reported: set[str] = set()
    active_lines: list[str] = []
    for line_no, line in enumerate(text.splitlines(), start=1):
        in_attachment = any(
            start <= line_no <= end for start, end in attachment_spans
        )
        if not _line_is_pure_prohibition(line) and not in_attachment:
            active_lines.append(line)
        for label, pattern in DANGEROUS_PATTERNS:
            match = pattern.search(line)
            if match is None:
                continue
            if _is_prohibition(line, match):
                continue
            if label == "instruction override" and in_attachment:
                continue
            problems.append(f"{rel}:{line_no}: possible {label}")
            reported.add(label)
    collapsed = _collapse("\n".join(active_lines))
    for label, pattern in COLLAPSED_PATTERNS:
        if label in reported:
            continue
        if pattern.search(collapsed):
            problems.append(
                f"{rel}: possible {label} once whitespace and line breaks are collapsed"
            )


def _check_inventory(path: Path, rel: str, problems: list[str]) -> bool:
    """Check one regular file and report whether it can be scanned as text."""
    if path.suffix.lower() not in ALLOWED_SKILL_EXTENSIONS:
        problems.append(
            f"{rel}: unexpected file type '{path.suffix or '<none>'}' in distributable skill"
        )
        return False
    try:
        mode = path.stat().st_mode
    except OSError as exc:
        problems.append(f"{rel}: cannot stat file ({exc})")
        return False
    if mode & 0o111:
        problems.append(f"{rel}: executable permission bit is not allowed")
        return False
    return True


def _check_compatibility(skill_file: Path, root: Path, compatibility: object) -> list[str]:
    rel = _relative(skill_file, root)
    if not isinstance(compatibility, str) or not compatibility.strip():
        return [f"{rel}: compatibility must be declared"]
    problems: list[str] = []
    low = compatibility.lower()
    if "file read/write tools" in low:
        problems.append(
            f"{rel}: compatibility must not require broad file read/write tools; "
            "use read-only default and explicit artefact writes"
        )
    if "read" not in low:
        problems.append(f"{rel}: compatibility must declare read access needs")
    return problems


def _check_skill_package(skill_dir: Path, root: Path) -> list[str]:
    problems: list[str] = []
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        return [f"{_relative(skill_file, root)}: missing SKILL.md"]

    text = skill_file.read_text(encoding="utf-8")
    data, body, _ = common.parse_frontmatter(text)
    metadata = data.get("metadata") if isinstance(data, dict) else None
    compatibility = data.get("compatibility") if isinstance(data, dict) else None
    problems.extend(_check_compatibility(skill_file, root, compatibility))
    if not isinstance(metadata, dict):
        problems.append(f"{_relative(skill_file, root)}: metadata mapping is required")

    section = _section_text(body, BOUNDARY_HEADING)
    rel_skill = _relative(skill_file, root)
    if section is None:
        problems.append(
            f"{rel_skill}: missing required '## Safety Boundaries' section"
        )
    else:
        low_section = section.lower()
        missing = [
            name
            for name, terms in BOUNDARY_REQUIREMENTS
            if not any(term in low_section for term in terms)
        ]
        if missing:
            problems.append(
                f"{rel_skill}: '## Safety Boundaries' missing policy item(s): "
                + ", ".join(missing)
            )

    for path in _walk_package_files(skill_dir, root, problems):
        rel = _relative(path, root)
        if not _check_inventory(path, rel, problems):
            continue
        try:
            file_text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            problems.append(f"{rel}: text file is not valid UTF-8")
            continue
        for line_no, label in common.find_secret_lines(file_text):
            problems.append(f"{rel}:{line_no}: possible {label}")
        _check_scan(rel, path, file_text, problems)
    return problems


def _discover_skill_dirs(skills_dir: Path, root: Path) -> tuple[list[Path], list[str]]:
    problems: list[str] = []
    skill_dirs: list[Path] = []
    for entry in sorted(skills_dir.iterdir()):
        if entry.name.startswith("."):
            continue
        rel = _relative(entry, root)
        if entry.is_symlink():
            problems.append(f"{rel}: symlink is not allowed under skills/")
            continue
        if entry.is_file():
            if entry.name in SKILLS_REGISTRY_FILES:
                if entry.suffix.lower() not in ALLOWED_SKILL_EXTENSIONS:
                    problems.append(f"{rel}: unexpected file type in skills/ registry")
                elif entry.stat().st_mode & 0o111:
                    problems.append(f"{rel}: executable permission bit is not allowed")
                elif not entry.resolve().is_relative_to(root):
                    problems.append(f"{rel}: registry file escapes the repository root")
                continue
            problems.append(
                f"{rel}: unexpected entry directly under skills/; only skill "
                f"directories and {sorted(SKILLS_REGISTRY_FILES)} are allowed"
            )
            continue
        if not entry.is_dir():
            problems.append(f"{rel}: special entry is not allowed under skills/")
            continue
        if not entry.resolve().is_relative_to(root):
            problems.append(f"{rel}: skill directory escapes the repository root")
            continue
        skill_dirs.append(entry)
    return skill_dirs, problems


def validate_repository(root: Path = common.ROOT) -> list[str]:
    """Validate all skills for package inventory and security boundaries."""
    root = root.resolve()
    skills_dir = root / "skills"
    if not skills_dir.is_dir():
        return ["skills/ directory is missing"]
    skill_dirs, problems = _discover_skill_dirs(skills_dir, root)
    if not skill_dirs and not problems:
        return ["no skill directories found"]
    for skill_dir in skill_dirs:
        problems.extend(_check_skill_package(skill_dir, root))
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=common.ROOT, help="Repository root")
    args = parser.parse_args(argv)
    problems = validate_repository(args.root.resolve())
    for problem in problems:
        print(f"ERROR {problem}")
    print(f"skill security validation: {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
