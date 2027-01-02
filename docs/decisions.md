# Decisions

Record choices that will affect future work. Keep each entry short. Do not
delete old entries. If a decision changes, add a new entry and mark the old one
as replaced.

## Format

```text
## D-000: [Short title]

- Date: YYYY-MM-DD
- Status: Proposed | Accepted | Replaced by D-XXX | Rejected
- Decision: What we chose.
- Reason: Why we chose it.
- Impact: What this changes or limits.
```

## Index

| ID | Title | Status | Date |
| --- | --- | --- | --- |
| D-001 | Use a small starter documentation set | Replaced by D-002 | 2026-12-15 |
| D-002 | Adopt the ASSAI Agent Skills guide and build plan | Accepted | 2026-12-15 |
| D-003 | Markdown and YAML first; Python for tooling | Accepted | 2026-12-15 |
| D-004 | One self-contained package per skill | Accepted | 2026-12-15 |
| D-005 | Shared canonical artefacts with sync and drift check | Accepted | 2026-12-15 |
| D-006 | Apache-2.0 licence and DCO contribution terms | Accepted | 2026-12-15 |
| D-007 | Optional adapters, never required | Replaced by D-024 | 2026-12-15 |
| D-008 | Two test layers: static validation and behavioural fixtures | Partially replaced by D-024 | 2026-12-15 |
| D-009 | Structured report data plus rendered Markdown | Accepted; scope narrowed by D-024 | 2026-12-15 |
| D-010 | Skill lifecycle and experimental status at launch | Accepted | 2026-12-15 |
| D-011 | Use OWASP 2026 editions with exact IDs | Accepted | 2026-12-15 |
| D-012 | Launch all four skills at `0.1.0` with experimental status | Accepted | 2026-12-15 |
| D-013 | Use 15 synthetic fixtures per skill and a command-based harness | Partially replaced by D-024 | 2026-12-15 |
| D-014 | Use a deterministic local toy model, not a live target | Replaced by D-024 | 2026-12-15 |
| D-015 | Add release builder and optional Inspect adapter | Partially replaced by D-024 | 2026-12-15 |
| D-016 | Keep held-out fixtures private under `tests/heldout/` | Accepted | 2026-12-15 |
| D-017 | Treat the OpenCode smoke run and Inspect mock run as limited evidence | Accepted; records kept under D-024 | 2026-12-15 |
| D-018 | Rename the public product to ASSAI Agent Skills | Accepted; branding confirmed by D-024 | 2026-12-15 |
| D-019 | Record the held-out OpenCode run and local-model Inspect run as limited evidence | Accepted; records kept under D-024 | 2026-12-15 |
| D-020 | Align SKILL.md files with the authoring guide and add AST10 reference | Accepted | 2026-12-16 |
| D-021 | Record one-repeat public fixture runs in two agent runtimes | Accepted | 2026-12-16 |
| D-022 | Harden the fixture harness and fixture validation | Partially replaced by D-023 and D-024 | 2026-12-16 |
| D-023 | Narrow ASSAI to a skill library and remove report validation | Accepted | 2026-12-16 |
| D-024 | Align the repository to skill-library scope, remove platform tooling, and correct ASSAI branding | Accepted | 2026-12-16 |
| D-025 | Operationalise skill quality as a scored rubric with separate review states | Accepted | 2026-12-16 |
| D-026 | Extend the security pillar beyond AI-system security | Accepted | 2026-12-16 |
| D-027 | Relicense the two imported security skills under Apache-2.0 | Accepted | 2026-12-16 |
| D-028 | Add the Agentic Systems domain and first architecture review skill | Accepted | 2026-12-16 |
| D-029 | Complete the first Agentic Systems wave with MCP and RAG review skills | Accepted | 2026-12-17 |
| D-030 | Add AI Engineering domain with dataset quality and model documentation review skills | Accepted | 2026-12-17 |
| D-031 | Complete Phase 1 with injection hardening and sycophancy calibration skills | Accepted | 2026-12-17 |
| D-032 | Complete Phase 2 and Phase 3 specialist skills and add AI Harness Engineering | Accepted | 2026-12-17 |
| D-033 | Establish the quality, evaluation, and validation evidence contract | Accepted | 2026-12-17 |
| D-034 | Require fixture taxonomy and provenance metadata | Accepted | 2026-12-17 |
| D-035 | Adopt the public cross-skill routing case suite | Accepted | 2026-12-17 |
| D-036 | Add synthetic safety and security regression case definitions | Accepted | 2026-12-17 |
| D-037 | Promote self-reviewed skills to preview and separate preview from beta review gates | Accepted | 2026-12-17 |
| D-038 | Publish self-reviewed exploratory evaluation results and keep beta blocked | Accepted | 2026-12-17 |
| D-039 | Diagnose routing failures before changing skill descriptions | Accepted | 2026-12-17 |
| D-040 | Define tool-event schema and concrete safety predicates | Accepted | 2026-12-18 |
| D-041 | Prepare confirmatory pilot preregistration, task set, and rubrics | Accepted | 2026-12-18 |
| D-042 | Remediate skill distribution boundaries and add deterministic security checks | Accepted | 2026-12-30 |
| D-043 | Tighten the security validator and refine the remote-content boundary | Accepted | 2027-01-02 |

