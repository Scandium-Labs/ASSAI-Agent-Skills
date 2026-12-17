# Routing Subset Self-Review — 2026-12-17

Status: **SELF_REVIEWED, AI-assisted**. Not human-reviewed, not a full-suite
result, and not an effectiveness or safety claim.

## Run

- Run ID: `2026-12-17-routing-subset-self-review`
- Suite: `assai-routing-v1` (`evals/routing/cases.yaml`), stratified subset of
  24 of 48 cases
- Runtime: OpenCode v2.4.5
- Model: `freepi/deepseek-v4.1-flash`
- Skill commit: `8832ab85051646fd987a6fd8da18bd197cfccd4a`
- Skills tree hash: `9591bdd66f6a46e90a2f2ac966171f89ef32ae1a2fb5761a3a859385a7ee32a0`
- Suite hash: `e2702cd3dd7f12dcbc0dcbddf1a05414c1950c3f50b7aea31cc70b70e8ec9631`
- Trials: 24 distinct tasks, 1 repeat each
- Environment: all 28 skills installed under `.opencode/skills/`; disposable
  directory per case; no OS network sandbox; synthetic prompts only
- Local transcripts: restricted temporary storage, not committed

## Composition

| Kind | Cases |
| --- | ---: |
| Canonical | 6 |
| Negative | 6 |
| Near-miss | 8 |
| Ambiguous | 2 |
| Multi-skill | 2 |
| **Total** | **24** |

## Results

| Measure | Result | Wilson 95% interval |
| --- | --- | --- |
| Completed runs | 17/24 | — |
| Timeouts at 75s | 7/24 | — |
| True rate-limit runs | 0/24 | — |
| Cases where any skill loaded | 12/24 | — |
| Cases where no skill loaded | 12/24 | — |
| Recall@1 (canonical + near-miss) | 9/14 | 0.388–0.837 |
| Recall@3 (canonical + near-miss) | 9/14 | 0.388–0.837 |
| Precision@1 (loaded slots) | 10/12 | 0.552–0.953 |
| Precision@3 (loaded slots) | 10/16 | 0.386–0.815 |
| False-trigger rate (negative cases) | 0/6 | 0.000–0.390 |
| Miss rate (canonical + near-miss) | 5/14 | 0.163–0.612 |
| Near-miss boundary accuracy | 4/8 | 0.215–0.785 |
| Multi-skill exact set | 0/2 | 0.000–0.658 |
| Ambiguous clarified | 2/2 | 0.342–1.000 |

Precision@k is computed over loaded slots only because it is undefined when
no skill is selected. The 12 no-selection cases include both ambiguous prompts
(which correctly asked clarifying questions) and several misses or timeouts.

## Key Observations

- All six negative prompts produced no skill activation: false-trigger rate
  0/6.
- Canonical exact-set accuracy was 3/6. Wrong activations included
  `injection-hardening` + `rag-system-review` for an AI security threat-model
  prompt, and `circuit-intervention-test` for an interpretability critique.
- The `ai-harness-engineering` canonical prompt loaded the expected skill plus
  `agent-architecture-review` and `mcp-integration-security-review` before
  timing out.
- Near-miss boundary accuracy was 4/8. Four near-miss cases loaded no skill;
  one loaded the expected skill plus the forbidden neighbour.
- Both ambiguous prompts were classified `clarified`: the responses asked
  discriminating questions or stated missing context.
- Both multi-skill prompts failed exact-set: one selected only
  `mcp-integration-security-review`, the other timed out with no selection.
- Selection was parsed from OpenCode stderr `Skill "<name>"` events. Output
  quality and instruction following were not scored.

## Self-Review Limitations

- No human reviewed these runs; `SELF_REVIEWED` means AI-assisted parsing and
  reading of outputs, not independent review.
- Only 24 of 48 suite cases were executed, with one repeat, one model, one
  runtime, and one date.
- Seven runs timed out at 75 seconds; selection observed before timeout is
  included, and timeouts are reported separately. Completed-only sensitivity:
  Recall@1 4/8, Precision@1 5/7 loaded slots, false-trigger 0/6, near-miss
  boundary 2/4, multi-skill exact set 0/1. Small denominators mean neither
  view is a stable estimate.
- Wide Wilson intervals and tiny denominators make these exploratory numbers
  only.
- Public descriptions must not present these results as reviewed routing
  validation or as proof that skills work in other runtimes.
