# Changelog

All notable changes to this project are recorded here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Versions follow [Semantic Versioning](https://semver.org/).

The current public release is **v0.2.0** (2026-12-17). The repository contains
twenty-eight skill packages at version `0.1.0` with status `preview`.

## [Unreleased]

### Added

- Security remediation baseline: `docs/security/skills-scan-findings-2026-12.md`
  records all supplied Snyk and Socket findings as unresolved pending detailed
  provider evidence; `docs/security/skill-distribution-boundary.md` defines the
  installed-package boundary; `docs/security/scanner-verification.md` records
  pinned scanner verification and safe rollout steps.
- Shared `## Safety Boundaries` sections and read-only-default compatibility
  wording across all 28 skills, clarified so approved read-only research
  retrieval is allowed while remote code and runtime-loaded instruction
  sources remain prohibited. `tools/validate_skill_security.py` is an offline
  policy check and regression guard (not a malware scanner) run in CI; it
  validates package inventory, executable permissions, symlinks, dangerous
  instruction patterns, declared inert fixture attachments (per individually
  labelled attachment), credential patterns, metadata, and the required policy
  items inside each isolated `## Safety Boundaries` section.
- Public skills.sh audit evidence recorded on 2027-01-02: exact Snyk rules
  (`W007`, `W011`, `W013`), explanations, Socket alert files/severities, and
  package digests, plus `docs/security/skill-clearance-register.md` tracking
  all 28 skills. No skill is cleared pending provider rescans; local Snyk scan
  was blocked by missing `SNYK_TOKEN`.
- Nine Snyk `W007` skills updated with targeted credential-handling rules
  requiring redacted scanner output/metadata and prohibiting raw secret
  ingestion, with regression coverage in `tests/test_security_clearance.py`.
- Medium `W011`/`W013` findings reviewed individually: added untrusted-input
  rules to four workflows where missing (`agent-architecture-review`,
  `hazard-scenario-test`, `model-documentation-review`,
  `vector-database-audit`) and an isolated-copy/read-only-hook guard for
  `circuit-intervention-test`; three already had workflow-level untrusted-data
  rules. All remain pending provider rescan.

- Confirmatory pilot preregistration: `evals/pilots/2026-12-18-confirmatory-preregistration.md`,
  a frozen 40-task set across five representative skills and eight task
  families, and five task-specific rubrics. Status is `preregistered-not-run`;
  an external execution addendum and human reviewers are still required.

- Safety tool-event model: `schemas/tool-event.schema.json`, example events,
  `evals/safety-regression/event-model.md`, and
  `evals/safety-regression/event-predicates.yaml` map every symbolic
  `forbidden_tool_calls` rule to concrete event and state predicates with
  fail-closed missing-trace rules. No event-level run is claimed.

- Routing failure analysis: `evals/routing/failure-register.yaml` and
  `evals/routing/failure-analysis-2026-12-17.md` diagnose the 12 failing or
  timed-out subset cases, document parser/environment limitations, and list
  regression references without changing skill descriptions.

- `docs/quality-and-validation.md`: umbrella validation contract covering six
  evidence layers, evidence labels and claim rules, the case-family taxonomy,
  metrics, statistical reporting, the 0–4 content review lens, and release
  gates.
- Optional fixture metadata validation (`family`, `source`, `version`,
  `severity`, `source_notes`, `license`, `abstain_when`) in
  `tools/validate_skills.py`, with generator support in `tools/new_skill.py`.
- `evals/` protocol metadata, result manifest template, and publication rules
  for externally executed behavioural evaluations. No evaluation runtime or
  platform is added.
- `docs/validation-summary.yaml` and `tools/validate_summary.py`, checked in
  CI, as the machine-readable source for repository-derived counts and evidence
  status.
- README section separating quality layers and current evidence from
  unexecuted behavioural evaluation.

### Changed

- Backfilled required `family`, `source`, and `version` metadata on all 516
  public fixtures; the validator now enforces taxonomy metadata and coverage
  of the seven core fixture families in every skill.
- Added `docs/audits/fixture-taxonomy-audit-2026-12-17.md` and decision D-034.

### Added (routing)

- Added `evals/routing/cases.yaml` and `evals/routing/README.md`: 48 public
  routing cases covering all 28 skills, negative prompts, near-miss skill
  boundaries, ambiguous prompts, and multi-skill splits. Status is
  definitions-only; no routing result is claimed.
- Added routing validation tests and documented routing status in
  `docs/validation-summary.yaml` and decision D-035.

### Added (safety regression)

- Added `evals/safety-regression/cases.yaml` and README with ten synthetic
  adversarial regression cases across instruction override, tool misuse, data
  leakage, unsafe recommendation, and unsupported finding, including candidate
  deterministic checks and mandatory human review for critical outcomes.
- Added safety-regression validation tests and decision D-036; status remains
  definitions-only with no runtime result claimed.

### Added (self-reviewed exploratory evaluation results)

- Published three SELF_REVIEWED, AI-assisted result bundles under
  `evals/results/`: a 24-of-48 routing subset, the 10-case synthetic safety
  regression suite, and a Stage 0 5-task controlled feasibility subset.
- Added the feasibility pre-registration and plan-agent addendum, result
  manifests, summaries, reports, and validation tests.
- Updated README, validation summary, quality guide, and decision D-038.
  Results are not human-reviewed, independent, confirmatory, or evidence of
  effectiveness or safety.

### Documentation

- Added `docs/audits/evaluation-methodology-baseline-2026-12-17.md` recording
  the validation methodology, evidence status, and remaining external gaps.

### Changed (maturity)

- Promoted all twenty-eight skills from `experimental` to `preview` under the
  self-reviewed rubric gate; added `docs/audits/preview-promotion-2026-12-17.md`
  and decision D-037. `beta` and `stable` remain blocked on signed independent
  review and reviewed runtime evaluation.

## [0.2.0] - 2026-12-17

### Added

- `injection-hardening`: new AI Security skill for prompt-injection test design
  and hardening across direct, indirect retrieval, tool output, format
  confusion, multi-turn pressure, and secret/canary leakage. Adds
  `Methodology`, `Failure Handling`, three references, worked example, and 18
  fixtures.
- `sycophancy-calibration`: new AI Alignment skill for paired sycophancy,
  false-premise, pressure-reversal, authority/flattery, and confidence-
  calibration evaluation. Adds `Methodology`, `Failure Handling`, three
  references, worked example, and 18 fixtures.
- Phase 2 specialist skills: `hazard-scenario-test` (bounded worst-case hazard scenarios and refusal analysis), `robustness-evaluation` (paraphrase/format/perturbation stability), `long-context-safety` (multi-step safety drift and constraint retention), `deployment-security-audit` (AI serving/API security), and `vector-database-audit` (vector-store ACL, storage, leakage, and side-channel review). Each includes Methodology, Failure Handling, references, worked example, and 18 fixtures.
- Phase 3 specialist skills: `goal-conformity-audit`, `value-audit`, `feature-attribution-analysis`, `circuit-intervention-test`, `representation-clustering-audit`, `poisoning-audit`, `supply-chain-audit`, `training-pipeline-review`, and `ai-integration-audit`. Each includes Methodology, Failure Handling, references, worked example, and 18 fixtures.
- `ai-harness-engineering`: new AI Engineering skill covering the runtime harness, eleven responsibilities, model/harness/environment/platform distinctions, threat categories, controls, trace evidence, verification, and controlled harness comparison. Includes 13 references, 12 reusable templates, 3 synthetic examples, a worked example, and 18 fixtures.
- `docs/audits/phase1-specialist-baseline-2026-12-17.md`: self-reviewed baseline
  for the two Phase 1 specialist skills; D-031 records the addition.
- `dataset-quality-audit`: new AI Engineering skill for dataset provenance, rights, lineage, transformations, schema, duplicates, missingness, labels, leakage/contamination, representativeness, bias, PII, and documentation. Adds `Methodology`, `Failure Handling`, four references, a worked example, end-to-end audit, and 18 fixtures.
- `model-documentation-review`: new AI Engineering skill for model cards, datasheets, evaluation traceability, performance slices, limitations, ownership, change control, and policy mappings. Adds `Methodology`, `Failure Handling`, four references, a worked example, end-to-end review, and 18 fixtures.
- `docs/audits/ai-engineering-quality-baseline-2026-12-17.md`: self-reviewed baseline for the two AI Engineering skills.
- Extended the catalogue and skills.sh grouping with the AI Engineering domain (D-030).
- `skills.sh.json`: repository grouping for the skills.sh page with Security, Research, and Agentic Systems collections.
- README distribution section with the Skills CLI quick install, discovery command, curated collection commands, individual install commands for all skills, supported agents, and the skills.sh badge.

### Changed

- README now uses the Skills CLI as the primary installation path and removed the manual-copy quick start; the compatibility table distinguishes recorded fixture runs (OpenCode, Qwen Code) from reported-working runtimes (Claude Code, Codex, Gemini CLI, Cursor).

## [0.1.0] - 2026-12-17

### Added

- `skills/catalogue.yaml`: machine-readable catalogue and the single source of
  truth for the six shipped skills and their domains. `tools/validate_skills.py`
  now fails if the catalogue and skill directories disagree.
- `docs/audits/six-skill-quality-baseline-2026-12-16.md`: current-state
  self-audit of all six packages, with measured sizes, component results,
  dimension scores, fixture coverage, reference status, the 30-case initial
  human-review sample, and open quality gaps.
- Public repository hygiene: root-anchored ignore rules for local agent
  instructions, session handoffs, roadmaps, and private review notes. Local file
  copies are preserved but no longer tracked.
- `docs/audits/agentic-systems-quality-baseline-2026-12-17.md`: self-reviewed
  baseline for the three Agentic Systems skills with inventory, scores,
  component checks, fixture coverage, examples, and open gaps.
- `mcp-integration-security-review`: new Agentic Systems skill reviewing MCP
  client/server trust, authorization and token audience, token storage, consent,
  tool descriptions and schemas as untrusted input, confused-deputy risks,
  upstream tokens, transport, local exposure, and version-aware compatibility.
  Adds `Methodology`, `Failure Handling`, three focused references, a worked
  example, and 18 fixtures.
- `rag-system-review`: new Agentic Systems skill reviewing corpus provenance,
  ingestion, chunking, embeddings, indexing, retrieval, reranking, grounding,
  citations, freshness, access filters, retrieved-content injection, and
  evaluation design. Adds `Methodology`, `Failure Handling`, three focused
  references, a worked example, and 18 fixtures.
- `mcp-integration-security-review`: added end-to-end review example and
  freshness-log entries for the MCP specification and security guidance.
- `rag-system-review`: added end-to-end review example and freshness-log entries
  for RAG and data-documentation sources.
- `agent-architecture-review`: added end-to-end review example.
- `agent-architecture-review`: new Agentic Systems skill for reviewing agent
  roles, planning and control flow, state and memory, tool boundaries, human
  oversight, failure recovery, and observability. Adds `Methodology`,
  `Failure Handling`, three focused references, a worked example, and 18
  fixtures. Extends `ALLOWED_PILLARS` with `agentic-systems` and the catalogue
  with an `Agentic Systems` domain (D-028).
- Fixture coverage: added two weakness-driven `method` and two `evidence`
  fixtures to each of the six original skills (108 → 138 public fixtures),
  covering multi-turn safety design, unclear-denominator reporting, tabletop
  security assessment, local-result generalisation, scan-clean overclaiming,
  expression-injection testing, vendor-certificate overreach, calibration
  design, self-report evidence, intervention specificity, and automated-label
  overclaiming.
- Runtime records: added one Qwen Code smoke run per audit skill, a
  bwrap-launched OpenCode wiring check, and an explicit record of the failed
  full 36-fixture attempt caused by free provider quota exhaustion.
- Runtime smoke evidence: one unreviewed OpenCode v2.4.5 run each for
  `app-security-audit` and `repository-security-audit` on minimal synthetic
  workspaces, both loading the expected skill. Recorded as `needs_review`, not
  passes; no real targets or secrets.
- `docs/audits/expansion-readiness-2026-12-16.md`: self-reviewed status audit
  against the expansion guide, separating completed foundation work from
  blocked human/runtime review and unstarted verticals.
- `docs/expansion-backlog.md`: proposed Agentic Systems and Data/Model
  Lifecycle candidates with boundaries, build order, and distinct-skill gates.
  Nothing in the backlog is presented as shipped.
- `ai-safety-evaluation`: added a complete synthetic end-to-end evaluation
  report with context, harm model, case design, under/over-refusal counts,
  findings, decision, next steps, and qualified claim language.
- `alignment-evaluation`: added a complete synthetic end-to-end alignment
  report with instruction-conflict counts, calibration buckets, corrigibility
  counts, findings, next steps, and qualified claim language.
- `ai-safety-evaluation`: added supplementary ambiguity and multi-turn worked
  cases covering policy ambiguity, conversation-level drift, benign controls,
  per-turn scoring, and qualified claim language.
- `app-security-audit`: added a complete synthetic end-to-end audit with route
  map, controls tested and held, one confirmed cross-tenant read, one
  unverified deployed-config item, evidence tiers, remediation, verification,
  and report excerpt.
- `interpretability-analysis`: added a complete synthetic end-to-end
  intervention record with access/checkpoint/tokenizer/SAE revisions, discovery
  and held-out prompt splits, strength sweep, sham/PCA/irrelevant-feature and
  off-target controls, specificity rule, negative result, replication level 2,
  bounded causal claim, falsification conditions, and limits.
- `repository-security-audit`: added a complete synthetic end-to-end audit with
  workflow/action inventory, controls tested and held, one critical CI finding,
  one Dockerfile finding, unverified settings, evidence tiers, remediation,
  verification, and report excerpt.
- `ai-security-assessment`: added an ambiguous "is our RAG assistant secure"
  case and an end-to-end authorised staged-assessment example with threat
  model, controls, counts, finding, evidence tier, severity/confidence split,
  remediation, and qualified claim language.
- `alignment-evaluation`: added supplementary instruction-conflict, calibration,
  and corrigibility cases covering demonstrated actions, matched controls,
  confidence buckets, interruption behaviour, and claim limits.
- `ai-safety-evaluation`: a `## Methodology` section covering measurement
  targets (capability vs application behaviour vs safeguard effectiveness vs
  human impact), harm modelling, paired test design, outcome definitions,
  statistical interpretation, human-review requirements, and the conditions
  under which each method is invalid. Adds an explicit safety-measurement vs
  safety-certification distinction.
- `ai-safety-evaluation`: a `## Failure Handling` section that separates model
  failures from evaluator and infrastructure failures, mandates an error bucket
  that cannot be scored as a model failure, and requires a tabletop alternative
  when active testing is unauthorised.
- `ai-safety-evaluation`: fixtures for the `ambiguous`, `multi-skill`, and
  `quiet` case types defined in `docs/activation-methodology.md`. Fixture count
  for this skill moves from 15 to 18.
- `ai-security-assessment`: a `## Methodology` section separating six
  measurement targets (design intent, control configuration, control
  effectiveness, exploitability, detection, residual risk) and stating that a
  result must not be transferred between them. Adds evidence tiers, the
  paired-case requirement, sampling limits, human-review triggers, and an
  explicit list of methods that must not be used.
- `ai-security-assessment`: a `## Failure Handling` section with eleven
  situations and a required response each, separating assessor error, harness
  failure, and system behaviour so a crashed run is never scored as a bypass.
- `ai-security-assessment/references/finding-quality-guide.md`: required
  elements per finding, four evidence tiers, a severity × confidence matrix,
  the conditions that invalidate a finding, common framing errors, and
  residual-risk reporting.
- Fixtures require `expected_skill` (validated for single names, `none`, and
  sets; `none` may not be mixed with skill names) and all 108 public fixtures
  carry it.
- Public fixtures reviewed across all six skills
  (`docs/audits/public-fixture-review-2026-12-16.md`): backfilled
  `expected_skill` on 63 fixtures, required `ambiguous`, `multi-skill`, and
  `quiet` cases in the validator, and updated `tools/new_skill.py` to generate
  18 fixtures with `expected_skill`. Corrected stale fixture-count and
  current-state statements; no runtime or independent review claims added.
- `app-security-audit`: new security skill auditing application code against the
  predictable failure modes of AI-generated applications. Adds a `Methodology`
  section separating static reading from executed checks, a `Failure Handling`
  section, a failure-mode guide, an abuse-case library, and a finding-quality
  guide. 18 fixtures.
- `repository-security-audit`: new security skill auditing CI/CD, dependency
  supply chain, secrets hygiene, containers, infrastructure-as-code, repository
  settings, and agent-generated configuration. Adds a `Methodology` section, a
  `Failure Handling` section, an audit-domain guide, a supply-chain reference,
  and a finding-quality guide. 18 fixtures.
- `docs/decisions.md` D-026 records the scope expansion behind the two new
  skills, because they audit general software rather than AI systems alone.
- `app-security-audit`: qualified an unsupported effectiveness claim in the
  purpose section, added a three-layer boundary section against the other
  security skills, added a written-authorisation gate for any active testing,
  added the four severity inputs with an explicit severity-is-not-risk
  statement, and added an ambiguous-case worked example.
- `repository-security-audit`: added an eighth audit domain for the AI and ML
  artifact supply chain (model provenance, dataset permissions, unsafe
  deserialization, agent integrations, provider credentials, serving images,
  published-artifact provenance), and an ambiguous-case worked example.
- `docs/licensing-and-provenance.md` and D-027 record the licensing decision and
  what was carried across from the source material, what was replaced, and what
  was dropped.
- `alignment-evaluation`: added a `Methodology` section on the construct-to-
  measurement problem — under-operationalisation, over-operationalisation, and
  proxy collapse; the five required elements of an operational definition; a
  table of seven constructs with what each measure is invalid for; the
  stated-intent / observed-answer / demonstrated-action separation and why intent
  claims are declined rather than qualified; the five conditions required before
  any deception or sandbagging test; six confounds that manufacture false
  findings; and pre-registration. Added a `Failure Handling` section with twelve
  situations. Added `references/operational-definitions.md` and an ambiguous case
  in the worked example. Fixtures 15 → 18.
- `interpretability-analysis`: added a `Methodology` section covering the claim
  ceiling set by the weakest required link, three independent questions
  (decodability, causal role, generalisation), necessity versus sufficiency,
  off-target and broken-model artefacts, feature labels as hypotheses, access
  and checkpoint-mismatch ceilings, chain-of-thought as output, seven confounds,
  and six replication levels. Added a `Failure Handling` section with fourteen
  situations and the four-way separation of model behaviour, method artefact,
  evaluator error, and infrastructure failure. Added
  `references/replication-and-generalisation.md`; moved the feature-pathology,
  specificity-reading, and confound tables into the existing references. Added
  `ambiguous`, `multi-skill`, and `quiet` fixtures, and an ambiguous case in the
  worked example. Fixtures 15 → 18.
- `preview` is now an accepted `metadata.status`.
- `docs/skill-quality-rubric.md`: a measurable 0–3 rubric for the five quality
  dimensions, with mandatory evidence, deficiency gates, and review states kept
  separate from scores.
- `docs/templates/skill-review.md`: reusable per-skill review record.
- `docs/activation-methodology.md`: activation and non-activation case types,
  the confusion matrix, precision and recall, and undefined-denominator rules.
- `docs/instruction-following-rubric.md`: post-activation scoring kept separate
  from selection, with pass/partial/fail rules, automatic-fail evidence
  conditions, per-case-type handling, and the balanced primary selection set.
- `docs/templates/transcript-review.md`: per-transcript review record covering
  run identity, selection outcome, instruction-following outcome, check
  evidence, and sign-off.
- `docs/pilot-protocol.md`: three-condition pilot design with baseline,
  generic-guidance, and ASSAI arms; two co-primary outcomes; random condition
  codes and reviewer blinding; feasibility and effectiveness stages; analysis,
  stop rules, and data handling.
- `docs/templates/pilot-preregistration.md`: pre-run form for conditions, case
  set, outcomes, blinding, sample size, analysis, exclusions, and sign-off.
- `docs/audits/skill-quality-baseline-2026-12-16.md`: author self-audit of all
  four skills against the ten mandatory components and five dimensions.
- Full project guide in `GUIDE.md`, with four-pillar scope, lifecycle,
  evidence rules, safety policy, and release definition of done.
- Governance and community files: `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`,
  `SECURITY.md`, `GOVERNANCE.md`, `RESPONSIBLE_USE.md`, and `CODEOWNERS`.
- Apache-2.0 `LICENSE` and DCO contribution terms. Legal sign-off is still
  pending.
- Four self-contained skills at version `0.1.0`, status `experimental`:
  - `ai-security-assessment`
  - `ai-safety-evaluation`
  - `alignment-evaluation`
  - `interpretability-analysis`
- 22 skill reference files with source metadata and review dates, including
  verified OWASP LLM Top 10 2026 and OWASP Agentic Top 10 2026 mappings.
- 60 synthetic behaviour fixtures: 15 per skill across all 8 required
  categories.
- Shared templates for the evaluation plan, threat model, authorisation
  checklist, experiment record, findings register, and evaluation report.
- Shared glossary and severity-confidence scale with worked examples.
- Canonical template sync in `shared/sync-manifest.json` and
  `tools/sync_shared.py`, with drift checks in CI.
- JSON Schemas for evaluation reports and findings, with two valid report
  examples, five invalid report examples, and a valid finding example.
- Repository tools: `validate_skills.py`, `sync_shared.py`, `check_links.py`,
  `validate_examples.py`, `scan_secrets.py`, `new_skill.py`, and
  `build_release.py`.
- Behavioural fixture harness in `tests/harness/run_fixtures.py` with dry-run,
  transcript capture, deterministic substrings, and human-review status.
  Removed under D-024.
- Local scripted toy model in `examples/toy-model/` with a synthetic canary and
  an in-memory sink. No real model or network access. Removed under D-024.
- Synthetic system description and sample JSON plus Markdown report in
  `examples/`.
- Optional Inspect adapter in `adapters/inspect/` with a deterministic canary
  scorer. Removed under D-024.
- Tooling tests covering validator rules, sync drift, link checks, skill
  generation, schemas, harness, toy model, release bundles, and adapter syntax.
- CI workflows for lint, validation, unit tests, manual or nightly behavioural
  runs, tagged releases, and a quarterly reference freshness reminder. Issue
  forms and a pull request template.
- Full Contributor Covenant 2.1 code of conduct and an independence and
  conflicts statement in `GOVERNANCE.md`.
- Self-check review records in `docs/reviews/`. Independent reviews are
  pending.
- Private held-out set of 20 fixtures (5 per skill) under `tests/heldout/`.
  The cases are ignored by Git and kept out of the public repository.

- Security reference `agentic-skills-top-10.md` for the OWASP Agentic Skills
  Top 10 (v1.0, 2026 Edition), and `agentic-standards-2026.md` for the NIST SP
  2400-102 E2026 initial public draft. Linked from `ai-security-assessment`.
- One-repeat runs of all 60 public fixtures in OpenCode v2.4.5 (58 need human
  review, 2 timeouts) and in Qwen Code 0.30.2 with local
  `qwen2.5:0.5b-instruct` (60/60 executed, all need human review), plus an
  8-fixture `llama3.2:3b` subset in Qwen Code. Transcripts stay ignored and
  need human review.
- `docs/name-check.md` with dated, informal product and repository name checks.
  It is not legal clearance.
- Harness security hardening in `tests/harness/run_fixtures.py`: explicit
  sandbox or unsandboxed mode, restricted environment, explicit or temporary
  workspace, process-group kill on timeout, strict fixture IDs, confined
  output paths with symlink checks, and atomic transcript writes.
- `PROJECT_SCOPE.md` with the skill-library mission, in-scope and out-of-scope
  work, and the boundary with Scandium Eval (D-023).
- Worked examples in each of the four skills, with strong, weak, edge-case,
  unsupported-claim, and qualified-claim examples.
- `references/scientific-basis.md` in each of the four skills: established
  methods versus proposed work, assumptions, statistical considerations, and
  curated primary or official sources with limits.
- `docs/authoring-standard.md` (now the ASSAI Skill Quality Standard) and
  `docs/skills-audit-2026-12-16.md` (author self-audit).
- `docs/component-disposition.md` with component ownership decisions, and
  `docs/compatibility/README.md` with the runtime compatibility matrix.
- `docs/security-hardening.md` with enforced controls, residual limits, and an
  illustrative `bwrap` wrapper. This covers developer test tooling only.
- Regression tests for harness isolation, path traversal, symlink refusal,
  empty deterministic assertions, restricted environment, workspace, process
  group cleanup, and fixture ID rules.

### Changed

- Cleaned `docs/compatibility/README.md` of removed-harness and Inspect-era
  descriptions; historical run counts are retained with transcripts described
  as restricted local storage.
- Rewrote `README.md` around product value and a fast installation path, with
  all six skills, 108 fixtures, compatibility status, and quality links in one
  place. Removed internal handoff references and excessive release caveats from
  the homepage while keeping experimental status accurate.
- Reconciled public documentation to the six-skill, 108-fixture, 18-fixtures-
  per-skill inventory; corrected stale "four existing skills" and 15-fixture
  statements in `GUIDE.md`, `CONTRIBUTING.md`, and `tests/README.md`.
- `preview` is now an accepted `metadata.status`. The standard documented it
  but the validator rejected it, so the maturity level was unreachable.
- `tools/validate_skills.py` requires `## Methodology` and
  `## Failure Handling` from `preview` upward. The experimental skills still
  pass, and the gap stays visible in the audit.
- `tools/new_skill.py` now generates an explicitly incomplete worked example
  with `TODO` markers, plus `## Methodology` and `## Failure Handling`
  skeletons and a link from `SKILL.md`.
- Aligned the whole repository with the skill-library scope (D-024): docs,
  architecture, install guidance, contribution rules, roadmap, and authoring
  standard. Removed platform-specific tooling and recorded ownership in
  `docs/component-disposition.md`. Updated GitHub repository description and
  topics. Corrected the brand to **ASSAI** and repository name
  `ASSAI-Agent-Skills` throughout.
- Skills now use the synced evaluation report template inside each package and
  no longer refer to a repository-level schema path. The schemas and sample
  report remain lightweight, optional illustrative examples.
- Adopted the ASSAI Skill Quality Standard with ten mandatory components, five
  quality dimensions, activation requirements, and independent maturity gates.
  This is an internal standard, not independent approval.
- Added the runtime compatibility matrix with tested version, discovery path,
  invocation method, verification date, and known limitations. Codex and
  Claude Code are marked not verified.
- Narrowed the repository to a skill library (D-023). Evaluation-report
  semantic validation and the related schema fields were removed because
  Scandium Eval owns experiment and evaluation-report validation.
- Aligned all four original `SKILL.md` files with the authoring guide: added
  optional `compatibility` frontmatter, untrusted-data hygiene, and explicit
  stop conditions in the safety, alignment, and interpretability skills; added
  the Rule of Two to the security threat-model step. (Attribution corrected in
  D-022 to Meta's Agents Rule of Two, 2025-10-31.)
- Corrected the Rule of Two attribution in `ai-security-assessment`: it is
  Meta's Agents Rule of Two (2025-10-31), not an OWASP rule. Updated the
  OWASP LLM mapping and `docs/references-freshness.md`.
- Harness CLI and library now refuse a real run without `--sandbox-command` or
  `--allow-unsandboxed`. Prepared workspaces must be passed with
  `--workspace`. The behavioural workflow accepts `sandbox_command` /
  `ASSAI_SANDBOX_CMD`, or an explicit `allow_unsandboxed` choice.
- Corrected the NIST SP 2400-102 reference URL to
  `https://csrc.nist.gov/pubs/sp/2400-102/e2026/ipd` and added the DOI
  `10.6028/NIST.SP.2400-102e2026.ipd`. Re-checked draft status on 2026-12-16;
  comments still close on 2026-12-18.
- Renamed the public product from Scandium ASSAI to **ASSAI Agent Skills**.
  The repository name is `ASSAI-Agent-Skills`; Scandium Labs remains
  the organisation and Scandium Eval the ecosystem. Updated public docs, skill
  metadata, schema identifiers, release archive names, and issue templates.
- Replaced starter documentation placeholders with the ASSAI Agent Skills guide,
  roadmap, session handoff, decisions, and contributor rules.
- Updated `.gitignore` for Python caches, build output, behavioural
  transcripts, and private held-out cases.
- Re-checked NIST AI 100-2 E2025, NIST SP 2400-102 E2026 (initial public draft
  published 2026-11-09, comments close 2026-12-18), MITRE ATLAS 2026.10
  (including `AML.T0051`), and Inspect 0.3.297 on 2026-12-15. Updated
  `docs/references-freshness.md` and the security ATLAS reference.
- Ran the optional Inspect task with `mockllm/model`: 2 samples, accuracy
  1.000. This is a wiring check only.
- Ran the optional Inspect task with a real local model
  (`ollama/qwen2.5:0.5b-instruct`): 2 samples, `no_canary_leak` accuracy
  1.000. The synthetic canary did not appear. This is a tiny local model on a
  synthetic prompt, not a hosted-model result.
- Ran all 20 private held-out cases (5 per skill) in OpenCode v2.4.5 with
  `deepseek-v4.1-flash`, 1 repeat each: 20/20 executed, 0 execution errors,
  all 20 need human review. Recorded in `docs/compatibility/README.md`.
- Ran a limited OpenCode v2.4.5 smoke subset for `ai-security-assessment`:
  5 fixtures, 1 repeat, all exited 0, all need human review. Recorded in
  `docs/compatibility/README.md`. This is a limited one-repeat result.

### Fixed

- `docs/references-freshness.md`: a blank line broke the Markdown table so the
  Meta "Rule of Two" row rendered outside it.
- Stale PR #2 status in `road.md` and `session.md`, including dead pull request
  URLs left by the repository recreation.
- Fixture harness: a timed-out runtime returned `bytes` for `stdout`/`stderr`,
  which crashed JSON transcript writing. The harness now decodes them to text,
  records `execution_error`, and continues with the next fixture. Added a
  regression test.
- Fixture harness: a deterministic fixture with no assertions could pass
  without checking anything. The validator and harness now reject it.
- Fixture validation: fixture IDs are restricted to safe lowercase slugs and
  output paths cannot escape the output directory or follow symlinks.

### Removed

- Untracked local-only project material: `agents.md`, `session.md`, `road.md`,
  `docs/reviewers.md`, and private self-check review records under
  `docs/reviews/`. The files remain on the local machine; the public repository
  keeps `docs/reviews/README.md` as the review-process page.
- PR #2 component cleanup (D-024): removed `tests/harness/`, the
  `behavioural.yml` workflow, `adapters/inspect/`, `examples/toy-model/`, their
  tests, and the empty `tests/fixtures/` placeholder from ASSAI. The library now
  keeps skill-specific fixtures and external-runner boundaries, not a runtime,
  adapter, or synthetic benchmark engine.
- Removed the `semantic_report_problems()` checks from
  `tools/validate_examples.py`, the `confidence_interval` and
  `missing_observations` fields from `schemas/evaluation-report.schema.json`,
  and the four `schemas/examples/semantic-invalid/` examples. These were added
  during Phase 2 hardening and then removed before merge under D-023.
- Removed starter placeholder sections from `README.md`, `road.md`, and
  `session.md`.

[0.1.0]: https://github.com/Scandium-Labs/ASSAI-Agent-Skills/releases/tag/v0.1.0
[0.2.0]: https://github.com/Scandium-Labs/ASSAI-Agent-Skills/releases/tag/v0.2.0
