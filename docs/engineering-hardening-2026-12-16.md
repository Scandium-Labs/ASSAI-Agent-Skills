# Engineering Hardening Report — 2026-12-16 (Historical Record)

Branch: `development/v0.2-foundation`
Baseline commit: `8186e73` on `main`
Status: Historical record. The harness and behavioural workflow described here
were removed from ASSAI under D-024 (PR #2). This file is kept only as a dated
record of earlier work; it is not a current usage guide.
Scope: Phase 2 engineering hardening brief (workstreams 1 to 5). No new
skills, no fixture removal, no licence change, no held-out fixture exposure,
no change to skill status (`experimental`).

## Baseline

Environment: Python 3.13.9 on Linux. Existing checks before the change:
`validate_skills.py --strict`, `sync_shared.py --check`, `validate_examples.py`,
`check_links.py`, `scan_secrets.py`, and `pytest` passed on the baseline commit.

## Workstream Results

### 1. Runtime security

- `tests/harness/run_fixtures.py` now requires an explicit mode for a real run:
  `--sandbox-command` (wrapper prefix, runtime appended) or
  `--allow-unsandboxed` (trusted local runtime). The CLI exits with an error
  and the library raises `ValueError` without one.
- Every real run uses a restricted environment: `PATH`, locale, `TZ`, `TERM`,
  and workspace-local `HOME`, `TMPDIR`, and XDG paths. Other host variables
  are not inherited. `--allow-env KEY` passes named variables only.
- Every real run uses `--workspace DIR` or a fresh temporary workspace that is
  removed after the run (`--keep-workspace` keeps it). The temporary path is
  created under the system temp directory and used as `cwd`.
- Runtimes start in a new process group. On timeout the harness kills the
  whole group, not only the parent.
- Residual limits: the harness does not enforce OS isolation itself. Network,
  filesystem, memory, and credential limits depend on the `--sandbox-command`
  wrapper and were not verified by an OS-level test or penetration test. See
  `docs/security-hardening.md`.

### 2. Fixture validation and path safety

- Fixture IDs must match `^[a-z0-9]+(?:-[a-z0-9]+)*$` in both the validator
  and the harness. Valid existing fixture IDs are unchanged.
- The harness validates IDs again, rejects duplicates, resolves output paths,
  rejects paths that escape the output directory, refuses symlink destinations
  and non-regular files, and writes JSON atomically.
- Invalid ID tests cover traversal, absolute paths, slashes, uppercase,
  underscores, leading hyphen, and double hyphen. Symlink tests check that a
  target file is not overwritten.

### 3. Deterministic evaluation integrity

- A `deterministic` fixture with no non-empty `required_substrings` or
  `forbidden_substrings` is rejected by the validator and refused by the
  harness before any runtime call. Empty or non-string assertions are errors.
- Deterministic transcripts carry `judge_scope: literal-structural-check`.
- Human review fixtures remain `needs_review`. Non-zero exits and timeouts
  remain `execution_error` and never become `pass`.
- Summaries now include `status_counts`; tests check that summary entries,
  status counts, and transcript files agree.

### 4. Report integrity (removed before merge)

- The first draft of this change added `semantic_report_problems()` to
  `tools/validate_examples.py`, two report schema fields, and four
  semantic-invalid examples.
- That layer was removed before merge under D-023. ASSAI is a skill library and
  does not own evaluation-report validation; Scandium Eval owns that contract.
  The original schema example validation remains unchanged. The schema `$id`
  still uses the reserved `.example` namespace; changing it needs a controlled
  Scandium Labs domain and was not done here.

### 5. Verification

Commands executed after the changes:

| Command | Outcome |
| --- | --- |
| `python3 tools/validate_skills.py --strict` | `0 error(s), 0 warning(s)` |
| `python3 tools/sync_shared.py --check` | `sync check: 0 problem(s)` |
| `python3 tools/validate_examples.py` | `schema examples: 0 problem(s)` (after D-023 removal) |
| `python3 tools/check_links.py` | `link check: 0 problem(s)` |
| `python3 tools/scan_secrets.py` | `secret scan: 0 problem(s)` |
| `python3 -m pytest -o addopts="" -q` | see the current test output for the count |
| `python3 tests/harness/run_fixtures.py --dry-run --output out/harness-dry-check` | 15 dry-run fixtures per skill (60 total); temp output removed |
| `codespell` on all changed docs, schema, workflow, and code files | no findings |
| Held-out fixture load check via `load_fixtures` | 5 fixtures per skill, 20 total, all IDs valid |

Checks were re-run after D-023 and the CI cache fix; the project status record
at the time held the current results. Markdownlint was run later with
`npx markdownlint-cli2` and fixed two issues. No new real-runtime behavioural
runs were started, and no OS sandbox wrapper was executed against a real agent
runtime.

### Other correction (audit S-01)

- Corrected the Rule of Two attribution in `ai-security-assessment`: it is
  Meta's Agents Rule of Two, published 2025-10-31, not an OWASP rule. Updated
  `SKILL.md`, `references/owasp-llm-2026-mapping.md`, and
  `docs/references-freshness.md`. Checked the Meta AI blog page on
  2026-12-16.

## Changed Files

- `.github/workflows/behavioural.yml`, `.github/workflows/ci.yml`
- `CHANGELOG.md`, `PROJECT_SCOPE.md` (new)
- `docs/decisions.md`, `docs/references-freshness.md`
- `skills/ai-security-assessment/SKILL.md`
- `skills/ai-security-assessment/references/owasp-llm-2026-mapping.md`
- `tests/README.md`, `tests/compat.md`, `tests/harness/README.md`
- `tests/harness/run_fixtures.py`, `tests/test_harness.py`,
  `tests/test_validator.py`
- `tools/assai_common.py`, `tools/validate_skills.py`
- `docs/security-hardening.md` (new)
- `docs/engineering-hardening-2026-12-16.md` (new)

## Remaining Limitations and Blocked Tasks

- No independent security review of the harness or sandbox wrapper. The
  regression tests are not a penetration test.
- The harness does not enforce OS isolation by itself and does not set memory
  or process limits. Wrapper tests against a real runtime are pending.
- Existing 2026-12-16 runtime transcripts were made with the earlier harness,
  without an OS sandbox. They remain one-repeat, unreviewed evidence.
- No controlled no-skill baseline experiment, five-repeat runs, held-out Qwen
  Code run, independent human review, expert reference plans, hosted-model
  Inspect run, named reviewers, disclosure mailbox, branch protection, legal
  sign-off, or signed release. All skills remain `experimental`.
- NIST SP 2400-102 E2026 re-check is due after 2026-12-18.
