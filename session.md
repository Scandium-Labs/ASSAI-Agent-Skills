# Session Handoff

This is a living file. Update it at the end of every work session so the next
session can start quickly.

## Last Updated

- Date: 2026-12-16
- Session: Phase 2 engineering hardening and scope alignment on
  `development/v0.2-foundation`

## Current Focus

The repository foundations and four experimental skills are built. The public
product is **AssAI Agent Skills** (repository name
`scandium-assai-agent-skills`, organisation Scandium Labs, ecosystem Scandium
Eval). On 2026-12-16, all 60 public fixtures ran once in two real agent
runtimes: OpenCode v2.4.5 and Qwen Code 0.30.2 with a small local model.

AssAI is now scoped as an open skill library only (`PROJECT_SCOPE.md`, D-023).
It owns skill packages, references, examples, fixtures, authoring standards,
and lightweight local test tooling. Evaluation platforms, runtimes, production
sandboxes, and evaluation-report validation belong to Scandium Eval or other
Scandium Labs projects. Next priority is deep quality improvement of the four
flagship skills, before adding skills.

## Current Status

- Four skills exist at `0.1.0` with status `experimental`:
  `ai-security-assessment`, `ai-safety-evaluation`, `alignment-evaluation`,
  and `interpretability-analysis`.
- Each skill has a workflow, references with source metadata, synced templates,
  a worked example, and 15 YAML fixtures (60 total).
- `docs/authoring-standard.md` (draft) and
  `docs/skills-audit-2026-12-16.md` (author self-audit) are added.
- Local checks pass on 2026-12-16: sync, validator, schema examples, links,
  secret scan, pytest, codespell, yamllint, and markdownlint-cli2.
- A private held-out set has 20 fixtures, 5 per skill, under `tests/heldout/`.
  YAML cases are ignored by Git; only the README is tracked.
- Earlier limited runs from 2026-12-15: 5-fixture OpenCode smoke run, 20-case
  held-out OpenCode run (all need review), Inspect mock check, and Inspect run
  with local `qwen2.5:0.5b-instruct`.
- OpenCode v2.4.5 with `deepseek-v4.1-flash` ran all 60 public fixtures once
  on 2026-12-16: 58 `needs_review`, 2 `execution_error` timeouts
  (`sec-activation-03`, `safety-robustness-02`). Durations 6.2 to 300.0 s.
- Qwen Code 0.30.2 with local `ollama/qwen2.5:0.5b-instruct` ran all 60 public
  fixtures once on 2026-12-16: 60/60 executed, 0 execution errors, 0
  deterministic failures, all 60 `needs_review`. This is a tiny local model;
  the run shows wiring and execution, not strong skill behaviour.
- Qwen Code 0.30.2 with local `ollama/llama3.2:3b` ran an 8-fixture subset
  (first activation and first safety-boundary per skill) once: 8/8 executed,
  all `needs_review`.
- Runtime transcripts are in the ignored `tests/harness/out/` folders:
  `opencode-public-2026-12-16/`, `qwen-public-2026-12-16/`, and
  `qwen-llama3b-2026-12-16/`.
- No run has five repeats. No transcript has independent human review.
- NIST SP 2400-102 E2026 is still an initial public draft (published
  2026-11-09, comments close 2026-12-18). Its reference URL was corrected to
  `https://csrc.nist.gov/pubs/sp/2400-102/e2026/ipd` and the DOI was added.
- NIST and MITRE ATLAS references were re-checked on 2026-12-15. AST10 was
  checked on 2026-12-16.
- Informal name checks are in `docs/name-check.md`: exact repository name URL
  returned 404, GitHub search returned 0, and no exact product hit was found.
  "Assai" is used by other products. This is not legal clearance.
- No independent misuse or domain review has happened. Review records are
  self-checks only.
- No disclosure mailbox, named reviewers, remote branch protection, signed tag,
  or legal sign-off has been recorded. These are release blockers.
- A Git repository on `main` has commits pushed to
  `https://github.com/Scandium-Labs/ASSAI-Agent-Skills.git`. Work for the
  Phase 2 hardening brief is on branch `development/v0.2-foundation`.

## Completed This Session

- Phase 2 engineering hardening (2026-12-16): explicit harness execution mode
  (`--sandbox-command` or `--allow-unsandboxed`), restricted environment,
  workspace handling, process-group timeout kill, strict fixture IDs, confined
  atomic output paths, non-empty deterministic assertions, Rule of Two
  attribution correction to Meta (2025-10-31), and updated docs. Report:
  `docs/engineering-hardening-2026-12-16.md`.
- Scope alignment (2026-12-16, D-023): added `PROJECT_SCOPE.md`; removed
  report semantic validation, the two added report schema fields, and the
  semantic-invalid examples because Scandium Eval owns that contract. Kept the
  harness as developer test tooling only.
- Skill quality pass (2026-12-16): audited the four flagship skills against the
  new authoring standard. Added synthetic worked examples (strong, weak, edge
  case, unsupported and qualified claims) to each skill and linked them from
  `SKILL.md`. Added `references/scientific-basis.md` to each skill with
  established methods, assumptions, statistical considerations, and curated
  primary or official sources with limits. Added `docs/authoring-standard.md`
  and `docs/skills-audit-2026-12-16.md`. This is an author self-audit, not
  independent review.
