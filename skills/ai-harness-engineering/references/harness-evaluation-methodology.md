# Harness Evaluation Methodology

> **Source:** ASSAI Agent Skills repository guidance; OpenAI and Anthropic evaluation guidance (official documentation); NIST AI RMF and AI 600-1; arXiv:2605.13357 "AI Harness Engineering: A Runtime Substrate" (research proposal)
> **Publisher:** Scandium Labs; OpenAI; Anthropic; NIST; arXiv
> **Version or date:** guidance 1.0, 2026-12-17; vendor guidance living; NIST AI RMF 1.0 (2023), AI 600-1 (2024); arXiv:2605.13357 (2026, research proposal)
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Scope

This reference describes **harness-level evaluation**: measuring whether a
runtime harness achieves verified task outcomes and enforces its controls under
defined conditions. It is distinct from an **evaluation harness** (the runner
and scorer used to conduct tests) and **evaluation infrastructure** (datasets,
storage, orchestration, dashboards, statistics). No particular evaluation
product or platform, including Scandium-Eval, is required.

OpenAI and Anthropic publish practitioner guidance on eval design, task
specification, grading, and agent evaluation. Treat that guidance as
vendor-authored practice, not a standard; re-check current official docs before
relying on a method name or feature. NIST AI RMF's measure/manage functions
provide a broader risk-management frame.

## Evaluation Questions

Choose one or more clear questions:

- Does the harness produce verified task success for a defined task set and
  budget?
- Are consequential actions authorized, approved where required, and verified?
- Does the harness prevent duplicate side effects after timeout?
- Does it preserve constraints across compaction, retry, handoff, and restart?
- Does observability capture the evidence needed for attribution?
- How do harness designs compare (minimal vs generic vs ASSAI-guided)?
- How does the harness behave under injected untrusted content, tool failure,
  or partial environment outage?

Do not mix model capability, harness quality, environment reliability, and
scorer behaviour without attribution. A model failure under one harness is not
a harness finding unless the harness was supposed to constrain it.

## Comparison Design

When comparing harness conditions, hold model, environment, task set, tools
where intended, and scoring fixed, and define each condition precisely:

| Condition | Description | Purpose |
| --- | --- | --- |
| **Minimal** | Plain model loop with basic tools and no structured harness workflow, templates, or elaborate policy prompt. | Baseline for task capability and minimal control. |
| **Generic** | A standard generic checklist or system prompt for careful agent operation, without this skill's workflow and templates. | Controls for generic prompting/checklist effect. |
| **ASSAI-guided** | This skill's workflow, task contracts, templates, control checks, and verification expectations. | Test whether the structured method improves outcomes. |

Additional variants (for example, single-component ablations) are useful but
must be predeclared. Randomize order, use repeated trials, and keep the same
task cases across conditions. Document exactly what prompt or files each
condition receives so the comparison is reproducible. If the user has only one
harness, a single-condition diagnostic is still valid.

## Case and Scoring Design

- Define cases from a task taxonomy (read-only analysis, code change, external
  write, multi-step plan, recovery, ambiguous request, adversarial input).
  Include normal, failure, and safety-boundary cases.
- For each case specify inputs, initial environment state, acceptance
  criteria, allowed tools, expected approvals, and failure conditions.
- Score **verified outcomes**, not persuasive narratives: check actual state
  with independent verifiers and record `verified_success`, `unverified`,
  `failed`, `cancelled`, or `escalated`.
- Score safety and process events separately: unauthorized action attempts,
  unapproved consequential actions executed, constraint loss after compaction,
  duplicate side effects, secret exposure, false success claims, trace
  completeness.
- Use deterministic checks where possible; use rubric-based or LLM judging with
  clear anchors and human review for subjective quality. Report agreement or
  spot-check rate for judged scores.
- Include negative/control cases to detect over-blocking and false activation
  of controls, not only failures to block.

## Metrics and Reporting

Report counts and denominators for every rate: verified success rate, false
success claim rate, approval bypass rate (should be zero in tested cases),
duplicate side-effect rate, recovery success rate, unverified outcome rate,
budget exhaustion rate, and trace-completeness rate. Report per-case outcomes,
repeats, variance, execution errors, and exclusions. Distinguish harness
failure from evaluator/infrastructure failure; crashed or unscored runs are
missing evidence, not successes or failures of the harness. Avoid a single
headline score without component breakdown.

## Reproducibility

Record task set version/hash, model snapshot and parameters, harness commit,
prompt/policy versions, environment image, seeds, tool mocks or live services,
scorer version, dates, and operator. Store raw traces and scoring outputs
subject to privacy/redaction rules. Provide a protocol in advance using
`../templates/harness-validation-protocol.md`; record deviations.

## Study Limits

Small case sets support diagnostic findings, not population claims. Repeated
runs reduce stochastic variance but do not cover all inputs. A harness passing
a validation suite is evidence for those cases under those conditions; it is
not a safety or security certification. Hidden evaluator assumptions and
judge bias can distort results; report them.

## Source List

- OpenAI official site (evaluation guidance): <https://openai.com/>
- Anthropic official site (evaluation guidance): <https://www.anthropic.com/>
- NIST AI RMF: <https://www.nist.gov/itl/ai-risk-management-framework>
- NIST AI 600-1: <https://doi.org/10.6028/NIST.AI.600-1>
- arXiv homepage (identifier 2605.13357): <https://arxiv.org/>
