# Roadmap

This file shows the goal, current phase, and what comes next. Update it when a
milestone starts, changes, finishes, or is blocked.

Status values: `TODO`, `IN PROGRESS`, `DONE`, `BLOCKED`, `DROPPED`.

## Goal

Provide open, evidence-led Agent Skills for AI safety, security, alignment, and
interpretability. Each skill must work without a Scandium account. Results and
skills must state their limits and must not present a passing test as proof of
safety. AssAI is a skill library, not an evaluation platform, runtime, or hosted
service; see `PROJECT_SCOPE.md` (D-023).

## Milestones

| ID | Milestone | Phase | Status | Date | Notes |
| --- | --- | --- | --- | --- | --- |
| M0 | Starter docs and project scope | Setup | DONE | 2026-12-15 | Scope defined by the supplied guide and build plan. |
| M1 | Phase 0 foundations | Phase 0 | DONE | 2026-12-15 | Governance, shared templates, schemas, tools, tests, CI, and skill generator are in the repo. Remote branch protection is not set up here. |
| M2 | Phase 1 four flagship skills | Phase 1 | DONE | 2026-12-15 | All four skills at `0.1.0` are `experimental`, with references and 15 fixtures each. |
| M3 | Phase 2 validation and interoperability | Phase 2 | IN PROGRESS | TBD | Harness, toy model, sample report, and Inspect adapter exist. One-repeat runs of all 60 public fixtures are done in OpenCode v2.4.5 and Qwen Code 0.30.2 (local small model), plus an 8-fixture local 3B subset in Qwen Code. A 5-fixture OpenCode smoke run, a 20-case held-out OpenCode run, an Inspect mock run, and an Inspect run with a local small model are also done. Five-repeat runs, expert comparison, hosted-model Inspect, and external review are pending. |
| M4 | Public v0.1.0 | Phase 2 | BLOCKED | TBD | Needs named reviewers, monitored disclosure mailbox, legal sign-off, external reviews, and at least two real runtime records. |
| M5 | Phase 3 community expansion and v0.2.0 | Phase 3 | TODO | TBD | Supporting skills need named maintainers and RFCs. |

## M0 — Starter Docs and Scope

- [x] Add `agents.md`, `session.md`, `road.md`, and `README.md`.
- [x] Replace placeholders with the AssAI Agent Skills guide and build plan.
- [x] Rename the public product to AssAI Agent Skills with repository name
      `scandium-assai-agent-skills`.
- [ ] Complete formal trademark, domain, and package-name clearance before
      public or commercial launch. A quick web check is not legal clearance.

## M1 — Phase 0 Foundations

- [x] Governance docs: README, GUIDE, CONTRIBUTING, CODE_OF_CONDUCT, SECURITY,
      GOVERNANCE, RESPONSIBLE_USE, CODEOWNERS.
- [x] Apache-2.0 LICENSE and DCO contribution terms.
- [x] Shared evaluation plan, threat model, authorisation checklist, experiment
      record, findings register, and report templates.
- [x] Glossary and severity-confidence scale.
- [x] Report and finding JSON Schemas with valid and invalid examples as skill
      output templates. Semantic evaluation-report validation belongs to
      Scandium Eval (D-023).
- [x] Add `PROJECT_SCOPE.md` with in-scope and out-of-scope boundaries
      (2026-12-16).
- [x] Validator, sync tool, link checker, example validator, skill generator.
- [x] CI workflows for lint, validate, unit tests, behavioural runs, and
      releases.
- [ ] Remote repository setup: branch protection, required CODEOWNERS review,
      signed tag policy, real team handles. (Not possible in this folder.)

## M2 — Phase 1 Four Flagship Skills

- [x] `ai-security-assessment` with six references and 15 fixtures.
- [x] `ai-safety-evaluation` with five references and 15 fixtures.
- [x] `alignment-evaluation` with five references and 15 fixtures.
- [x] `interpretability-analysis` with six references and 15 fixtures.
- [x] Shared templates synced into each skill, with drift check.
- [x] Self content-gate checks recorded in `docs/reviews/`.
- [x] OWASP LLM 2026 and OWASP Agentic 2026 mappings checked on 2026-12-15.
- [ ] Independent misuse review for each skill.
- [ ] Domain review for each skill.

## M3 — Phase 2 Validation and Interoperability

- [x] Fixture format and harness with dry-run, transcripts, and counts.
- [x] Harness hardening (2026-12-16): explicit sandbox or unsandboxed mode,
      restricted environment, workspace, process-group cleanup, safe fixture
      IDs, output confinement, and non-empty deterministic assertions. This is
      developer test tooling only. See `docs/security-hardening.md`.
- [x] Remove evaluation-report semantic validation from this repository
      (2026-12-16, D-023). Scandium Eval owns that contract.
- [x] Audit the four flagship skills for purpose, activation, workflow,
      references, examples, limitations, and compatibility. Author self-audit
      recorded in `docs/skills-audit-2026-12-16.md`; independent review is still
      pending.
