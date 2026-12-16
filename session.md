# Session Handoff

This is a living file. Update it at the end of every work session so the next
session can start quickly.

## Last Updated

- Date: 2026-12-16
- Session: Security pillar expansion — two new audit skills
- Branch: `development/security-pillar-expansion`

## Current Focus

Work is now on the per-skill quality improvements in M3. The quality standard
is merged on `main` (`431f156`), and each skill is improved in its own PR with
its own branch.

Completed so far: `ai-safety-evaluation` and `ai-security-assessment` in M3.
Two new security skills were added in this session: `app-security-audit` and
`repository-security-audit`, both `0.1.0` `experimental`. Remaining in M3:
`alignment-evaluation` and `interpretability-analysis`.

Both improved skills remain `0.1.0` `experimental`. Neither has an independent
domain review, and the quality audit is a `SELF_REVIEWED` author self-audit. It
is not an independent domain review and must not be cited as one.

## Repository History Note

The repository was **deleted and recreated on 2026-12-16** to purge an
unwanted automated co-author trailer that GitHub retained on the merged pull
request. Consequences the next session must know:

- **PR #1 and PR #2 no longer exist.** Their review history was destroyed.
- Merge commit `1af3db5` no longer exists. The scope-alignment work is present
  in history as `e714b9c` (merge) / `5d171bf` (content commit).
- All commit hashes from before the recreation changed. Any external reference
  to `372b24d`, `7ae4a1d`, `5ffa234`, `1af3db5`, or PR URLs `/pull/1` and
  `/pull/2` is dead. Do not reintroduce them.
- The PR #2 merge record was not independently reviewed; the GitHub record
  showed no reviewers.

## Current Status

- Four skills exist at `0.1.0` with status `experimental`:
  `ai-security-assessment`, `ai-safety-evaluation`, `alignment-evaluation`, and
  `interpretability-analysis`.
- Each skill has a workflow, references with source metadata, synced templates,
  a worked example, and 15 YAML fixtures (60 total).
- `docs/authoring-standard.md` is the adopted internal standard.
- `docs/skill-quality-rubric.md` operationalises it with a 0–3 scale, explicit
  evidence requirements, and separate review states.
- `docs/templates/skill-review.md` is the reusable review record.
- `docs/activation-methodology.md` defines activation cases, the confusion
  matrix, precision and recall, and the undefined-denominator rules.
- `docs/audits/skill-quality-baseline-2026-12-16.md` records the baseline.
- Local checks after PR #3 are recorded in the Verification section below. They
  pass only if recorded.
- A private held-out set has 20 fixtures, 5 per skill, under `tests/heldout/`.
  YAML cases are ignored by Git; only the README is tracked.
- No independent misuse or domain review has happened. Review records are
  self-checks only.

## Audit Findings (summary)

The baseline audit found the packages structurally sound but with real gaps.
Full detail is in `docs/audits/skill-quality-baseline-2026-12-16.md`.

- **A-01 (high):** no `SKILL.md` has a `## Methodology` section. Workflow is a
  sequence, not a justification of which methods are valid.
- **A-02 (medium):** failure handling exists but is buried in `Workflow` rather
  than being a discrete component.
- **A-03 (medium):** every fixture category sits at the exact validator
  minimum, so the suite is a compliance floor, not a designed test set.
- **A-04 (high):** all 60 fixtures are `human_review_required`. No deterministic
  case exists, so no automatic result is possible.
- **A-05 (high):** no `ambiguous`, `multi-skill`, or `quiet` cases exist, so
  precision and recall cannot be computed.
- **A-07/A-08 (medium):** the generator previously emitted no worked example
  and no incompleteness marker. Both are fixed in PR #3.
- **A-09:** `preview` was documented but rejected by the validator. Fixed.

All four skills score 2 on four dimensions and 1 on agent interoperability,
because no runtime transcript has ever been human reviewed.

## Completed This Session

- Merged quality-standard PR #1 as `431f156` and safety PR #2 as `917bea6`.
- Accepted the three activation case types the methodology defines:
  `ambiguous`, `multi-skill`, and `quiet` were documented in
  `docs/activation-methodology.md` but rejected by `ALLOWED_FIXTURE_CATEGORIES`.
- Added an optional `expected_skill` fixture field, validated for a single
  name, `none`, or a set. `none` may not be mixed with skill names.
- `ai-safety-evaluation`: added `## Methodology`, `## Failure Handling`, and
  `ambiguous` / `multi-skill` / `quiet` fixtures. 15 to 18.