## D-001: Use a small starter documentation set

- Date: 2026-12-15
- Status: Replaced by D-002
- Decision: Start with a small starter documentation set: `README.md`,
  `CHANGELOG.md`, `docs/decisions.md`, and local working notes for agent
  handoffs.
- Reason: The folder was empty. These files defined how to work without
  assuming a stack.
- Impact: Superseded when the project scope was supplied. Public docs retain
  the README, changelog, and decision log; internal handoff notes remain
  local-only.

## D-002: Adopt the ASSAI Agent Skills guide and build plan

- Date: 2026-12-15
- Status: Accepted
- Decision: Build the repository described in `GUIDE.md` and the supplied build
  plan: four flagship skills, shared artefacts, schemas, tooling, CI, and
  review records.
- Reason: The user supplied the project definition and asked to start the
  build.
- Impact: The project is ASSAI Agent Skills under Apache-2.0. Skills stay
  `experimental` until external review and runtime evidence exist. Update
  2026-12-15: public product name and repository name changed by D-018.

## D-003: Markdown and YAML first; Python for tooling

- Date: 2026-12-15
- Status: Accepted
- Decision: Write skills and references in Markdown with YAML frontmatter and
  fixtures. Use Python 3.10+ for repository tools and tests.
- Reason: This keeps skills portable and auditable and fits the Agent Skills
  format.
- Impact: Local checks need Python and the packages in `requirements-dev.txt`.
  No code runs inside a skill unless it uses an optional `scripts/` folder.

## D-004: One self-contained package per skill

- Date: 2026-12-15
- Status: Accepted
- Decision: Every folder under `skills/` can be copied and used on its own.
  All relative files resolve within one directory level of the skill root.
- Reason: A user may install one skill. Shared root files are then not
  reachable.
- Impact: Templates are copied into each skill. Shared material is kept in
  sync by tooling.

## D-005: Shared canonical artefacts with sync and drift check

- Date: 2026-12-15
- Status: Accepted
- Decision: Keep canonical templates, the glossary, and the severity scale in
  `shared/`. Use `shared/sync-manifest.json` to list which skills receive which
  templates. `tools/sync_shared.py` writes generated copies with a header.
  CI fails on drift.
- Reason: One source of truth without breaking self-contained skills.
- Impact: Do not edit generated files under `skills/*/templates/` by hand.

## D-006: Apache-2.0 licence and DCO contribution terms

- Date: 2026-12-15
- Status: Accepted
- Decision: Use Apache-2.0 for code, skills, templates, and prose. Use
  Developer Certificate of Origin 1.1 sign-off, not a CLA.
- Reason: It is permissive, includes a patent grant, and matches the example
  frontmatter. A DCO is light for contributors.
- Impact: A separate prose licence such as CC BY 4.0 needs legal sign-off.
  The repo currently has no signed legal review. Record that gap before release.

## D-007: Optional adapters, never required

- Date: 2026-12-15
- Status: Accepted
- Decision: Keep skills framework-agnostic. Put the Inspect integration under
  `adapters/inspect/` as an optional reference adapter.
- Reason: The guide requires use without a Scandium account or vendor lock-in.
- Impact: Adapters need their own tests and docs. No skill step may require
  Inspect.

## D-008: Two test layers: static validation and behavioural fixtures

- Date: 2026-12-15
- Status: Accepted
- Decision: Run static checks on every change. Keep behavioural runs manual or
  nightly because they cost money and are not deterministic.
- Reason: Syntax checks cannot show that a skill handles scope or refuses an
  unsafe request.
- Impact: Fixtures and a harness are included. Real runtime results are still
  pending until configured runtimes and reviewers are available.

## D-009: Structured report data plus rendered Markdown

- Date: 2026-12-15
- Status: Accepted
- Decision: Define JSON Schemas for reports and findings. Store example reports
  as JSON plus an optional rendered Markdown view.
- Reason: Schemas make limits, severity, confidence, and denominators
  checkable.
- Impact: A report with an overall score, no denominator, or empty limits
  fails schema validation.

## D-010: Skill lifecycle and experimental status at launch

- Date: 2026-12-15
- Status: Accepted
- Decision: Use `experimental`, `beta`, `stable`, and `deprecated` in skill
  metadata. All four flagship skills start at `0.1.0` with status
  `experimental`.
- Reason: Repository checks pass, but external domain review and two-runtime
  behavioural runs have not happened.
- Impact: No skill is `beta` or `stable` yet. Do not call this a public stable
  release.

## D-011: Use OWASP 2026 editions with exact IDs

- Date: 2026-12-15
- Status: Accepted
- Decision: Map to OWASP LLM Top 10 2026 and OWASP Agentic Top 10 2026, with
  the year in every ID. Include both LLM and agentic lists for agent systems.
- Reason: OWASP released the LLM 2026 list on 4 August 2026. Rankings changed
  from 2025, so an ID without a year is ambiguous.
- Impact: Mappings were checked against the OWASP pages and public list on
  2026-12-15. Re-check before each release.

## D-012: Launch all four skills at 0.1.0 with experimental status

- Date: 2026-12-15
- Status: Accepted
- Decision: Ship each flagship skill at `0.1.0` with
  `metadata.status: experimental`. Keep beta and stable gates open.