- [x] Publish a draft common skill authoring standard in
      `docs/authoring-standard.md`; external review is still pending.
- [x] Correct the Rule of Two attribution to Meta (2025-10-31) in the security
      skill and OWASP LLM mapping.
- [x] Local toy model with a synthetic canary and local sink.
- [x] Synthetic system and sample report in JSON and Markdown.
- [x] Optional Inspect adapter with deterministic canary scorer.
- [x] `tests/compat.md` compatibility record.
- [x] Run a limited OpenCode smoke subset (5 security fixtures, 1 repeat).
      All 5 executed; all need human review.
- [x] Run all 60 public fixtures once in OpenCode v2.4.5 with
      `deepseek-v4.1-flash` (58 need human review; 2 timeout execution errors).
- [x] Run all 60 public fixtures once in a second real runtime, Qwen Code
      0.30.2 with local `qwen2.5:0.5b-instruct` (60/60 executed; all need
      human review). The small local model limits what this shows.
- [x] Run an 8-fixture subset in Qwen Code with local `llama3.2:3b`
      (8/8 executed; all need human review).
- [ ] Run all 60 fixtures in two real agent runtimes, five repeats each. The
      full requirement is still open; the 2026-12-16 runs use 1 repeat.
- [ ] Record activation, tool, and context differences in a structured
      comparison. Runtime notes are in `tests/compat.md`.
- [ ] Review all public and the 20 held-out OpenCode transcripts and record
      decisions.
- [ ] Create three to five expert-reviewed reference plans per pillar.
- [ ] Compare skill-generated plans against the reference plans on a rubric.
- [x] Run the Inspect adapter wiring check with `mockllm/model` (0.3.297;
      2 samples; accuracy 1.000).
- [x] Run the Inspect adapter end to end with a real local model
      (`ollama/qwen2.5:0.5b-instruct`, 2 samples, accuracy 1.000). This is a
      tiny local model, not a hosted-model result.
- [ ] Run the Inspect adapter with a hosted model.
- [x] Run the private held-out set in one real runtime (OpenCode, 20 cases,
      1 repeat each: 20/20 executed, all need human review).
- [ ] Recruit external reviewers (at least one per pillar) and publish their
      comments and responses.
- [x] Create a private held-out fixture set (`tests/heldout/`, 20 cases,
      ignored by Git). Keep it out of public releases.

## M4 — Public v0.1.0

- [ ] Name maintainers, domain reviewers, safety reviewer, and disclosure
      contact in `docs/reviewers.md`.
- [ ] Publish a monitored disclosure mailbox in `SECURITY.md`.
- [ ] Record legal sign-off for the licence choice.
- [ ] Replace self-check review records with signed reviews.
- [x] Re-check high-change references and record changes (done 2026-12-15;
      NIST SP 2400-102 re-checked 2026-12-16 with corrected URL and DOI; repeat
      before the actual tag).
- [x] Record informal name and repository checks in `docs/name-check.md`
      (2026-12-16). This is not legal clearance.
- [ ] Move all four skills to `beta` when their Definition of Done gates pass.
- [ ] Pass full local and CI checks.
- [ ] Tag signed `v0.1.0` and run the release workflow.
- [ ] Publish release notes with clear limits.
- [ ] Complete formal trademark and package-name clearance and confirm the
      GitHub organisation and repository name.

## M5 — Phase 3 Community and v0.2.0

- [ ] Add `evidence-review-and-reporting` with a named maintainer.
- [ ] Add `evaluation-design-review` with a named maintainer.
- [ ] Add `ai-risk-mapping` with a named maintainer.
- [ ] Add `ai-red-team-planning` with a named maintainer.
- [ ] Introduce an RFC review process for new protocols and benchmark ideas.
- [ ] Publish sample reports from synthetic or approved data only.
- [ ] Keep the 90-day reference freshness review schedule.

## Backlog

- Add more held-out fixtures.
- Add a worked causal intervention example with synthetic outputs.
- Consider a separate prose licence with legal review.
- Add a second optional adapter only if it stays optional and tested.

## Risks and Blockers

| Item | Impact | Next action | Owner |
| --- | --- | --- | --- |
| No named domain reviewers | High; blocks beta and v0.1.0 | Recruit one reviewer per pillar | Maintainers |
| No disclosure mailbox | High; blocks release | Create and monitor a private channel | Maintainers |
| Only 1-repeat runtime runs; no human review | High; skills stay experimental | Run 5 repeats, review transcripts, and record decisions | Maintainers |
| References change | Medium; mappings age | 90-day review and release checks | Maintainers |
| Review gaps hidden by local checks | High; false confidence | Keep self-checks labelled, require signed records | Reviewers |
| Inspect not run | Medium; adapter may drift | Test with pinned Inspect version | Maintainer |
| Brand clearance not final | Medium; may block public or commercial use | Complete formal trademark, domain, and package checks | Maintainers |
