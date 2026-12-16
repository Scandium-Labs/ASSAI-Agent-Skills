# Roadmap

This file shows the skills-only goal, current milestone, and next steps. Update
it when a milestone starts, changes, finishes, or is blocked.

Status values: `TODO`, `IN PROGRESS`, `DONE`, `BLOCKED`, `DROPPED`.

## Goal

Provide open, evidence-led Agent Skills for AI safety, security, alignment, and
interpretability. Each skill must work without a Scandium account. Results and
skills must state their limits and must not present a passing test as proof of
safety. ASSAI is a skill library, not an evaluation platform, runtime, or hosted
service; see [PROJECT_SCOPE.md](PROJECT_SCOPE.md) (D-023, D-024).

Do not compete on the number of skills. Compete on the quality of each skill.
New skills wait until the four existing skills meet the common quality standard.

## Milestones

| ID | Milestone | Status | Date | Notes |
| --- | --- | --- | --- | --- |
| M0 | Scope and engineering foundation | DONE | 2026-12-16 | Project boundaries, core validation tooling, four experimental skills, and merged PR #1 (`28294f6`). |
| M1 | Library architecture cleanup | DONE | 2026-12-16 | Scope-alignment work merged as `e714b9c`. Removed the fixture runner, behavioural workflow, Inspect adapter, toy model, and placeholder; recorded component ownership and the compatibility matrix. The original PR #2 record was destroyed when the repository was recreated to purge an unwanted co-author trailer. No independent reviewer is recorded. |
| M2 | Skill Quality Standard | IN PROGRESS | 2026-12-16 | PR #3 on `development/skill-quality-standard`: rubric, review template, activation methodology, and four-skill baseline audit. |
| M3 | Four flagship skill improvements | IN PROGRESS | 2026-12-16 | Safety skill improved first: methodology, failure handling, case taxonomy, and fixture coverage. Security, alignment, and interpretability remain. |
| M4 | Skill compatibility and effectiveness | TODO | TBD | Verify multiple agent environments and run reviewed skill-versus-baseline experiments through an external runner. |
| M5 | Independent review and beta | TODO | TBD | Obtain four domain reviews, revise skill packages, and publish permitted reviewer comments. |
| M6 | Public experimental library release | TODO | TBD | Provide clear installation, contribution, maintenance, and release notes with limits. |
| M7 | Catalogue expansion | TODO | TBD | Add a new specialist skill only for a genuine capability gap with a named maintainer and an RFC. |

## M0 — Scope and Engineering Foundation

- [x] Define the four-pillar identity and repository scope.
- [x] Add governance, contribution, safety, and responsible-use documents.
- [x] Add shared templates, glossary, severity scale, and template sync.
- [x] Add package validator, sync check, link check, secret scan, extra
      validators for illustrative output examples, skill generator, and release
      builder.
- [x] Add four flagship skills at `0.1.0`, status `experimental`, with
      references, worked examples, scientific-basis notes, and 15 fixtures each.
- [x] Add `PROJECT_SCOPE.md` and record D-023.
- [x] Merge PR #1 (`28294f6`) with CI passing.

## M1 — Library Architecture Cleanup (DONE)

- [x] Align `README.md`, `GUIDE.md`, `agents.md`, `road.md`, `CONTRIBUTING.md`,
      `session.md`, and the authoring standard with `PROJECT_SCOPE.md`.
- [x] Use the ASSAI brand and the repository name `ASSAI-Agent-Skills`
      consistently.
- [x] Record component ownership and disposition in
      `docs/component-disposition.md`.
- [x] Remove the general fixture runner, behavioural workflow, Inspect adapter,
      toy model, and empty placeholder folder from ASSAI.
- [x] Keep skill packages, references, templates, examples, fixtures, and
      lightweight library tools.
- [x] Move runtime compatibility records to `docs/compatibility/README.md` and
      add the required compatibility matrix.
- [x] Document verified installation paths and invocation methods only.
- [x] Update GitHub repository description and topics.
- [x] Merge the scope-alignment work. Merge commit `e714b9c`; content commit
      `5d171bf`. No independent reviewer is recorded, and the original pull
      request record no longer exists because the repository was recreated.

## M2 — Skill Quality Standard (PR #3, IN PROGRESS)

- [x] Operationalise the standard as a scoring rubric with a 0–3 scale,
      evidence requirements, and review states in
      `docs/skill-quality-rubric.md`.
