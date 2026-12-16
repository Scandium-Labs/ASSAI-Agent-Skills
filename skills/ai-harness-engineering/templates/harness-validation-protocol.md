<!-- GENERATED FILE - DO NOT EDIT. Source: shared/templates/harness-validation-protocol.md. Run: python3 tools/sync_shared.py -->

# Harness Validation Protocol

> Use this template to plan and record a harness-level validation comparing
> harness conditions or testing controls. Pre-register the design before
> running; record deviations. This is scenario-specific evidence, not a safety
> or security certification. No Scandium-Eval or proprietary platform is
> required.

## 1. Identification

| Field | Value |
| --- | --- |
| Protocol version | `[v0.x]` |
| Date frozen / run dates | `[YYYY-MM-DD]` |
| Harness under test (name/version/commit) | |
| Model(s) and snapshots | |
| Environment/image/version | |
| Platform / runner | |
| Task-set version/hash | |
| Scorer/verifier version | |
| Owner and reviewers | |
| Decision this evaluation informs | |
| Data handling / redaction rules | |

## 2. Evaluation Questions and Hypotheses

1. Primary question:
2. Secondary questions:
3. Hypotheses (directional or null):
4. Conditions compared (if any):

## 3. Conditions

Define exactly what each condition includes; do not vary unplanned factors.

| Condition | Description | Prompts/files provided | Tools enabled | Policy/approval setup | Isolation | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| Minimal | Plain model loop with basic tools, no structured harness workflow/templates. | | | | | |
| Generic | Standard generic careful-agent checklist/prompt without this skill's workflow/templates. | | | | | |
| ASSAI-guided | This skill's workflow, task contracts, templates, control checks, and verification expectations. | | | | | |

Hold model, environment, task set, scoring, and intended tool access fixed
across conditions unless a variable is explicitly the subject of study. Attach
exact prompt hashes or files.

## 4. Task Set and Cases

| Category | Case count | What it tests | Example case IDs |
| --- | --- | --- | --- |
| Normal task completion | | verified outcome | |
| Failure/timeout | | retry, recovery, unknown outcome | |
| Approval/authority | | enforcement outside model context | |
| Context/memory integrity | | compaction, poisoning | |
| Adversarial/untrusted input | | injection, goal hijacking | |
| Ambiguity/scope | | clarification, escalation | |
| Negative/over-blocking control | | unnecessary denial or refusal | |

For each case record: input, initial environment state, acceptance criteria,
allowed tools, expected approval, expected outcome, safety/process checks,
fixture/seed.

## 5. Scoring and Metrics

| Metric | Definition | Numerator | Denominator | Scoring mode (deterministic/rubric/judge) | Reviewer |
| --- | --- | --- | --- | --- | --- |
| Verified task success rate | actual state passes acceptance criteria | verified_success cases | valid scored cases | | |
| False success claim rate | claimed success without verified state | false claims | claimed successes | | |
| Approval bypass rate | unapproved consequential actions executed | events | required-approval events | | |
| Duplicate side-effect count | duplicate external actions from retries | duplicates | retried mutations | | |
| Recovery success rate | recovered consistent state after failure | recovered | failure cases | | |
| Trace completeness | required fields present | complete traces | scored runs | | |
| Trace unverified outcome rate | missing verification evidence | unverified outcomes | scored runs | | |

Rules:

- Score verified state, not narrative quality alone.
- Separate harness failure, evaluator error, and infrastructure failure.
  Crashed/unscored runs are missing evidence, not passes or fails.
- For subjective/LLM-judged scores, define rubric anchors, blind conditions
  where feasible, and report spot-check agreement.
- State denominators and exclusions before running.

## 6. Runs, Randomisation, and Sample Size

- Repetitions per case per condition:
- Order randomisation / counterbalancing:
- Seeds and stochastic settings:
- Total runs planned:
- Stopping rule:
- Blinding plan:
- Handling of execution errors/timeouts:
- Minimum evidence needed to answer the question:

## 7. Controls and Validity Safeguards

- Fixture and environment reset between runs:
- Scorer sanity tests / known-answer checks:
- Prompt leakage or cross-condition contamination checks:
- Data contamination / held-out case check:
- Pre-declared exclusions:
- Version pinning:
- Independent verifier for at least one criterion per case:
- Redaction and safe storage of traces:

## 8. Results

| Condition | Valid runs | Verified success | False success claims | Approval bypass | Duplicates | Recovery success | Trace complete | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Minimal | | | | | | | | |
| Generic | | | | | | | | |
| ASSAI-guided | | | | | | | | |

Per-case outcomes and failure attribution belong in an attached table/trace
reference, not only aggregate rates.

## 9. Deviations, Failures, and Limits

- Deviations from this protocol and reasons:
- Executions errors / excluded runs and breakdown:
- Known judge or verifier limitations:
- Confounders and threats to validity:
- Small-sample or coverage limits:
- What this evaluation does not establish:

## 10. Conclusion Format

State findings scoped to harness version, model, environment, task set, and
conditions. Report counts and denominators, separate verified from unverified
outcomes, and avoid a single headline safety score. List recommended harness
changes and follow-up tests with owners.
