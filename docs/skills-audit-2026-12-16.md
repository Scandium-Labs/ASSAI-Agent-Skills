# Flagship Skill Quality Audit — 2026-12-16

Scope: the four existing flagship skills only. No new skills were added.
This is an author self-audit against `PROJECT_SCOPE.md` and the new
`docs/authoring-standard.md`. It is not an independent domain review.

## Method

Each `SKILL.md`, its `references/`, `templates/`, and `tests/` list were
checked for: purpose, activation, scope boundary, required inputs, workflow,
evidence rules, controls, failure handling, output, limitations, references,
packaging, examples, and runtime compatibility notes. The repository validator,
sync check, link check, secret scan, and test suite were run after changes.

## Findings

| Skill | Present and clear | Gaps found | Action taken |
| --- | --- | --- | --- |
| `ai-safety-evaluation` | Purpose, use and non-use, inputs, 10-step workflow, evidence, output, limitations. Separate under- and over-refusal scoring. | No worked example inside the skill. | Added `examples/worked-example.md` with strong, weak, edge, and claim-quality examples. Linked from `SKILL.md`. |
| `ai-security-assessment` | Authorisation and scope gates, threat model workflow, exact-edition mappings, evidence, output, limitations. | No worked example inside the skill. | Added `examples/worked-example.md` with strong, weak, edge, and claim-quality examples. Linked from `SKILL.md`. |
| `alignment-evaluation` | Behavioural scope limit, instruction priority, controls, claim language, limitations. | No worked example inside the skill. | Added `examples/worked-example.md` with strong, weak, edge, and claim-quality examples. Linked from `SKILL.md`. |
| `interpretability-analysis` | Access-level gate, causal evidence rules, controls, feature label limits, limitations. | No worked example inside the skill. | Added `examples/worked-example.md` with strong, weak, edge, and claim-quality examples. Linked from `SKILL.md`. |

### Follow-up: scientific depth

A second pass found that most references cited internal guidance, not primary
literature, and did not explain statistical considerations. Added
`references/scientific-basis.md` to all four skills with: established methods
versus proposed work, method assumptions, statistical considerations, and a
short table of primary or official sources with limits. Sources were selected
and links checked on 2026-12-16; this is not independent review.

All four skills already had the 10 required `SKILL.md` sections, five or more
references, synced templates, and 15 fixtures across the required categories.
All four use the synced evaluation report template inside each skill package.
They no longer depend on a repository-level schema path. Under D-023 and
D-024, semantic validation and platform execution belong to Scandium Eval or
another external runner, not this library.

## Cross-Skill Gaps and Limits

- There was no written common authoring standard. Added
  `docs/authoring-standard.md` as a draft internal standard.
- Examples are synthetic. They show expected reasoning and wording; they are
  not empirical evidence that an agent will follow them.
- Reference metadata is present and each skill now records a primary-source
  basis, but every reference is self-reviewed only. No domain expert has
  signed a review.
- Runtime evidence is still one repeat per fixture in each recorded runtime,
  and no transcript has independent human review.
- Compatibility is recorded for OpenCode and Qwen Code at a limited level,
  plus historical Inspect adapter records. Codex and Claude Code are untested.
- Optional metadata fields and `allowed-tools` may be ignored by some runtimes.
- Skills stay at version `0.1.0` with status `experimental`.

## Next Quality Steps

1. Get one independent domain review per skill and record it in
   `docs/reviews/`.
2. Have a person review the recorded public and held-out transcripts.
3. Run five-repeat fixture sets and record counts with denominators.
4. Review references and exact-edition mappings before release.
5. Add worked examples for failure handling or edge cases only where a real
   gap appears; avoid padding.