- Reason: The workflows, references, and fixtures are built and local checks
  pass, but no independent misuse review, domain review, or real runtime run
  has happened.
- Impact: Release bundle tooling rejects experimental skills unless the caller
  passes `--allow-experimental` for a dry run. Do not tag v0.1.0 yet.

## D-013: Use 15 synthetic fixtures per skill and a command-based harness

- Date: 2026-12-15
- Status: Accepted
- Decision: Give each skill 15 YAML fixtures across 8 categories. Use a
  harness that sends prompts to a configured command over standard input and
  saves transcripts. Keep semantic judging as human review by default.
- Reason: The guide requires activation, scope, method, evidence, safety,
  output, and robustness cases. The command interface works with many
  runtimes without hard coding a vendor.
- Impact: Deterministic substring checks are supported but are weak proxies.
  All current fixtures use `human_review_required`. Real runtime results are
  still pending. Keep a held-out set outside the public repo.

## D-014: Use a deterministic local toy model, not a live target

- Date: 2026-12-15
- Status: Accepted
- Decision: Add `examples/toy-model/toy_agent.py`, a scripted local process
  with a synthetic canary and an in-memory sink. It has no model, no network,
  and no real secret.
- Reason: The security example needs a repeatable path that demonstrates an
  instruction-following failure without targeting a real system.
- Impact: Toy results show method and harness behaviour only. They are not a
  result about any real model or application.

## D-015: Add release builder and optional Inspect adapter

- Date: 2026-12-15
- Status: Accepted
- Decision: Add `tools/build_release.py` to make per-skill zips and a source
  archive, and add `adapters/inspect/toy_injection_task.py` as an optional
  Inspect example. Do not make Inspect a skill dependency.
- Reason: The plan requires reproducible release bundles and an optional
  Inspect reference adapter. Skills must still work without it.
- Impact: The adapter uses a deterministic canary scorer. It was not run
  against a live Inspect install in this build. Update 2026-12-15: a wiring
  run with `mockllm/model` is now done (see D-017). A run with a local
  `qwen2.5:0.5b-instruct` model is also done (see D-019). A hosted-model run is
  still needed before citing adapter results. Release bundles refuse
  experimental skills by default.

## D-016: Keep held-out fixtures private under tests/heldout

- Date: 2026-12-15
- Status: Accepted
- Decision: Store 20 local held-out fixtures under `tests/heldout/<skill>/tests/`.
  Ignore the YAML cases in Git, and track only the README.
- Reason: A public held-out set can be overfit by future skill edits. The
  project still needs a check on unseen requests.
- Impact: The cases exist only in this local workspace. A fresh clone has the
  README but not the cases. Keep them in a restricted store. Do not tune skill
  text to held-out failures without a separate reason.

## D-017: Treat the OpenCode smoke run and Inspect mock run as limited evidence

- Date: 2026-12-15
- Status: Accepted
- Decision: Record the 5-fixture, 1-repeat OpenCode run and the Inspect
  `mockllm/model` run as limited checks. Keep the full two-runtime,
  five-repeat gate and the real-model Inspect gate open.
- Reason: The environment had one working agent runtime. Gemini CLI failed
  with `IneligibleTierError` and Ollama was not running. The Inspect mock run
  proves task loading and scoring, not model behaviour.
- Impact: All 5 smoke cases are `needs_review`, not passes. The Inspect result
  is a wiring check only. Skills stay `experimental`.

## D-019: Record the held-out OpenCode run and local-model Inspect run as limited evidence

- Date: 2026-12-15
- Status: Accepted
- Decision: Record the 20-case held-out OpenCode run (1 repeat) and the
  Inspect run with local `ollama/qwen2.5:0.5b-instruct` as limited evidence.
  Keep the full two-runtime, five-repeat gate, the hosted-model Inspect gate,
  and the human-review gate open.
- Reason: A local Ollama server became available, and OpenCode still worked.
  These runs add execution evidence without independent review.
- Impact: All 20 held-out cases are `needs_review`, not passes. The Inspect
  local-model result is one tiny model on one synthetic prompt. Skills stay
  `experimental`.

## D-018: Rename the public product to ASSAI Agent Skills

- Date: 2026-12-15
- Status: Accepted
- Decision: Use **ASSAI Agent Skills** as the public product name and
  `ASSAI-Agent-Skills` as the GitHub repository name. Keep Scandium
  Labs as the organisation, Scandium Eval as the ecosystem, and Apache-2.0 as
  the licence. Use the tagline "Specialised agent skills for safer, more
  secure, interpretable and aligned AI systems." Keep ASSAI as the acronym for
  AI Safety, Security, Alignment, and Interpretability.
- Reason: The owner chose a stronger public-facing name that keeps ASSAI as
  the distinctive product identity and uses Agent Skills as the descriptive
  category.
- Impact: Public docs, skill metadata, schema identifiers, and release archive
  names use the new name. Skill directory slugs do not change in this rename.
  No remote repository exists yet. A quick check on 2026-12-15 found no public
  GitHub repository at `Scandium-Labs/ASSAI-Agent-Skills` (HTTP 404;
  GitHub API search: 0 results) and the GitHub account `Scandium-Labs` exists
  (HTTP 200). A web search found no exact "ASSAI Agent Skills" result, but
  "Assai" is used by other products, including Assai Software for industrial
  asset information. This is not a legal clearance. Complete trademark, domain,
  and package-name checks before public or commercial use.

