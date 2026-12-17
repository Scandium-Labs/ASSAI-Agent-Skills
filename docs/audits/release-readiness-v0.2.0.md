# Release Readiness Audit v0.2.0 — 2026-12-17

Status: **SELF_REVIEWED**. Maintainer self-audit and maintainer-reported review;
this is **not** an independent domain review or a certification.

Scope: the `v0.2.0` library release containing all twenty-eight skills at skill
version `0.1.0`.

## Snapshot

| Item | State |
| --- | --- |
| Repository release | `v0.2.0`, 2026-12-17 |
| Skill packages | 28 across 6 domains, all version `0.1.0`, status `experimental` |
| Public fixtures | 516 |
| Reference files | 125 |
| Example files | 44 |
| Shared templates | 6 standard + 12 harness engineering templates |
| Licence | Apache-2.0 |

## Checks

| Check | Result |
| --- | --- |
| `python3 -m pytest` | 99 passed |
| `tools/validate_skills.py --strict` | 0 errors, 0 warnings |
| `tools/sync_shared.py --check` | 0 problems |
| `tools/validate_examples.py` | 0 problems |
| `tools/check_links.py` | 0 problems |
| `tools/scan_secrets.py` | 0 problems |
| `skills-ref validate` × 28 | all valid |
| codespell / markdownlint | clean (434 files) |
| `skills.sh.json` | valid JSON, 28 unique skills |

## Distribution

- `npx skills add Scandium-Labs/ASSAI-Agent-Skills --list` discovers all 28 skills.
- Curated collection installs verified:
  - Security: 8 skills
  - Research: 12 skills
  - AI Engineering: 6 skills
  - Agentic Systems: 2 skills
- README lists all 28 skills, individual install commands, collections, badge,
  and supported agents.

## Review and evidence

- Maintainer transcript review reported complete on 2026-12-17; review notes and
  transcripts stay in restricted local storage.
- Qwen Code 0.30.3 local-model activation smoke: 15/15 expansion skills executed
  with no timeouts; recorded as unreviewed runtime wiring evidence.
- Reported working runtimes: OpenCode, Claude Code, Codex, Gemini CLI, Cursor.
- OpenCode and Qwen Code run history, audit-skill smoke runs, the bwrap wiring
  check, and the new-skill activation smoke record are retained in
  `docs/compatibility/README.md`.

## Verdict

The repository is ready for the `v0.2.0` release: all static checks, tests,
official skill validation, catalogue checks, distribution checks, and quality
baselines pass. The release remains the maintainer-reviewed experimental
collection; independent external domain review is managed outside this public
repository.