- [x] Add a reusable skill review record in `docs/templates/skill-review.md`.
- [x] Define activation and non-activation cases, the confusion matrix,
      precision and recall, and undefined-denominator rules in
      `docs/activation-methodology.md`.
- [x] Assess all four skills against the ten mandatory components and the five
      quality dimensions in
      `docs/audits/skill-quality-baseline-2026-12-16.md`.
- [x] Make the new-skill generator produce a worked-example skeleton and
      preview-gated sections, and fail clearly when content is incomplete.
- [x] Fix the `preview` status so the documented maturity level is reachable.
- [x] Confirm all four experimental skills still pass the strict validator.
- [ ] Review and merge PR #3. Do not merge without review.

## M2 — Skill Quality Standard (PR #3)

- [ ] Review and adopt the ASSAI Skill Quality Standard in
      `docs/authoring-standard.md`, including the ten mandatory components and
      five quality dimensions.
- [ ] Define activation and non-activation expectations and how precision and
      recall are assessed.
- [ ] Make the new-skill generator produce the full standard skeleton,
      including a worked example, or fail clearly until one is supplied.
- [ ] Define reference and maintenance standards and maturity gates.
- [ ] Confirm all four skills can be assessed against one standard. Do not mark
      a requirement complete because the document exists.

## M3 — Four Flagship Skill Improvements (PR #4)

Improve one skill at a time. Preserve strong current boundaries.

- [x] `ai-safety-evaluation`: added a `Methodology` section (measurement
      targets, harm modelling, paired design, outcome definitions, statistics,
      human review, and when a method is invalid) and a `Failure Handling`
      section separating model, evaluator, and infrastructure failures. Added
      `ambiguous`, `multi-skill`, and `quiet` fixtures. Remaining: a multi-turn
      worked example and a safeguard-testing guide.
- [x] `ai-security-assessment`: added a `Methodology` section separating the six
      measurement targets (design intent, control configuration, control
      effectiveness, exploitability, detection, residual risk), evidence tiers,
      paired-case requirements, and when a method is invalid. Added a
      `Failure Handling` section separating assessor, harness, and system
      failure. Added `references/finding-quality-guide.md` (required elements,
      four evidence tiers, severity × confidence matrix) and wired it into
      `Evidence`. Added `ambiguous`, `multi-skill`, and `quiet` fixtures with
      `expected_skill`. Fixtures 15 → 18.
- [x] `alignment-evaluation`: added a `Methodology` section covering the
      construct-to-measurement problem (under- and over-operationalisation,
      proxy collapse), the five required elements of an operational definition,
      a table of constructs with what each measure is invalid for, the
      stated-intent / observed-answer / demonstrated-action separation, the five
      conditions for any deception test, and six confounds that manufacture
      false findings. Added a `Failure Handling` section with twelve situations.
      Added `references/operational-definitions.md` (worked construct
      conversions with what each gives up, proxy betrayal table, constructs this
      skill cannot operationalise, arc-length warning). Added `ambiguous`,
      `multi-skill`, and `quiet` fixtures with `expected_skill`; added an
      ambiguous case to the worked example. Fixtures 15 → 18. Remaining:
      instruction conflict examples, calibration examples, corrigibility
      examples as standalone worked cases.
- [x] `interpretability-analysis`: added a `Methodology` section covering the
      claim ceiling set by the weakest required link, three independent
      questions (decodability, causal role, generalisation), necessity versus
      sufficiency, off-target and broken-model artefacts, feature labels as
      hypotheses, access and checkpoint-mismatch ceilings, chain-of-thought as
      output, seven confounds, and six replication levels. Added a `Failure
      Handling` section with fourteen situations and the four-way separation of
      model behaviour, method artefact, evaluator error, and infrastructure
      failure. Added `references/replication-and-generalisation.md` (six
      replication levels, redundancy and double ablation, saturation, what
      replication cannot do). Moved the pathology, specificity-reading, and
      confound tables into the relevant existing references. Added `ambiguous`,
      `multi-skill`, and `quiet` fixtures with `expected_skill`, and an ambiguous
      case to the worked example. Fixtures 15 → 18. Remaining: instruction
      conflict and other method worked cases as standalone examples.

Acceptance: all four packages pass the common quality standard. Independent
review is still separate.

## M4 — Skill Compatibility and Effectiveness (PR #5)