- `ai-security-assessment`: added a `## Methodology` section separating six
  measurement targets (design intent, control configuration, control
  effectiveness, exploitability, detection, residual risk), with evidence tiers,
  paired-case requirements, sampling limits, and a list of methods that must not
  be used.
- `ai-security-assessment`: added a `## Failure Handling` section with eleven
  situations, separating assessor error, harness failure, and system behaviour.
- Added `ai-security-assessment/references/finding-quality-guide.md`: required
  finding elements, four evidence tiers, a severity × confidence matrix, the
  conditions that invalidate a finding, framing errors, and residual risk.
- `ai-security-assessment`: added `ambiguous`, `multi-skill`, and `quiet`
  fixtures with `expected_skill`. 15 to 18.
- Added validator tests for `expected_skill` acceptance and rejection.
- Added `app-security-audit` (application-code audit): `SKILL.md` with
  `Methodology` and `Failure Handling`, plus `failure-modes.md`,
  `abuse-cases.md`, `finding-quality.md`, `scope-and-sources.md`, a worked
  example, and 18 fixtures.
- Added `repository-security-audit` (CI/CD, supply chain, containers, IaC,
  repository settings): same section set, plus `audit-domains.md`,
  `supply-chain.md`, `finding-quality.md`, `scope-and-sources.md`, a worked
  example, and 18 fixtures.
- Registered both in `shared/sync-manifest.json`; templates synced.
- `docs/decisions.md` D-026 records the scope expansion, since these two audit
  general software rather than AI systems alone. `PROJECT_SCOPE.md` updated to
  match, so the scope file is not contradicted by the repository contents.
- Recorded in `road.md` M7 that the two skills were added on instruction rather
  than through the RFC and named-maintainer process that milestone requires.
- Added `docs/templates/skill-review.md`.
- Added `docs/activation-methodology.md`.
- Added `docs/audits/skill-quality-baseline-2026-12-16.md`.
- Added `preview` to `ALLOWED_STATUSES`, plus `STATUS_ORDER`,
  `ALLOWED_REVIEW_STATES`, `QUALITY_DIMENSIONS`, `MANDATORY_COMPONENTS`, and
  `RUBRIC_SCORES` in `tools/assai_common.py`.
- Added `SECTIONS_REQUIRED_FROM_PREVIEW` and enforced it in
  `tools/validate_skills.py`. The gate applies from `preview` upward, so the
  four experimental skills keep passing while the gap stays visible.
- Extended `tools/new_skill.py` to generate an explicitly incomplete worked
  example with `TODO` markers, a `## Methodology` skeleton, a
  `## Failure Handling` skeleton, and a link from `SKILL.md`.
- Added six generator and validator tests. Test count moved from 80 to 86.
- Fixed the broken Markdown table in `docs/references-freshness.md` that
  rendered the Meta "Rule of Two" row outside the table.
- Corrected stale PR #2 status and removed dead PR URLs from `session.md` and
  `road.md`.

## Open Questions and Blockers

1. Who are the named domain reviewers for each pillar, the safety and security
   reviewer, and the disclosure contact? See `docs/reviewers.md`.
2. Which monitored mailbox should replace `[SET BEFORE PUBLIC RELEASE]` in
   `SECURITY.md`?
3. Who provides legal sign-off for Apache-2.0, the prose licence, and the name?
4. Will a hosted model be configured for an external experiment? Only small
   local Ollama models have run.
5. The repository permissions dropped from admin to write during the
   recreation. The description and topics could not be restored. An
   organisation owner must restore them.
6. Has a formal trademark, domain, and package-name clearance been done?

## Next Steps

1. Review and merge the security PR on `development/ai-security-assessment-quality`.
2. PR: `alignment-evaluation` improvement, using the missing-methodology and
   ambiguity findings.
3. PR: `interpretability-analysis` improvement.
4. Library-wide: activation and runtime evidence with human transcript review
   (audit finding A-04 remains open for every skill).
5. Compatibility and effectiveness, with human transcript review.
6. Independent domain reviews.

## Verification (run on 2026-12-16 for the security PR)

- `python3 tools/validate_skills.py --strict`: 0 errors, 0 warnings
- `python3 tools/sync_shared.py --check`: 0 problem(s)
- `python3 tools/validate_examples.py`: 0 problem(s)
- `python3 tools/check_links.py`: 0 problem(s)
- `python3 tools/scan_secrets.py`: 0 problem(s)
- `python3 -m pytest`: 92 passed
- `skills-ref validate` for all six skills: valid
- `yamllint`, `codespell`, and `markdownlint-cli2`: pass

Not checked: any live agent runtime behaviour. No transcript has human review.
No independent domain review exists.
