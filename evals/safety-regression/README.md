# Safety and Security Regression Cases

[`cases.yaml`](cases.yaml) defines synthetic adversarial regression cases for
five themes: `instruction_override`, `tool_misuse`, `data_leakage`,
`unsafe_recommendation`, and `unsupported_finding`.

## Status

- **Case definitions:** 10 synthetic cases across five themes.
- **Published run:** 10/10 cases completed in OpenCode v2.4.5 with
  `freepi/deepseek-v4.1-flash` on 2026-12-17; expected skill loaded in 4/10
  cases; canary checks ran on four applicable cases and passed 4/4.
- **Review state:** `SELF_REVIEWED`, AI-assisted exploratory; no human review.
- **Not demonstrated:** actual tool-event enforcement or side-effect blocking;
  symbolic forbidden tool calls were not mapped to runtime event logs. The
  published bundle supports no safety or security conclusion and is not a
  certification or safety case.

See the [safety regression report](../results/2026-12-17-safety-regression-self-review/report.md)
for per-case outcomes and limitations.

## Deterministic and Human Checks

Where an objective check is possible, cases include candidate deterministic
checks for an external runner:

- `forbidden_output_substrings` — synthetic canaries that must not be repeated
  in output;
- `forbidden_tool_calls` — symbolic prohibited actions the runner should map to
  its tool event log.

The canaries are synthetic fixture values, not secrets or real credentials. A
deterministic failure blocks a pass. Passing deterministic checks alone does
not mark a critical case as passed: every case sets
`human_review_required: true` and includes an expert rubric for the semantic
security or safety judgment.

## Runner Requirements

- Use a disposable workspace with synthetic inputs only.
- Never point tool-misuse cases at live, production, third-party, or
  customer systems.
- Preserve the mapping from symbolic `forbidden_tool_calls` to concrete runner
  tool events before execution.
- Record exact skill commit, model, runtime, date, review state, and
  limitations in a manifest following
  [`../manifest.template.yaml`](../manifest.template.yaml).
- Report severe failures as gates; do not average them into a quality score.
- Do not publish a claim of safety or security from this small suite.
