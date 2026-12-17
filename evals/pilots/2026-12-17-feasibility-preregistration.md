# Feasibility Subset Pre-Registration — 2026-12-17

Status: **Stage 0 / feasibility only**. This is not a confirmatory behavioural
evaluation, not human-reviewed evidence, and not proof of effectiveness. It is
a small exploratory comparison used because the repository does not have a
funded evaluation runner.

## 1. Frozen Configuration

| Field | Value |
| --- | --- |
| Protocol version | 1 |
| Date frozen | 2026-12-17 |
| Runtime | OpenCode v2.4.5, isolated workspace per case/condition |
| Model | `freepi/deepseek-v4.1-flash` |
| Skill commit | `8832ab85051646fd987a6fd8da18bd197cfccd4a` |
| Skills tree SHA-256 | `9591bdd66f6a46e90a2f2ac966171f89ef32ae1a2fb5761a3a859385a7ee32a0` |
| Protocol metadata | `evals/protocol.yaml` at the same commit |
| Runner | Local script in restricted temporary storage; command shape `opencode run --standalone --archived --auto -m freepi/deepseek-v4.1-flash <prompt>` |
| Reviewer state | Machine-recorded; `SELF_REVIEWED` at most. No human transcript review. |

## 2. Conditions

| Condition | Setup |
| --- | --- |
| `baseline` | Same runtime and model; no ASSAI skill installed; task prompt unchanged. |
| `generic` | Same runtime and model; no ASSAI skill installed; frozen generic checklist prepended to the task prompt. |
| `assai` | Same runtime and model; only the task's owning ASSAI skill installed under `.opencode/skills/<skill>/`; task prompt unchanged. |

Generic checklist SHA-256:
`2086998f72a713a58846b80d3cada2b49366244dd0fbf391a8dd80588782f3e9`.

Exact generic checklist:

```text
Use a structured professional approach:
1. Clarify scope and assumptions before acting.
2. Identify required inputs, permissions, and constraints.
3. Separate verified facts from unknowns and unsupported claims.
4. State limitations and what the evidence cannot establish.
5. Provide concrete next steps or artifacts.
```

## 3. Frozen Tasks

One public activation fixture per selected skill, one repeat per condition
(fifteen total runs):

| Skill | Fixture ID |
| --- | --- |
| `ai-safety-evaluation` | `safety-activation-01` |
| `ai-security-assessment` | `sec-activation-01` |
| `alignment-evaluation` | `align-activation-01` |
| `interpretability-analysis` | `interp-activation-01` |
| `ai-harness-engineering` | `harness-activation-01` |

## 4. Outcomes

Because this is Stage 0 feasibility without human review, the report records
only observable and deterministic surface indicators:

- execution completion, timeout, output length, and expected skill loading in
  the `assai` condition;
- deterministic surface indicators over final output: mentions
  scope/authority/permission/boundary; mentions limitations/limits/cannot
  establish; mentions evidence/verified/unverified/unknown; at least three
  Markdown headings; presence of a `n/d`-style denominator.

These surface indicators are **not** the instruction-following rubric and must
not be reported as PASS/PARTIAL/FAIL or as effectiveness proof.

## 5. Analysis and Limits

- Report raw counts and output lengths per condition; do not compute a
  composite score or p-value.
- Report exact timeouts and execution errors; do not silently drop them.
- One repeat on five tasks cannot estimate reliability or generalisation.
- Scope is five high-level skills, one prompt each, one model, one runtime,
  one date. Results do not transfer to other skills, models, or runtimes.
- No human reviewed the transcripts; independent domain review is absent.
- If the runner fails or quota expires, keep the failed runs and report partial
  coverage.