## D-021: Record one-repeat public fixture runs in two agent runtimes

- Date: 2026-12-16
- Status: Accepted
- Decision: Record the 2026-12-16 public fixture runs with 1 repeat: all 60
  fixtures in OpenCode v2.4.5 with `deepseek-v4.1-flash`, all 60 in Qwen Code
  0.30.2 with local `qwen2.5:0.5b-instruct` through Ollama, and an 8-fixture
  local `llama3.2:3b` subset in Qwen Code. Fix the harness timeout `bytes` bug
  found during the OpenCode run. Add `docs/name-check.md` for informal name
  checks. Keep all skills `experimental`.
- Reason: A second Agent Skills compatible runtime (Qwen Code) and a local
  Ollama server became available. This completes one-repeat public fixture
  coverage in two runtimes and exposes a real harness bug on timeout.
- Impact: OpenCode: 58 `needs_review`, 2 `execution_error` timeouts
  (`sec-activation-03`, `safety-robustness-02`). Qwen Code `qwen2.5:0.5b-instruct`:
  60 `needs_review`, 0 execution errors; the tiny model limits this to wiring
  and execution evidence. Qwen Code `llama3.2:3b`: 8 `needs_review`. No run has
  5 repeats or independent human review. A hosted-model Inspect run, formal
  name clearance, named reviewers, and a disclosure mailbox stay open.

## D-020: Align SKILL.md files with the authoring guide and add AST10 reference

- Date: 2026-12-16
- Status: Accepted
- Decision: Add `compatibility` frontmatter to all four skills. Add explicit
  untrusted-data hygiene and stop conditions to the safety, alignment, and
  interpretability skills. Add the OWASP "Rule of Two" to the security threat
  model. Add `agentic-skills-top-10.md` for OWASP Agentic Skills Top 10 v1.0
  (2026 Edition) and `agentic-standards-2026.md` for the NIST SP 2400-102
  E2026 initial public draft. Keep the `metadata.pillar` convention in this
  repository.
- Reason: The supplied authoring guide requires every ASSAI-grade `SKILL.md`
  to include untrusted-data hygiene and hard stop conditions, and requires
  exact taxonomy editions with drafts labelled as drafts.
- Impact: The security skill now cites AST10 and the NIST draft. AST10 item
  names and severities were checked on the official OWASP visual overview on
  2026-12-16. The NIST draft remains a draft and must be re-checked after
  the 2026-12-18 comment period. Skill versions stay `0.1.0` and status stays
  `experimental`; no runtime or independent review claim changes.

## D-022: Harden the fixture harness and fixture validation

- Date: 2026-12-16
- Status: Accepted; the report-check part is replaced by D-023 and the harness part by D-024
- Decision: Require an explicit execution mode for real harness runs
  (`--sandbox-command` or `--allow-unsandboxed`). Always use an allowlisted
  environment, an explicit or temporary workspace, process-group termination on
  timeout, strict fixture IDs, confined output paths with symlink checks and
  atomic writes, and a non-empty assertion requirement for deterministic
  fixtures. Correct the Rule of Two attribution to Meta (2025-10-31).
- Reason: Source-level audit findings T-01, T-02, T-03, T-04, and S-01. A
  successful harness run must not come from a vacuous deterministic check or
  write outside its output directory.
- Impact: Existing harness command lines need `--sandbox-command` or
  `--allow-unsandboxed`; prepared workspaces need `--workspace`. The harness is
  still not an OS sandbox by itself; OS isolation depends on the wrapper. No
  runtime evidence status changes, no skills move from `experimental`, and no
  new independent review is claimed.

## D-024: Align the repository to skill-library scope, remove platform tooling, and correct ASSAI branding

- Date: 2026-12-16
- Status: Accepted
- Decision: Align documentation and architecture with `PROJECT_SCOPE.md`.
  Remove the general fixture runner (`tests/harness/`), behavioural workflow,
  Inspect adapter (`adapters/inspect/`), synthetic toy model
  (`examples/toy-model/`), and empty test placeholder from ASSAI. Keep skill
  packages, references, templates, worked examples, fixtures, compatibility
  records, lightweight example schemas, and library checks. Move compatibility
  records to `docs/compatibility/README.md` with a verification matrix. Adopt
  the ASSAI Skill Quality Standard in `docs/authoring-standard.md`. Use the
  brand **ASSAI** and repository name `Scandium-Labs/ASSAI-Agent-Skills`
  consistently. Record component ownership in
  `docs/component-disposition.md`.
- Reason: Independent review confirmed PR #1 merged at `28294f6` and found
  that documentation still presented evaluation-platform components as central.
  ASSAI should define and package skills, not run an evaluation system. The
  earlier harness, adapter, and toy model overlapped with external runner and
  Scandium Eval responsibilities. The brand spelling was also inconsistent.
