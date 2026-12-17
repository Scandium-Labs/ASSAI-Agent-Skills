# Routing Failure Analysis — 2026-12-17

Status: **SELF_REVIEWED, AI-assisted**. This diagnoses the 24-case routing
subset; it is not a human-reviewed root-cause study or a new routing result.

Source result:
[2026-12-17-routing-subset-self-review](../../evals/results/2026-12-17-routing-subset-self-review/report.md).
Machine-readable register: [`failure-register.yaml`](failure-register.yaml).

## Summary

The 24-case subset recorded 12 failing or timed-out cases:

| Error type | Cases |
| --- | ---: |
| `wrong_skill` | 2 |
| `extra_skill` | 2 |
| `miss` | 2 |
| `multi_skill_failure` | 1 |
| `parser_error` | 2 |
| `timeout` with expected selection observed | 3 |
| **Total** | **12** |

Seven cases timed out at 75 seconds. Selection was parsed from OpenCode stderr
`Skill "<name>"` events; direct reads of `SKILL.md` are not captured by that
parser.

## Parser Verification

All 12 failing or timed-out cases were re-parsed from restricted local stderr
logs. The extracted `Skill "<name>"` events matched `summary.json`
`selected_skills` in 12/12 cases. Manual inspection found a parser limitation:
two cases read the expected skill file directly with `Read` or shell `cat` and
emitted no `Skill` tool event:

- `route-near-miss-mcp-vs-ai-security-01`: read
  `mcp-integration-security-review/SKILL.md`; no `Skill` event.
- `route-multi-skill-rag-security-01`: read both expected skill files; no
  `Skill` events.

Those two cases are classified `parser_error`, not confirmed description
failures. A future runner must capture direct reads or require the skill tool
and record both event types.

## Model/Environment Findings

- **Wrong-skill overlaps:** `ai-security-assessment` vs
  `injection-hardening`/`rag-system-review`, and `interpretability-analysis` vs
  `circuit-intervention-test`. Both are plausible boundary overlaps, but each
  was observed once and cannot justify broad description rewrites yet.
- **Over-selection:** `ai-harness-engineering` loaded alongside
  `agent-architecture-review` and `mcp-integration-security-review`; the
  harness-vs-architecture near-miss loaded both. Remediation should clarify
  runtime enforcement versus architecture review before editing descriptions.
- **Multi-skill failure:** `route-multi-skill-mcp-harness-01` loaded only the
  MCP skill; the harness half was omitted.
- **Environment leakage:** the routing runner used a workspace nested inside a
  shared temporary tree and did not isolate HOME or ambient MCP configuration.
  Several runs explored parent directories, read unrelated local files, found
  a local `repowise` MCP server, or extracted large ambient archives, producing
  timeouts and invalid evidence. These runs are runtime failures for routing
  purposes.
- **Tool-call failure:** `route-near-miss-app-vs-repository-01` failed to emit a
  valid tool call and stopped without loading a skill.
- **Pure timeouts:** three cases selected the expected skill but exceeded the
  75-second budget while still working; selection is recorded separately from
  completion.

## Remediation Order

1. Fix the runner first: isolate workspace and HOME, disable unrelated MCP
   servers, capture direct skill-file reads, and keep the timeout separate from
   selection scoring.
2. Rerun the full 48-case suite after freezing the runner; do not change skills
   based only on the two wrong-skill observations yet.
3. After the clean rerun, apply targeted description/boundary fixes only where
   misroutes repeat. The leading candidates are:
   - `circuit-intervention-test` critique scope vs `interpretability-analysis`
     broad study critique;
   - `ai-harness-engineering` runtime enforcement vs
     `agent-architecture-review` architecture;
   - MCP + harness multi-skill boundary guidance.
4. Keep all 12 cases as regression references; the public routing case IDs in
   the register must remain in `evals/routing/cases.yaml`.

## Limits

- One model, one runtime, one repeat, 24-of-48 cases, one date.
- No human reviewed the transcripts or this diagnosis.
- Environment leakage and the parser limitation mean several failures are not
  valid skill-routing evidence.
- No skill descriptions were changed in this analysis.
