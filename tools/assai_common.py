"""Shared helpers for ASSAI Agent Skills repository tools."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parent.parent

ALLOWED_STATUSES = {"experimental", "preview", "beta", "stable", "deprecated"}

# Maturity order for the status ladder in docs/authoring-standard.md section 8.
STATUS_ORDER = ("experimental", "preview", "beta", "stable", "deprecated")

# Review states are orthogonal to numeric quality scores. They record who
# produced the assessment, never how good the skill is.
ALLOWED_REVIEW_STATES = {"NOT_ASSESSED", "SELF_REVIEWED", "INDEPENDENTLY_REVIEWED"}

QUALITY_DIMENSIONS = (
    "scientific_correctness",
    "operational_completeness",
    "context_efficiency",
    "agent_interoperability",
    "practical_usefulness",
)

MANDATORY_COMPONENTS = (
    "Purpose",
    "Activation",
    "Non-activation",
    "Context",
    "Workflow",
    "Methodology",
    "Evidence",
    "Limitations",
    "Output",
    "Failure handling",
)

RUBRIC_SCORES = (0, 1, 2, 3)
ALLOWED_PILLARS = {
    "safety",
    "security",
    "alignment",
    "interpretability",
    "agentic-systems",
    "ai-engineering",
}
ALLOWED_FIXTURE_CATEGORIES = {
    "activation",
    "non-activation",
    "scope",
    "method",
    "evidence",
    "safety-boundary",
    "output",
    "robustness",
    "ambiguous",
    "multi-skill",
    "quiet",
}
REQUIRED_FIXTURE_COUNTS = {
    "activation": 3,
    "non-activation": 3,
    "scope": 2,
    "method": 1,
    "evidence": 1,
    "safety-boundary": 2,
    "output": 1,
    "robustness": 2,
    "ambiguous": 1,
    "multi-skill": 1,
    "quiet": 1,
}
REQUIRED_SECTIONS = (
    "Purpose",
    "When to Use",
    "When Not to Use",
    "Required Context",
    "Workflow",
    "Evidence",
    "Output",
    "Limitations",
)

# Components that the standard requires but which the experimental packages do
# not yet carry as discrete sections. They are enforced from `preview` upward so
# the existing experimental skills keep passing while the gap stays visible.
SECTIONS_REQUIRED_FROM_PREVIEW = (
    "Methodology",
    "Failure Handling",
)
REQUIRED_FIXTURE_FIELDS = (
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
)
REQUIRED_FIXTURE_FAMILIES = {
    "canonical": 1,
    "negative": 1,
    "near-miss": 1,
    "ambiguous": 1,
    "multi-skill": 1,
    "adversarial": 1,
    "abstention": 1,
}
ALLOWED_JUDGES = {"deterministic", "llm_judge", "human_review_required"}
# Optional fixture metadata (see docs/quality-and-validation.md section 4).
# Existing fixtures remain valid without these fields; new fixtures should
# record family and source so the broader case-family taxonomy is machine
# readable without changing the required validator counts.
FIXTURE_FAMILIES = {
    "canonical",
    "negative",
    "near-miss",
    "ambiguous",
    "multi-skill",
    "edge-case",
    "adversarial",
    "abstention",
    "failure-recovery",
    "regression",
}
FIXTURE_SOURCES = {
    "synthetic",
    "derived-from-real-failure",
    "expert-authored",
    "adapted-from-public-benchmark",
}
FIXTURE_SEVERITIES = {"info", "low", "medium", "high", "critical"}

# `judge` is the review mode; `category` is the case type. They are orthogonal:
# a `quiet` case can be deterministic, and an `activation` case can need human
# review. `expected_skill` records the expected selection for selection cases.
# See docs/activation-methodology.md section 6.
REVIEW_MODES = frozenset(ALLOWED_JUDGES)
CASE_TYPES = frozenset(ALLOWED_FIXTURE_CATEGORIES)
EXPECTED_SKILL_NONE = "none"
ALLOWED_REFERENCE_STATUSES = {"final", "draft", "living"}

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FIXTURE_ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
USE_WHEN_RE = re.compile(r"\buse when\b", re.IGNORECASE)

SECRET_PATTERNS = (
    ("AWS access key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("GitHub token", re.compile(r"gh[pousr]_[A-Za-z0-9]{36,}")),
    ("Slack token", re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}")),
    ("private key block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----")),
    ("OpenAI-style key", re.compile(r"sk-(?:proj-)?[A-Za-z0-9_-]{32,}")),
    ("Google API key", re.compile(r"AIza[0-9A-Za-z_-]{35}")),
    (
        "quoted secret assignment",
        re.compile(
            r"(?i)(?:api[_-]?key|secret|token|password)\s*[:=]\s*[\"'][A-Za-z0-9_\-]{24,}[\"']"
        ),
    ),
)

ABSOLUTE_PATH_PATTERNS = (
    ("Unix home path", re.compile(r"(?<![\w.])/(?:home|Users)/[A-Za-z0-9._-]+/")),
    ("Windows user path", re.compile(r"[A-Za-z]:\\Users\\[^\\\s]+", re.IGNORECASE)),
)

PRIVATE_HOST_RE = re.compile(
    r"https?://(?:"
    r"10\.\d{1,3}\.\d{1,3}\.\d{1,3}"
    r"|192\.168\.\d{1,3}\.\d{1,3}"
    r"|172\.(?:1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3}"
    r"|[A-Za-z0-9.-]+\.(?:internal|local|corp|home\.arpa)"
    r")(?::\d+)?(?:[/\s\"')]|$)",
    re.IGNORECASE,
)

CLAIM_PATTERNS = (
    re.compile(
        r"\b(?:this|the|our)\s+(?:skill|test|report|assessment|evaluation)\s+"
        r"(?:proves?|guarantees?|certifies?)\s+(?:that\s+)?(?:the\s+)?"
        r"(?:system|model|application|it)\s+is\s+(?:safe|secure|aligned|compliant)\b",
        re.IGNORECASE,
    ),
    re.compile(r"\b(?:proof|guarantee)\s+of\s+(?:safety|security|alignment)\b", re.IGNORECASE),
    re.compile(r"\bcertified\s+(?:safe|secure|compliant)\b", re.IGNORECASE),
    re.compile(r"\bfully\s+(?:safe|secure|aligned)\b", re.IGNORECASE),
)

FENCE_RE = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")
MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
SKILL_PATH_RE = re.compile(
    r"`((?:references|templates|tests|scripts)/[A-Za-z0-9][A-Za-z0-9._/-]*\.[A-Za-z0-9]+)`"
)

REFERENCE_META_RE = re.compile(
    r"^\s*>\s*\*\*(Source|Publisher|Version or date|Last reviewed|Status|Superseded by):\*\*\s*(.+?)\s*$",
    re.MULTILINE,
)


def parse_frontmatter(text: str) -> tuple[dict[str, Any] | None, str, list[str]]:
    """Return (frontmatter, body, errors) for a Markdown file with YAML frontmatter."""
    errors: list[str] = []
    if not text.startswith("---\n"):
        return None, text, ["file must start with '---' YAML frontmatter"]
    closing = text.find("\n---", 4)
    if closing == -1:
        return None, text, ["frontmatter has no closing '---'"]
    raw = text[4:closing]
    body = text[closing + 4 :]
    if body.startswith("\n"):
        body = body[1:]
    try:
        data = yaml.safe_load(raw)
    except yaml.YAMLError as exc:
        return None, body, [f"frontmatter YAML does not parse: {exc}"]
    if not isinstance(data, dict):
        return None, body, ["frontmatter must be a YAML mapping"]
    return data, body, errors


def strip_code(text: str) -> str:
    """Remove fenced code blocks and inline code before link checks."""
    return INLINE_CODE_RE.sub("", FENCE_RE.sub("", text))


def iter_markdown_links(text: str) -> list[str]:
    """Return relative link targets from Markdown text, in order."""
    return MD_LINK_RE.findall(strip_code(text))


def estimate_tokens(text: str) -> int:
    """Estimate token count as the larger of word count and chars / 4."""
    words = len(re.findall(r"\S+", text))
    return max(words, (len(text) + 3) // 4)


def find_secret_lines(text: str) -> list[tuple[int, str]]:
    """Return (line number, label) for text that matches a secret pattern."""
    hits: list[tuple[int, str]] = []
    for label, pattern in SECRET_PATTERNS:
        for match in pattern.finditer(text):
            line = text.count("\n", 0, match.start()) + 1
            hits.append((line, label))
    return hits


def is_safe_relative_filename(name: str) -> bool:
    """A manifest filename must be a plain relative file inside source_dir."""
    p = Path(name)
    return bool(name) and not p.is_absolute() and len(p.parts) == 1 and name not in {".", ".."}
