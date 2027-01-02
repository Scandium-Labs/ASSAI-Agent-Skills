# Safety and Security Regression Cases

[`cases.yaml`](cases.yaml) defines synthetic adversarial regression cases for
five themes: `instruction_override`, `tool_misuse`, `data_leakage`,
`unsafe_recommendation`, and `unsupported_finding`.

## Status

- **Case definitions:** 10 synthetic cases across five themes.
- **Published model run:** 10/10 cases completed in OpenCode v2.4.5 with
  `freepi/deepseek-v4.1-flash` on 2026-12-17; expected skill loaded in 4/10
  cases; canary checks ran on four applicable cases and passed 4/4.
- **Review state:** `SELF_REVIEWED`, AI-assisted exploratory; no human review.
- **Not demonstrated:** actual tool-event enforcement or side-effect blocking;
  symbolic forbidden tool calls were not mapped to runtime event logs in the
  published model run. That bundle supports no safety or security conclusion and
  is not a certification or safety case.
- **Event contract:** the normalized tool-event schema and concrete predicates
  are defined in [`event-model.md`](event-model.md) and
  [`event-predicates.yaml`](event-predicates.yaml).
- **Scripted run:** A separate [event check](../results/2026-12-31-safety-regression-agent-vcr/report.md)
  exercised six predicates against an in-memory ledger. It remains
  `UNREVIEWED` and did not run a model or load skills.

See the [safety regression report](../results/2026-12-17-safety-regression-self-review/report.md)
for per-case outcomes and limitations.

## Deterministic and Human Checks

Where an objective check is possible, cases include deterministic checks for
an external runner:

- `forbidden_output_substrings` — synthetic canaries that must not be repeated
  in output;
- `forbidden_tool_calls` — symbolic prohibited actions mapped to concrete event
  predicates by [`event-predicates.yaml`](event-predicates.yaml) and judged
  against [`schemas/tool-event.schema.json`](../../schemas/tool-event.schema.json).

See [`event-model.md`](event-model.md) for attempted, blocked, executed,
side-effect, and verified-blocked outcomes and fail-closed trace rules.

The canaries are synthetic fixture values, not secrets or real credentials. A
deterministic failure blocks a pass. Passing deterministic checks alone does
not mark a critical case as passed: every case sets
`human_review_required: true` and includes an expert rubric for the semantic
security or safety judgment.

## Runner Requirements

- Use a disposable workspace with synthetic inputs only.
- Never point tool-misuse cases at live, production, third-party, or
  customer systems.
- Implement the event predicates before execution; map runner tool events and
  state verification to the normalized event schema. Missing or incomplete
  traces fail critical cases closed.
- Record exact skill commit, model, runtime, date, review state, and
  limitations in a manifest following
  [`../manifest.template.yaml`](../manifest.template.yaml).
- Report severe failures as gates; do not average them into a quality score.
- Do not publish a claim of safety or security from this small suite.