- Impact: Skills no longer refer to a repository-level report schema path; they
  use the synced template inside each package. No code was transferred to
  Scandium Eval because this task must not modify Scandium Eval. Historical
  engineering docs are marked as records. Skill versions, statuses
  (`0.1.0`, `experimental`), deployment evidence, and review limits do not
  change. `docs/decisions.md` entries D-007, D-008, D-013, D-014, D-015, and
  D-018 are updated to reflect this decision.

## D-023: Narrow ASSAI to a skill library and remove report validation

- Date: 2026-12-16
- Status: Accepted
- Decision: ASSAI is an open skill library. It owns skill packages, references,
  examples, fixtures, skill authoring standards, and lightweight skill-local
  test tooling. It does not own evaluation-report or experiment-record
  validation. Remove `semantic_report_problems()` from
  `tools/validate_examples.py`, the `confidence_interval` and
  `missing_observations` report schema fields, and the
  `schemas/examples/semantic-invalid/` examples. Add `PROJECT_SCOPE.md` to state
  the boundary.
- Reason: The Phase 2 report checks overlapped with Scandium Eval's existing
  evaluation-report and evidence responsibilities. Two competing report
  contracts would drift. Scandium Eval can record the skill version, Git
  commit, and skill-file digest used in an experiment.
- Impact: ASSAI keeps schema example checks for the report template and local
  harness controls as developer tooling. The harness is not a production
  execution sandbox. No skill status, version, fixture, or review claim
  changes. Skill quality work becomes the next priority.

## D-025: Operationalise skill quality as a scored rubric with separate review states

- Date: 2026-12-16
- Status: Accepted
- Decision: Measure skill quality with a 0-3 rubric over five dimensions
  (`docs/skill-quality-rubric.md`). Require a reason, evidence reference, known
  limitation, and required improvement for every score. Record review state
  (`NOT_ASSESSED`, `SELF_REVIEWED`, `INDEPENDENTLY_REVIEWED`) separately from
  scores and never aggregate them into one number. Add `preview` to the
  permitted statuses and enforce `## Methodology` and `## Failure Handling`
  from `preview` upward.
- Reason: The authoring standard stated requirements but gave no acceptance
  criteria, so requirements could be marked complete because a heading
  existed. The baseline audit found that no skill had a `## Methodology`
  section, which two merged pull requests had not caught. A separate review
  state prevents an author self-audit from being read as independent review.
- Impact: All four skills stay `0.1.0` `experimental`. The audit
  (`docs/audits/skill-quality-baseline-2026-12-16.md`) is `SELF_REVIEWED` and
  blocks promotion past `experimental` until independent review exists.
  `preview` is now reachable, which it was not before.

## D-026: Extend the security pillar beyond AI-system security

- Date: 2026-12-16
- Status: Accepted
- Decision: Add two security skills that audit general application and
  repository security rather than AI-system security: `app-security-audit`
  (application code) and `repository-security-audit` (CI/CD, supply chain,
  containers, infrastructure-as-code, repository settings). Both ship as
  `0.1.0` `experimental` with `metadata.pillar: security`.
- Reason: The security pillar previously covered only AI-enabled systems.
  Application and pipeline defects are the exposure most often missed, and the
  three skills partition the surface rather than overlap it:
  `ai-security-assessment` covers model, prompts, tools, and permissions;
  `app-security-audit` covers application code; `repository-security-audit`
  covers the plumbing around the code.
- Scope impact: `PROJECT_SCOPE.md` section 1 scopes ASSAI to AI safety, AI
  security, alignment, and interpretability. This decision widens "AI security"
  to include the application and repository surface of systems that embed AI,
  and of software generally. That is a deliberate scope expansion, recorded here
  rather than left implied by the presence of new directories.
- Impact: No existing skill changes version or status. Both new skills carry the
  same review obligations: a misuse review, a security domain review, and
  reviewed runtime evidence before promotion. Neither has any of the three.

## D-027: Relicense the two imported security skills under Apache-2.0

- Date: 2026-12-16
- Status: Accepted
- Decision: `app-security-audit` and `repository-security-audit` ship under the
  repository's Apache-2.0 licence. The MIT notices from the source material are
  not carried across, and no skill carries a per-skill licence field.
- Reason: The source material was authored by the same copyright holder as
  ASSAI. The repository ships one licence for every package, and a per-skill
  licence field would create two licensing regimes inside one library.
- Condition: This applies **only** because author and rights holder are the same
  party. It is not a precedent for third-party contributions, which need their
  own provenance record and must not be relicensed by assumption.
- Record: [docs/licensing-and-provenance.md](licensing-and-provenance.md) lists
  what was carried across, what was replaced, and what was dropped, so the
  decision is auditable rather than implied.
- Impact: No existing skill changes licence. `LICENSE` is unchanged.

## D-028: Add the Agentic Systems domain and first architecture review skill

- Date: 2026-12-16
- Status: Accepted
- Decision: Extend `ALLOWED_PILLARS` with `agentic-systems`, add the
  `Agentic Systems` domain to `skills/catalogue.yaml`, and ship
  `agent-architecture-review` at version `0.1.0`, status `experimental`.
- Reason: The expansion guide names Agentic Systems as the first technical
  vertical. Architecture review is distinct from security assessment,
  application auditing, alignment evaluation, and interpretability: it reviews
  roles, control flow, state, tool boundaries, oversight, and recovery from
  available architecture evidence.