- [x] Review the existing 60 public fixtures for coverage and correctness.
      Reviewed the current 108 public fixtures (six skills × 18): backfilled
      `expected_skill` on 63, made it required, required and generated the three
      newer activation case types in the validator and `new_skill.py` (fixtures
      15 → 18 in the generator), and corrected stale current-state docs.
      Record: `docs/audits/public-fixture-review-2026-12-16.md`
      (`SELF_REVIEWED`). Still open: human transcript review and deterministic
      fixtures.
- [ ] Have a person review representative OpenCode and Qwen Code transcripts.
- [ ] Add balanced positive and negative activation cases and
      instruction-following rubrics; measure precision and recall separately.
      Rubric and template added:
      `docs/instruction-following-rubric.md` and
      `docs/templates/transcript-review.md`. The primary selection set has
      three positives and four negatives per skill and is balanced for
      reporting, but no transcript has human review, so precision and recall
      remain unmeasured.
- [ ] Test Codex and Claude Code, plus selected later runtimes where useful.
- [ ] Run a three-condition pilot comparison through an external runner:
      baseline agent, generic guidance, and ASSAI skill. Protocol:
      `docs/pilot-protocol.md`. Not run; no external runner or human reviewer
      has been engaged.
- [x] Define the primary outcomes and reviewer blinding before the pilot. Review
      outputs without knowing the condition. Defined in
      `docs/pilot-protocol.md`: two co-primary outcomes
      (positive-case instruction-following success and negative-case
      false-activation rate), random condition codes, a hidden map, and
      scoring before unblinding.
- [ ] Set repetition and sample size from the experimental question and pilot.
      Do not treat five repeats of every fixture as automatically adequate.
      The protocol requires a one-repeat feasibility stage and a Stage 2
      sample-size calculation; no numbers are chosen yet.
- [ ] Expand to the held-out set without tuning the skill against its results.
- [ ] Record verified compatibility rows with discovery path, invocation,
      version, date, and limitations.

External runner: Scandium Eval or another approved runner may execute
experiments, score outputs, and store evidence. ASSAI owns test cases,
expected behaviour, and rubric definitions, and must remain usable without
Scandium Eval.

## M5 — Independent Review and Beta

- [ ] Recruit one independent subject-matter reviewer per pillar and name a
      safety and security reviewer and disclosure contact in
      `docs/reviewers.md`.
- [ ] Publish a monitored disclosure mailbox in `SECURITY.md`.
- [ ] Record written reviews in `docs/reviews/` with permission to publish.
- [ ] Publish reviewer comments and maintainer responses.
- [ ] Replace author self-check records with signed independent reviews.
- [ ] Move a skill to `beta` only when its own review and runtime gates pass.

## M6 — Public Experimental Library Release

- [ ] Record legal sign-off for the licence choice and complete formal
      trademark, domain, and package-name clearance before public or commercial
      launch. Informal name checks are not legal clearance.
- [ ] Confirm remote branch protection, required review, and signed tag policy.
- [ ] Re-check high-change references and exact framework editions.
- [ ] Tag the release, run the release workflow, and publish release notes with
      clear limits and maturity status.
- [ ] Do not describe the library or skills as scientifically validated or
      production-proven.

## M7 — Catalogue Expansion (PARTIALLY DONE, PROCESS DEVIATION RECORDED)

- [x] Added `app-security-audit` and `repository-security-audit` under the
      security pillar. Both ship at `0.1.0` `experimental` with 18 fixtures
      each, a `Methodology` section, a `Failure Handling` section, worked
      examples, and finding-quality references.
- [ ] **Not done as the process requires.** These two skills were added on
      direct instruction rather than through an RFC, and without a named
      maintainer. The remaining checklist items below still apply to any
      further expansion.
- [ ] Require an RFC, distinct problem statement, references, worked examples,
      skill-specific tests, and review before merge.
- [ ] Keep the 90-day reference freshness schedule.
- [ ] Consider a separate prose licence only with legal review.

## Risks and Blockers

| Item | Impact | Next action | Owner |
| --- | --- | --- | --- |
| No named domain reviewers | High; blocks beta | Recruit one reviewer per pillar | Maintainers |
| No disclosure mailbox | High; blocks release | Create and monitor a private channel | Maintainers |
| Runtime evidence unreviewed; Codex and Claude Code untested | High; no behavioural validation | Review transcripts and run external compatibility tests | Maintainers |
| References change | Medium; mappings age | 90-day review and release checks | Maintainers |
| Review gaps hidden by local checks | High; false confidence | Keep self-checks labelled, require signed records | Reviewers |
| Brand clearance not final | Medium; may block public or commercial use | Complete formal trademark, domain, and package checks | Maintainers |
