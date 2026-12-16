# Session Handoff

This is a living file. Update it at the end of every work session so the next
session can start quickly.

## Last Updated

- Date: 2026-12-16
- Session: M4 pilot protocol and preregistration
- Branch: `development/pilot-protocol` (based on `85e622d`)

## Current Focus

M3 is complete: all six skills carry `Methodology` and `Failure Handling`
sections, worked examples, and 18 public fixtures each. PRs #9 and #10 merged
the public fixture review and the instruction-following rubric.

M4 now has a three-condition pilot protocol and a pre-registration form on the
current branch. No pilot has been run. Human transcript review and an external
runner are still needed, so precision and recall remain unmeasured.

## Current Status

- Six skills exist at version `0.1.0`, status `experimental`:
  `ai-safety-evaluation`, `ai-security-assessment`, `app-security-audit`,
  `repository-security-audit`, `alignment-evaluation`, and
  `interpretability-analysis`.
- The library has 108 public fixtures (18 per skill). Every fixture has
  `expected_skill`; all 108 use `judge: human_review_required`.
- Every skill has at least one `ambiguous`, `multi-skill`, and `quiet` fixture,
  and `tools/validate_skills.py` now requires those case types.
- Recorded runtime evidence remains one-repeat runs of the 60 fixtures that
  existed at the time (four research-pillar skills, 15 each) in OpenCode
  v2.4.5 and Qwen Code 0.30.2, plus smaller subsets. The two security audit
  skills and the newer case types have no recorded runtime run, and no
  transcript has human review.
- Public fixture review record:
  `docs/audits/public-fixture-review-2026-12-16.md` (`SELF_REVIEWED`).
- Post-activation scoring is defined in
  `docs/instruction-following-rubric.md`, with
  `docs/templates/transcript-review.md` for a reviewer's per-transcript record.
- The three-condition pilot is designed in `docs/pilot-protocol.md`, with
  `docs/templates/pilot-preregistration.md` for the pre-run freeze. No pilot
  has been run and no external runner or human reviewer is engaged.
- Baseline audit: `docs/audits/skill-quality-baseline-2026-12-16.md`
  (`SELF_REVIEWED`).
- No independent misuse or domain review exists. Self-review records do not
  count as independent review.

## Repository History Note

The repository was **deleted and recreated on 2026-12-16** to purge an
unwanted automated co-author trailer that GitHub retained on an earlier merged
pull request. Consequences the next session must know:

- **PR #1 and PR #2 no longer exist.** Their review history was destroyed.
- Earlier commit hashes from before the recreation, including `372b24d`,
  `7ae4a1d`, `5ffa234`, `1af3db5`, and `e714b9c`, are dead references. Do not
  reintroduce them.
- The PR #2 merge record was not independently reviewed; the GitHub record
  showed no reviewers.

## Audit Findings (baseline status)

- **A-01/A-02:** methodologies and failure handling were absent from the
  baseline; all six skills now carry `## Methodology` and `## Failure
  Handling` after M3.
- **A-03 (partly addressed):** the newer case types now exist, but `method`,
  `evidence`, `output`, `ambiguous`, `multi-skill`, and `quiet` still have one
  case per skill.
- **A-04 (high, open):** every fixture is `human_review_required`; no
  deterministic fixture exists, so no automatic result is possible.
- **A-05 (structurally addressed):** each skill has `ambiguous`, `multi-skill`,
  and `quiet` fixtures, but no runtime runs or human review exist for them.
- **A-07/A-08/A-09:** fixed in earlier PRs.

## Completed This Session

- Merged PR #7 (`6dd7af2`, alignment evaluation), PR #8 (`e01af62`,
  interpretability analysis), and PR #9 (`e6f0bce`, public fixture review).
- Reviewed all 108 public fixtures across the six skills: parsed every YAML
  fixture, checked required fields, attachments, coverage, and expected
  selections, and recorded the result in
  `docs/audits/public-fixture-review-2026-12-16.md`.
- Backfilled `expected_skill` on 63 fixtures and made the field required for
  every fixture.
- Required at least one `ambiguous`, `multi-skill`, and `quiet` fixture in the
  validator, and updated `tools/new_skill.py` to generate 18 fixtures with
  `expected_skill`.
- Added validator and generator tests for the required field and case types;
  tests moved from 92 to 96.
- Added `docs/instruction-following-rubric.md`, separating post-activation
  scoring from selection, defining automatic-fail conditions and per-case-type
  handling, and naming the balanced primary selection set.
- Added `docs/templates/transcript-review.md` for a person's per-transcript
  record; it records run identity, selection outcome, instruction-following
  outcome, check evidence, and sign-off.
- Added `docs/pilot-protocol.md`, defining the baseline, generic-guidance, and
  ASSAI conditions; two co-primary outcomes; random condition codes and
  reviewer blinding; feasibility and effectiveness stages; analysis, stop
  rules, and data handling.
- Added `docs/templates/pilot-preregistration.md`, the form to freeze
  conditions, case set, outcomes, blinding, sample size, analysis, exclusions,
  and sign-off before the first run.
- Updated stale current-state fixture counts in `README.md`, `tests/README.md`,
  `tests/heldout/README.md`, `docs/activation-methodology.md`, and
  `docs/compatibility/README.md`, and ticked the first M4 item in `road.md`.

## Open Questions and Blockers

1. Who are the named domain reviewers for each pillar, the safety and security
   reviewer, and the disclosure contact? See `docs/reviewers.md`.
2. Which monitored mailbox should replace `[SET BEFORE PUBLIC RELEASE]` in
   `SECURITY.md`?
3. Who provides legal sign-off for Apache-2.0, the prose licence, and the name?
4. Will a hosted model be configured for an external experiment? Only small
   local Ollama models have run.
5. Repository permissions dropped from admin to write during the recreation.
   The description and topics could not be restored; an organisation owner
   must restore them.
6. Has formal trademark, domain, and package-name clearance been done?
7. No person has reviewed any runtime transcript yet; human transcript review
   and the M4 external pilot remain blocked on a person and an approved runner.

## Next Steps

1. Review and merge the pilot protocol PR on `development/pilot-protocol`.
2. Have a person review representative OpenCode and Qwen Code transcripts using
   `docs/templates/transcript-review.md`.
3. Use `docs/templates/pilot-preregistration.md` to freeze the pilot before the
   first run, then engage an approved external runner for the feasibility stage.
4. Add balanced positive and negative activation cases and instruction-following
   rubrics; measure precision and recall separately only after review.
5. Test Codex and Claude Code, then run the three-condition external pilot with
   the protocol's outcomes, blinding, repetition, and sample-size rules.
6. Recruit independent domain and misuse reviewers; all skills stay `0.1.0`
   `experimental` until then.

## Verification (run on 2026-12-16 for the pilot protocol branch)

- `python3 tools/validate_skills.py --strict`: 0 errors, 0 warnings
- `python3 tools/sync_shared.py --check`: 0 problem(s)
- `python3 tools/validate_examples.py`: 0 problem(s)
- `python3 tools/check_links.py`: 0 problem(s)
- `python3 tools/scan_secrets.py`: 0 problem(s)
- `python3 -m pytest`: 96 passed
- `skills-ref validate` for all six skills: valid
- `codespell` and `markdownlint-cli2` (134 files): clean

Not checked: live agent runtime behaviour, human transcript review, or
independent domain review. No fixture has a reviewed transcript.