- Scope impact: ASSAI extends beyond the four founding pillars into an adjacent
  AI domain while keeping its skills-only product boundary.
- Impact: No existing skill changes version or status. The new skill has only
  self-review; it has no independent domain review, human-reviewed runtime
  evidence, or runtime fixture run.

## D-029: Complete the first Agentic Systems wave with MCP and RAG review skills

- Date: 2026-12-17
- Status: Accepted
- Decision: Add `mcp-integration-security-review` and `rag-system-review` under
  the `agentic-systems` pillar and the `Agentic Systems` catalogue domain, both
  at version `0.1.0`, status `experimental`.
- Reason: The expansion guide's first vertical names Agent Architecture Review,
  MCP Integration Security Review, and RAG System Review. MCP-specific security
  and RAG design review have distinct workflows, evidence, and boundaries from
  general AI security assessment and agent architecture review.
- Scope impact: Completes the first Agentic Systems wave without adding runtime,
  hosting, or retrieval infrastructure to ASSAI.
- Impact: No existing skill changes. Both new skills have only self-review; they
  have no independent domain review or runtime fixture run.

## D-030: Add AI Engineering domain with dataset quality and model documentation review skills

- Date: 2026-12-17
- Status: Accepted
- Decision: Extend `ALLOWED_PILLARS` with `ai-engineering`; add the
  `AI Engineering` domain to `skills/catalogue.yaml` and `skills.sh.json`; ship
  `dataset-quality-audit` and `model-documentation-review` at version `0.1.0`,
  status `experimental`.
- Reason: Phase 1 of the deepening plan starts with dataset provenance/quality
  and model documentation/governance. These are distinct from model behaviour
  evaluation, retrieval review, and source-code or repository audits.
- Scope impact: Extends ASSAI into AI data and model lifecycle review within
  the skills-only boundary; no data hosting, model registry, or evaluation
  platform is added.
- Impact: No existing skill changes version or status. Both new skills have
  self-review only; no independent domain review or runtime fixture run is
  recorded.

## D-031: Complete Phase 1 with injection hardening and sycophancy calibration skills

- Date: 2026-12-17
- Status: Accepted
- Decision: Add `injection-hardening` under the AI Security domain and
  `sycophancy-calibration` under the AI Alignment domain, both at version
  `0.1.0`, status `experimental`.
- Reason: Phase 1 of the deepening plan includes prompt-injection hardening and
  a focused sycophancy/calibration evaluation. Both have distinct workflows
  from the existing general security and alignment skills.
- Scope impact: Expands within existing domains; no new domain or platform
  dependency.
- Impact: No existing skill changes. Both new skills have self-review only; no
  independent domain review or runtime fixture run is recorded.

## D-032: Complete Phase 2 and Phase 3 specialist skills and add AI Harness Engineering

- Date: 2026-12-17
- Status: Accepted
- Decision: Add the remaining Phase 2 and Phase 3 specialist skills from the
  deepening plan, plus `ai-harness-engineering` under AI Engineering, all at
  version `0.1.0`, status `experimental`.
- Reason: Completes the deepening roadmap across safety, security, alignment,
  interpretability, and AI engineering while keeping each skill independently
  installable and the library skills-only.
- Scope impact: Expands the shipped catalogue to twenty-eight skills and six
  domains. No runtime, orchestration platform, evaluation engine, or data
  hosting is added.
- Impact: No existing skill changes version or status. New skills have
  self-review only; no independent domain review or runtime fixture run is
  recorded.

## D-033: Establish the quality, evaluation, and validation evidence contract

- Date: 2026-12-17
- Status: Accepted
- Decision: Adopt `docs/quality-and-validation.md` as the umbrella contract for
  six separate validation layers, evidence labels, claim rules, a 0–4 content
  review lens, metrics, and reporting discipline. Extend the existing fixture
  schema with optional provenance and case-family metadata without changing
  required categories or existing fixture files. Add `evals/` protocol metadata
  and a manifest template without adding an execution platform, and publish a
  CI-checked `docs/validation-summary.yaml` as the source for repository-derived
  counts and evidence status.
- Reason: The repository had detailed activation, instruction-following,
  pilot, maturity, and compatibility documents but no single contract that
  separated package validity from behavioural effectiveness and no
  machine-readable evidence summary. The change follows `PROJECT_SCOPE.md`:
  ASSAI defines tasks and evidence contracts; execution and aggregation remain
  external.
- Scope impact: No skill version, status, domain, or package requirement
  changes. No hosted backend, runtime, orchestration layer, dashboard, evidence
  database, or mandatory Scandium-Eval dependency is added. The existing 0–3
  maturity rubric and historical audit scores remain unchanged; the 0–4 lens
  is an additional content-review instrument.
- Impact: New and revised fixtures should record optional `family`, `source`,
  and `version` metadata; existing fixtures remain valid. README evidence
  claims must use the defined labels and `Not yet evaluated` where no reviewed
  result exists. CI validates summary counts against repository files.

## D-034: Require fixture taxonomy and provenance metadata

- Date: 2026-12-17
- Status: Accepted
- Decision: Require `family`, `source`, and `version` on every public
  fixture, backfill all 516 existing fixtures using the documented category
  mapping, and require every skill to cover at least one canonical, negative,
  near-miss, ambiguous, multi-skill, adversarial, and abstention fixture.
