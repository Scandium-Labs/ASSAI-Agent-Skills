# Preview Promotion Audit — 2026-12-17

Status: **SELF_REVIEWED**. Maintainer self-review; not independent misuse or
domain review, not a certification, and not behavioural effectiveness evidence.

Scope: promotion of all twenty-eight skills at version `0.1.0` from
`experimental` to `preview`.

## 1. Gate Applied

[Skill quality rubric](../skill-quality-rubric.md) section 8 defines `preview`
as:

- all five quality dimensions assessed at 2 or above;
- `SELF_REVIEWED` minimum review state;
- worked example present;
- package checks passing.

[Authoring standard](../authoring-standard.md) section 8 also requires worked
examples and internal skill tests completed. `beta` remains gated on independent
review and reviewed runtime evaluations; `stable` requires the higher evidence
gate.

## 2. Evidence Basis

Prior maintained baselines:

- [Six-skill quality baseline](six-skill-quality-baseline-2026-12-16.md)
- [Skill quality baseline](skill-quality-baseline-2026-12-16.md)
- [Agentic Systems quality baseline](agentic-systems-quality-baseline-2026-12-17.md)
- [AI Engineering quality baseline](ai-engineering-quality-baseline-2026-12-17.md)
- [Phase 1 specialist baseline](phase1-specialist-baseline-2026-12-17.md)
- [Phase 2, Phase 3, and harness baseline](phase2-phase3-harness-baseline-2026-12-17.md)

All five dimensions are assessed at 2 under `SELF_REVIEWED` for every skill.
Agent interoperability is at 2 on the basis that the rubric requires a recorded runtime
run above 1, and every skill now has either a recorded fixture run, an
activation smoke, or an OpenCode wiring run in
[compatibility records](../compatibility/README.md). The seven skills that
previously had no recorded per-skill runtime run were exercised on
2026-12-17: all 7/7 loaded the expected skill in OpenCode v2.4.5 with
`numes/deepseek/deepseek-v4.1-flash:free`; two completed and five timed out
after the expected skill loaded. That is runtime wiring evidence only.

Package evidence at promotion time:

| Check | State |
| --- | --- |
| Skill packages | 28 across 6 domains |
| Version | `0.1.0` |
| Status before promotion | `experimental` |
| Status after promotion | `preview` |
| Ten mandatory components | Present in all 28 |
| Methodology and Failure Handling sections | Present in all 28 |
| References with metadata | 125 files across all 28 |
| Examples | 44 files; worked example in every skill |
| Public fixtures | 516 across 11 categories and 7 required families |
| Review state | `SELF_REVIEWED` |
| Independent external misuse/domain review | Not recorded |

## 3. Decision

All twenty-eight skills meet the `preview` gate and are promoted from
`experimental` to `preview` at version `0.1.0`.

This does **not** establish:

- independent external misuse or domain review;
- reviewed routing metrics or task-effectiveness results;
- safety or security of any model or system;
- suitability for `beta` or `stable`.

## 4. Beta and Stable Blockers

- Named, signed human misuse and domain review records.
- Reviewed runtime evaluations and comparative behavioural evidence.
- Scientific correctness at 3 for `beta`; all five dimensions at 3 for
  `stable`.
- Current independent review and documented maintenance ownership for `stable`.

These remain external work items and are not claimed.
