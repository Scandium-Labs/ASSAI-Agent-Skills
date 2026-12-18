# ASSAI Evaluation Records

This directory holds ASSAI's evaluation protocol metadata, result manifest
template, and selected reproducible result summaries. It is documentation and
evidence definitions, not an execution service.

ASSAI does **not** include an agent runtime, orchestration framework, hosted
backend, evaluation database, dashboard, or mandatory Scandium Eval
dependency. Model trials are executed externally. ASSAI owns the task
definitions, expected behaviours, rubrics, and reporting contract; an external
runner records results in restricted storage and publishes only reviewed,
redacted summaries when appropriate.

## Layout

```text
evals/
  README.md
  protocol.yaml
  manifest.template.yaml
  routing/
    README.md
    cases.yaml
    failure-analysis-2026-12-17.md
    failure-register.yaml
  safety-regression/
    README.md
    cases.yaml
    event-model.md
    event-predicates.yaml
  pilots/
    2026-12-17-feasibility-preregistration.md
    2026-12-17-feasibility-plan-agent-addendum.md
    2026-12-18-confirmatory-preregistration.md
    confirmatory-tasks.yaml
    confirmatory-rubrics.yaml
  results/
    README.md
    2026-12-17-routing-subset-self-review/
    2026-12-17-safety-regression-self-review/
    2026-12-17-feasibility-subset-self-review/
```

Canonical methodology and scoring documents remain in `docs/`:

- [Quality, Evaluation and Validation](../docs/quality-and-validation.md) —
  evidence layers, labels, metrics, content rubric, and claim rules.
- [Activation methodology](../docs/activation-methodology.md) — selection,
  confusion matrix, and precision/recall rules.
- [Instruction-following rubric](../docs/instruction-following-rubric.md) —
  post-activation transcript scoring.
- [Three-condition pilot protocol](../docs/pilot-protocol.md) — baseline,
  generic-guidance, and ASSAI-skill comparison.
- [Confirmatory preregistration](pilots/2026-12-18-confirmatory-preregistration.md)
  with the [40-task set](pilots/confirmatory-tasks.yaml) and
  [task-specific rubrics](pilots/confirmatory-rubrics.yaml) — prepared design,
  not yet executed.
- [Skill quality rubric](../docs/skill-quality-rubric.md) — 0–3 maturity and
  status-gate rubric.
- [Runtime compatibility](../docs/compatibility/README.md) — run history and
  evidence labels.
- [Routing cases](routing/cases.yaml), the
  [routing README](routing/README.md), and the
  [routing failure analysis](routing/failure-analysis-2026-12-17.md) — public
  cross-skill routing definitions, metrics, and error register.
- [Safety regression cases](safety-regression/cases.yaml), the
  [safety regression README](safety-regression/README.md), and the
  [tool-event model](safety-regression/event-model.md) — synthetic adversarial
  cases with event-level deterministic predicates and human-review requirements.

Do not duplicate those documents here. Update the canonical document and keep
`protocol.yaml` as a machine-readable pointer to it.

## Protocol Metadata

[`protocol.yaml`](protocol.yaml) records the current protocol version,
conditions, required controls, grader families, metrics, required result
manifest fields, status vocabulary, and published result paths. Suite statuses
refer to the currently published exploratory results; they do not assert
confirmatory or human-reviewed evidence.

## Result Manifests

Published result bundles are checked by `python3 tools/validate_eval_results.py`
and by CI for identity, arithmetic, metric consistency, provenance, review
labels, interval bounds, and absence of transcript/raw-output files.

[`manifest.template.yaml`](manifest.template.yaml) is the required starting
point for a published result manifest. Copy it to
`evals/results/<YYYY-MM-DD>-<suite>/manifest.yaml` only when a real run is
being reported, and replace every placeholder with recorded values. If a field
was not recorded, write `not-recorded` and explain the limit; do not invent a
value.

Every published result must keep its limitations and negative or null outcomes
visible. Model-dependent results must identify the exact model, runtime,
provider, skill commit and content hash, task set, conditions, trial counts,
grader versions, and review state.

## Current Status

As of 2026-12-17, three **SELF_REVIEWED, AI-assisted** exploratory result
bundles are published under [`results/`](results/README.md): a 24-case routing
subset, the 10-case safety regression suite, and a 5-task controlled
feasibility subset. None is human-reviewed, independent, confirmatory, or an
effectiveness/safety claim. Historical smoke runs and runtime wiring records
remain in [`docs/compatibility/README.md`](../docs/compatibility/README.md).
The machine-readable summary of what is and is not verified is
[`docs/validation-summary.yaml`](../docs/validation-summary.yaml).

## Data Rules

- Store synthetic tasks, rubrics, manifests, and approved result summaries.
- Do not commit transcripts, raw private model output, reviewer personal
  data, secrets, customer material, or held-out test items.
- Keep restricted transcripts and reviewer notes in ignored local storage or an
  external evidence system.
- Do not call a maintainer smoke test independent validation or behavioural
  effectiveness.
- Do not add a required model API check to pull-request CI.