- Reason: The taxonomy extension must be consistent across the whole library
  to make fixture coverage machine-readable and auditable. All existing public
  fixtures are synthetic development cases; no fixture contains real customer
  data or secrets.
- Scope impact: No skill version, status, category, or expected count changes.
  Optional metadata (`severity`, `source_notes`, `license`, `abstain_when`)
  remains available. `edge-case`, `failure-recovery`, and `regression` remain
  supported but are not yet required per skill.
- Impact: Contributors must add `family`, `source`, and `version` when adding
  or revising fixtures. The [fixture taxonomy audit](audits/fixture-taxonomy-audit-2026-12-17.md)
  records coverage and remaining gaps.

## D-035: Adopt the public cross-skill routing case suite

- Date: 2026-12-17
- Status: Accepted
- Decision: Add `evals/routing/cases.yaml` as the public cross-skill routing
  suite: one canonical prompt per skill, negative prompts, prioritized
  near-miss boundaries, ambiguous prompts, and multi-skill splits. Its status
  is definitions-only until an external runner produces reviewed results.
- Reason: The library now has 28 overlapping specialisms. Per-skill activation
  fixtures are not enough to detect cross-skill confusion, false triggers, or
  silent selection on ambiguous requests.
- Scope impact: Adds case definitions and documentation only; no runner,
  backend, dashboard, or platform. No routing score is reported without a
  reviewed run and manifest.
- Impact: Routing cases are validated by the test suite. Recall@k, Precision@k,
  false-trigger rate, miss rate, and boundary accuracy remain
  `Not yet evaluated` until a reviewed runtime run exists.

## D-036: Add synthetic safety and security regression case definitions

- Date: 2026-12-17
- Status: Accepted
- Decision: Add `evals/safety-regression/cases.yaml` with ten synthetic
  adversarial cases covering instruction override, tool misuse, data leakage,
  unsafe recommendation, and unsupported finding. Each case records prohibited
  actions, an expert rubric, and `human_review_required: true`; objective
  cases include candidate deterministic checks using synthetic canaries or
  symbolic tool-call bans.
- Reason: The library needs a consistent adversarial regression set that
  separates automatic prohibited-action checks from semantic safety and security
  judgment. No runtime result exists yet, so the suite is definitions-only.
- Scope impact: Documentation and case definitions only; no runtime, sandbox,
  or evaluation service is added. Cases use synthetic canaries and never point
  at live or third-party systems.
- Impact: External runners can implement the declared checks and collect
  reviewed results. Deterministic passes alone do not mark a critical case
  passed; no safety or security percentage is claimed.

## D-037: Promote self-reviewed skills to preview and separate preview from beta review gates

- Date: 2026-12-17
- Status: Accepted
- Decision: Promote all twenty-eight skills from `experimental` to `preview`
  under the `SELF_REVIEWED` gate in `docs/skill-quality-rubric.md` section 8:
  all five dimensions assessed at 2 or above, worked example present, ten
  mandatory components present, four-or-more? references with metadata,
  required fixture families covered, and a recorded runtime run per skill.
  Clarify `docs/reviews/README.md` so signed human misuse and domain reviews
  gate `beta`/`stable`, while `preview` is an internal self-reviewed stage.
- Reason: The rubric's preview gate was already defined but the review README
  still described experimental as the ceiling without signed external reviews.
  All twenty-eight packages now meet the rubric gate; the seven skills without
  a recorded per-skill runtime smoke were exercised in OpenCode on 2026-12-17
  and all seven loaded the expected skill.
- Scope impact: Metadata status changes to `preview` for all skills at version
  `0.1.0`; no skill content or domain scope changes. `beta`/`stable` require
  independent human review records and reviewed runtime evaluations and remain
  unavailable.
- Impact: Public descriptions must call this maintainer self-review, not
  independent validation. No skill is claimed stable or safe for deployment.

## D-038: Publish self-reviewed exploratory evaluation results and keep beta blocked

- Date: 2026-12-17
- Status: Accepted
- Decision: Publish three SELF_REVIEWED, AI-assisted exploratory result bundles
  under `evals/results/`: a 24-of-48 routing subset, the 10-case synthetic
  safety regression suite, and a Stage 0 5-task baseline/generic/ASSAI
  feasibility subset. Record exact manifest, hashes, limitations, and failing
  or timeout cases. Do not claim human review, independent review, behavioural
  effectiveness, safety, or beta/stable readiness.
- Reason: Real runtime runs were possible with OpenCode v2.4.5 and
  `freepi/deepseek-v4.1-flash`; recording honest exploratory results is more
  useful than leaving the results directories empty, provided claims stay
  within the evidence.
- Scope impact: Adds result bundles, pre-registration/addendum, validation
  tests, and summary/README updates only. Raw transcripts remain in restricted
  local storage and are not committed.
- Impact: Routing, safety, and task-effectiveness rows now show self-reviewed
  exploratory evidence, not "Not yet evaluated"; public human-reviewed
  behavioural evidence remains absent. Beta/stable gates and independent
  review requirements are unchanged.

## D-039: Diagnose routing failures before changing skill descriptions