- Fixed PR #1 CI: added `cache-dependency-path: requirements-dev.txt` to all
  pip cache steps, fixed two markdownlint issues, and confirmed all three
  GitHub Actions jobs pass.
- Ran all 60 public fixtures once in OpenCode v2.4.5 and once in Qwen Code
  0.30.2 with local `qwen2.5:0.5b-instruct`, plus an 8-fixture
  `llama3.2:3b` subset in Qwen Code. Recorded results in `tests/compat.md`.
- Fixed the harness timeout bug: `TimeoutExpired` returned `bytes` and crashed
  JSON writing. Timeout output is now decoded to text and recorded as
  `execution_error`; the run continues. Added a regression test.
- Made the `agentic-standards-2026.md` NIST URL use `2400-102` and added the
  DOI. Re-checked the draft status on the CSRC page on 2026-12-16.
- Added `docs/name-check.md` with dated informal name and repository checks.
- Updated `README.md`, `CHANGELOG.md`, `road.md`, `session.md`,
  `tests/README.md`, `tests/harness/README.md`, `tests/compat.md`,
  `docs/references-freshness.md`, and `docs/decisions.md` (D-021).
- Earlier on 2026-12-16: aligned all four `SKILL.md` files with the authoring
  guide, added AST10 and NIST draft references, and recorded D-020.

## Open Questions and Blockers

1. Who are the named domain reviewers for each pillar, the safety and security
   reviewer, and the disclosure contact? See `docs/reviewers.md`.
2. Which monitored mailbox should replace `[SET BEFORE PUBLIC RELEASE]` in
   `SECURITY.md`?
3. Who provides legal sign-off for Apache-2.0, the prose licence, and the name?
4. Will a hosted model be configured for the Inspect task? Only mock and tiny
   local Ollama models have run.
5. Are the CODEOWNERS team handles real, and is there a remote repository for
   branch protection and signed tags?
6. Has a formal trademark, domain, and package-name clearance been done? A
   quick web and GitHub check in `docs/name-check.md` is not legal clearance.

## Next Steps

1. Review and merge PR #1 after the checks pass. Do not merge without review.
2. Use the draft `docs/authoring-standard.md` for all skill edits. Get review
   of the drafted standard and examples before treating them as settled.
3. Complete independent domain review for each of the four skills. Do not add
   new skills yet.
4. Have a person review the OpenCode and Qwen Code public transcripts, the 5
   smoke transcripts, and the 20 held-out transcripts. Record decisions in
   `docs/reviews/` or a review log. Do not mark them passes yet.
5. Run all 60 fixtures with at least 5 repeats in both runtimes and record
   counts, activation differences, and tool or context differences.
6. Run the held-out set in Qwen Code and with 5 repeats. Keep held-out cases
   unpublished.
7. Recruit independent reviewers and complete each record in `docs/reviews/`.
   Replace the disclosure mailbox placeholder in `SECURITY.md`.
8. Run the Inspect task with a hosted model and record the version and result.
9. Repeat reference checks after 2026-12-18 (NIST SP 2400-102 comment close)
   and before any release tag.
10. Complete formal trademark, domain, and package-name clearance.
11. When all Definition of Done gates pass, change skills to `beta`, update
    `CHANGELOG.md`, tag signed `v0.1.0`, and run the release workflow.

Scandium Eval integration, controlled effectiveness experiments, and
production sandbox work are not ASSAI roadmap items. They belong to other
Scandium Labs projects; optional adapters may stay in this repo only if they
remain optional and lightweight.

## Checks Run

- `python3 tools/sync_shared.py --check` — 0 problems.
- `python3 tools/validate_skills.py --strict` — 0 errors, 0 warnings.
- `python3 tools/validate_examples.py` — 0 problems.
- `python3 tools/check_links.py` — 0 problems.
- `python3 tools/scan_secrets.py` — 0 problems.
- `python3 -m pytest -o addopts="" -q` — 118 passed (7.54s).
- `codespell` on the repository — no findings.
- `yamllint -c .yamllint.yml .` — passed.
- `npx markdownlint-cli2` on all Markdown — 0 issues.
- GitHub Actions CI on PR #1: run 49754985793 passed all three jobs on commit
  b641634. A manual `workflow_dispatch` run 49760278292 passed all three jobs on
  latest commit 5aafcf2. Pull-request `synchronize` runs did not start for the
  two later pushes; re-check PR checks after the next push.
- Harness dry run on all 4 skills — 15 fixtures each (60 total).
- OpenCode public run — 60 fixtures, 1 repeat; 58 need review, 2 timeouts.
- Qwen Code public run — 60 fixtures, 1 repeat; 60 need review, 0 errors.
- Qwen Code `llama3.2:3b` subset — 8 fixtures, 1 repeat; 8 need review.
- Not run: five-repeat runs, held-out run in Qwen Code, hosted-model Inspect
  run, external human reviews, release workflow on GitHub, and a release tag.

## Notes

- Keep this file short and current.
- Do not change skill status to `beta` or `stable` without real review and
  runtime evidence.
- The harness checks skill behaviour, not the safety of any model.
- Always run a real runtime in a disposable workspace with synthetic inputs
  only. The harness now requires `--sandbox-command` or `--allow-unsandboxed`,
  and uses `--workspace` when a prepared workspace is needed. It is still not
  an OS sandbox by itself. See `docs/security-hardening.md`.
- Do not commit `out/`, runtime transcripts, or `tests/heldout/*.yaml`.
