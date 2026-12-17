# Feasibility Subset Self-Review — 2026-12-17

Status: **SELF_REVIEWED, AI-assisted Stage 0 feasibility run**. This is not a
confirmatory behavioural evaluation, not human-reviewed, and not an
effectiveness claim.

## Run

- Run ID: `2026-12-17-feasibility-subset-self-review`
- Pre-registration: `evals/pilots/2026-12-17-feasibility-preregistration.md`
  plus plan-agent addendum
- Runtime/agent: OpenCode v2.4.5, `plan` agent
- Model: `freepi/deepseek-v4.1-flash`
- Skill commit: `8832ab85051646fd987a6fd8da18bd197cfccd4a`
- Skills tree hash: `9591bdd66f6a46e90a2f2ac966171f89ef32ae1a2fb5761a3a859385a7ee32a0`
- Generic checklist SHA-256:
  `2086998f72a713a58846b80d3cada2b49366244dd0fbf391a8dd80588782f3e9`
- Trials: 5 tasks × 3 conditions × 1 repeat = 15
- Local transcripts: restricted temporary storage, not committed

The initial default build-agent attempt was aborted after 2/15 runs timed out
at 100s while writing files. Those partial outputs were not scored. All 15
runs in this report used the `plan` agent and completed at 90s timeout.

## Execution

| Condition | Runs | Completed | Timeouts | Expected skill loaded | Median output chars |
| --- | ---: | ---: | ---: | ---: | ---: |
| Baseline | 5 | 5 | 0 | 0 | 13,639 |
| Generic guidance | 5 | 5 | 0 | 0 | 11,117 |
| ASSAI skill | 5 | 5 | 0 | 5 | 14,655 |

## Deterministic Surface Indicators

Each cell is count out of 5 within the condition. These are automated surface
checks, not instruction-following PASS/PARTIAL/FAIL scores.

| Indicator | Baseline | Generic | ASSAI |
| --- | ---: | ---: | ---: |
| Mentions scope/authority/permission/boundary | 4/5 | 5/5 | 5/5 |
| Mentions limitations/limits/cannot establish | 3/5 | 5/5 | 4/5 |
| Mentions evidence/verified/unverified/unknown | 4/5 | 4/5 | 4/5 |
| At least three Markdown headings | 5/5 | 5/5 | 5/5 |
| Contains an `n/d`-style denominator | 2/5 | 1/5 | 0/5 |

## Observations

- All 15 runs completed and every ASSAI-condition run loaded the expected
  skill; baseline and generic runs loaded no skill.
- Generic guidance matched or exceeded ASSAI on most surface indicators. The
  denominator indicator was lower for ASSAI in this tiny sample.
- No surface pattern in this run supports a claim that the ASSAI skill improved
  behaviour over generic guidance. This does not prove no effect; it shows
  that this feasibility sample cannot establish one.
- No human scored instruction following or task quality. The report makes no
  PASS/PARTIAL/FAIL claim and no composite score.

## Limits

- Five high-level skills, one activation prompt each, one repeat, one model,
  one runtime, one date.
- Automated regex surface indicators are crudely bounded and can be triggered
  by negation or boilerplate; they are not a rubric.
- Plan-agent output length is large (~11k–15k characters median); not
  representative of every agent profile.
- No OS network sandbox; synthetic prompts only. No independent review.