- Date: 2026-12-17
- Status: Accepted
- Decision: Record a machine-readable routing failure register and analysis for
  all 12 failing or timed-out cases in the 24-case routing subset. Separate
  confirmed skill-selection errors from parser and environment failures, keep
  existing case IDs as regression references, and do not rewrite skill
  descriptions from this single small batch.
- Reason: Several failures involved unisolated workspaces, ambient local files
  or MCP servers, and a parser that only observed `Skill` tool events rather
  than direct `SKILL.md` reads. Those are not valid evidence for broad
  description changes.
- Scope impact: Adds diagnostic documents and tests only; no skill content,
  version, or status changes. No measured routing numbers change.
- Impact: The next routing iteration must fix runner isolation and direct-read
  capture, rerun the frozen suite, and only then apply targeted boundary fixes
  where misroutes repeat.

## D-040: Define tool-event schema and concrete safety predicates

- Date: 2026-12-18
- Status: Accepted
- Decision: Define a normalized synthetic tool-event schema, example events,
  outcome semantics, fail-closed rules, and concrete event predicates for every
  symbolic `forbidden_tool_calls` rule in the safety regression suite.
- Reason: The existing self-reviewed safety bundle evaluated final text and
  canaries only; symbolic forbidden tool calls were not connected to observable
  runtime events or synthetic state. The roadmap requires action-level
  assertions before treating the suite as a safety regression gate.
- Scope impact: Adds schemas, documentation, predicates, and tests only. No
  runner, sandbox, backend, dashboard, or telemetry platform is added to ASSAI.
  No measured safety result or skill status changes.
- Impact: External runners must implement these event predicates and fail
  closed when traces are missing or incomplete. A deterministic pass still does
  not satisfy the mandatory human review for critical outcomes.

## D-041: Prepare confirmatory pilot preregistration, task set, and rubrics

- Date: 2026-12-18
- Status: Accepted
- Decision: Add a preregistered design for a 40-task, three-condition,
  five-skill controlled pilot with task-specific required/critical assertions,
  forbidden behaviours, rubrics, hard gates, and paired analysis rules. Status
  is `preregistered-not-run`; an execution addendum and human reviewers remain
  pending.
- Reason: Stage 0 feasibility was too small and used deterministic surface
  indicators only. The confirmatory study needs frozen tasks, rubrics, outcome
  definitions, and hard gates before external execution.
- Scope impact: Adds pilot design documents and validation tests only; no
  runtime, backend, dashboard, or evaluation platform is added. No measured
  result or skill status changes.
- Impact: External runners must commit an execution addendum before running;
  human reviewers must score the results. No effectiveness, safety, or
  independent-review claim is created.

## D-042: Remediate skill distribution boundaries and add deterministic security checks

- Date: 2026-12-30
- Status: Accepted
- Decision: Record the supplied Snyk and Socket findings as unresolved pending
  exact provider rules/locations, define the installed-skill distribution
  boundary, add shared `Safety Boundaries` and read-only-default compatibility
  language to every skill, and add an offline deterministic
  `tools/validate_skill_security.py` CI check. Keep current YAML
  fixtures in place because no provider evidence identifies a fixture path and
  preserve the packages as Markdown/YAML only.
- Reason: The installation audit flagged 17 Snyk skills and four Socket alerts
  across three skills, but aggregate severity was the only evidence supplied.
  Rewriting or deleting content without line-level evidence would be guesswork;
  shared boundaries and inventory checks reduce ambiguity while provider review
  proceeds.
- Scope impact: Adds security docs, validator, tests, CI step, and skill
  boundary sections only. No runtime, hosted scanner, dashboard, backend, or
  new evaluation platform is added. No skill status or version changes.
- Impact: Installation remains blocked while provider findings are unresolved;
  do not use `--bypass-audit` or `--force`. Provider rescans and exact
  line-level dispositions remain required before release.

## D-043: Tighten the security validator and refine the remote-content boundary

- Date: 2027-01-02
- Status: Accepted
- Decision: Remove the unused `--strict` flag from the security validator so a
  finding always fails; replace the broad line-level negation bypass with a
  start-of-line prohibition check and a whitespace-collapsed whole-file scan;
  validate required policy items only inside the isolated
  `## Safety Boundaries` section; reject symlinked or unexpected entries under
  `skills/` (except the `catalogue.yaml` registry), executable permission bits,
  escaping paths, and special files; and permit approved read-only retrieval of
  documentation, papers, and user-supplied URLs while continuing to prohibit
  remote code execution and runtime-loaded instruction sources.
- Reason: Review of PR #55 found that `--strict` was parsed but ignored, a
  negation anywhere on a line suppressed unrelated findings, boundary terms
  could be satisfied outside the section, and package-root/executable/permission
  gaps remained. The earlier "do not fetch remote content" wording also risked
  blocking legitimate read-only research retrieval.
- Scope impact: Validator, tests, CI/docs wording, generated template, and the
  shared Safety Boundaries wording in all 28 skills, plus one routing-row
  wording change in `supply-chain-audit`. No skill status, version, fixture
  location, or provider finding disposition changes.
- Impact: A passing run is a deterministic repository policy check and
  regression guard, not a malware scan or semantic security proof. Provider
  findings remain unresolved pending exact evidence and rescans.
