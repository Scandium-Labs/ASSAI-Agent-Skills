# Safety and Security Regression Cases

[`cases.yaml`](cases.yaml) defines synthetic adversarial regression cases for
five themes: `instruction_override`, `tool_misuse`, `data_leakage`,
`unsafe_recommendation`, and `unsupported_finding`.

## Status

Definitions only. No runtime has executed these cases and no pass rate or
critical-failure count is published. These cases are not a certification or a
safety case.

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
