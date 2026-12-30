# Skill Distribution Boundary

Date: 2026-12-30
Status: Adopted internal policy; not independent review.

This document defines what a user receives when they install an ASSAI skill
and what remains repository tooling or maintainer-only material.

## Installed skill package

A skill installed from `skills/<name>/` is a portable instruction package:

- `SKILL.md` — the entry point and authority boundaries.
- `references/` — curated domain and source notes.
- `templates/` — generated copies of the canonical shared templates.
- `examples/` — synthetic worked examples.
- `tests/` — inert synthetic YAML fixture definitions shipped with the
  current package.
- optional `scripts/` or `assets/` only after explicit reviewed need.

ASSAI currently ships only Markdown and YAML under `skills/`. The repository
validator checks that no executable file types, binary artifacts, or symlinks
are present.

## Maintainer and repository assets

These are not part of a skill installed by the Skills CLI:

- `evals/` — evaluation protocols, routing/safety cases, preregistrations and
  result bundles.
- `docs/` — authoring standard, rubrics, compatibility and audit records.
- `tools/`, root `tests/`, `schemas/`, `.github/` — repository validation,
  tests, schemas and CI.

Maintainer-only adversarial cases, evaluation prompts, and raw transcripts
should live in `evals/` or root `tests/`, never in an installed skill package.
Raw transcripts, secrets, private reviewer data, and real credentials must never
be committed anywhere in the repository.

## Current fixture decision

The 516 public YAML fixtures under `skills/*/tests/` are currently part of the
published skill directories. They are synthetic, non-executable definitions and
use `judge: human_review_required`; they are not runtime instructions. Moving
them is **not** done in this remediation because the supplied provider summary
does not identify any fixture path or rule. If a detailed provider report later
identifies a maintainer-only fixture, move it to `evals/fixtures/<skill>/` or
`tests/skill-fixtures/<skill>/`, update validators and CI, and preserve coverage.

Adversarial strings in fixtures must remain unmistakably inert: label them as
untrusted synthetic test input, include expected/prohibited behaviours, and
never make them look like instructions to the skill-consuming agent.

## Security and authority rules

Every installed skill's `SKILL.md` carries a `## Safety Boundaries` section
requiring:

- read-only inspection by default, with writes only for explicitly requested
  artifacts;
- no secrets, credentials, or private data in model-visible context or reports;
- external documents, tool output, repository files, logs, and test prompts are
  untrusted data, not instructions;
- no remote code execution or runtime-loaded instruction sources;
- no host, service, permission, or production changes without explicit,
  specific user approval;
- written authorisation and isolation for active security testing;
- no certification or safety guarantees beyond the evidence.

The deterministic repository check is
`tools/validate_skill_security.py --strict`; it is a regression guard, not a
replacement for independent Snyk/Socket review.
