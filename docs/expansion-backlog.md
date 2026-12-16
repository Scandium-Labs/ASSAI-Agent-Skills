# Expansion Backlog

Status: **Proposals only** for the unshipped rows. `agent-architecture-review`,
`mcp-integration-security-review`, `rag-system-review`, `dataset-quality-audit`,
`model-documentation-review`, `injection-hardening`, and
`sycophancy-calibration` are shipped at version `0.1.0`, status `experimental`;
the remaining candidates are planning aids, not release commitments.

The library currently ships thirteen skills. The next expansion should add a small
number of distinct, maintainable packages rather than inflate the catalogue.
Every candidate must pass the [authoring standard](authoring-standard.md)
and the distinct-skill test before work starts.

## Build Order

| Order | Candidate | Domain | Priority / status | Boundary |
| --- | --- | --- | --- | --- |
| 1 | `agent-architecture-review` | Agentic Systems | Shipped, experimental | Review architecture and failure paths; not an orchestration runtime. |
| 2 | `mcp-integration-security-review` | Agentic Systems | Shipped, experimental | MCP-specific trust, authorization, tokens, consent, and transport; not general AI threat modelling. |
| 3 | `rag-system-review` | Agentic Systems | Shipped, experimental | Retrieval design, grounding, citations, freshness, and access boundaries; not a retrieval engine. |
| 4 | `dataset-quality-audit` | AI Engineering | Shipped, experimental | Provenance, rights, quality, leakage, labels, bias, privacy, and documentation. |
| 5 | `model-documentation-review` | AI Engineering | Shipped, experimental | Model cards, datasheets, evaluation traceability, limitations, ownership, and change control. |
| 6 | `dataset-provenance-review` | AI Engineering | Deferred | Provenance is covered inside `dataset-quality-audit`; split only if a distinct workflow emerges. |
| 7 | `model-card-authoring` | AI Engineering | P1 | Structured model documentation creation; distinct from documentation review. |
| 8 | `ai-system-documentation` | Governance | P2 | System descriptions, intended use, limitations, and oversight notes. |
| 9 | `ai-risk-assessment` | Governance | P2 | Hazards, affected parties, assumptions, mitigations, and residual risk. |
| 10 | `sae-feature-analysis` | Research | P2 | Feature stability, splitting, absorption, and controlled interpretation. Start as a reference module if the distinct-skill test fails. |
| 11 | `ai-integration-review` | AI Engineering | P2 | AI features in an existing product, API boundaries, fallbacks, and user control. |

## Candidate Gates

Before a candidate becomes a package, record:

1. A recurring user task and target audience.
2. Why an existing skill cannot cover it.
3. Distinct activation and non-activation conditions.
4. A distinct workflow and output.
5. Primary or official sources, with version and status.
6. A strong, weak, and edge-case example.
7. Positive, negative, ambiguous, multi-skill, and quiet fixtures.
8. Safety, privacy, and authorisation boundaries.
9. A named maintainer.
10. A plan for runtime installation and review.

A candidate that cannot meet these gates stays a proposal or becomes a
reference inside an existing skill.

## First Release Target

The first Agentic Systems wave is complete:

- `agent-architecture-review`
- `mcp-integration-security-review`
- `rag-system-review`

All three ship independently as `0.1.0` `experimental` with their own examples,
fixtures, source metadata, and compatibility notes. No pack is required until
individual installation is verified.

The AI Engineering wave has started with:

- `dataset-quality-audit`
- `model-documentation-review`

Both ship independently as `0.1.0` `experimental`. The next candidates there are
`dataset-provenance-review` if justified as distinct, and
`model-card-authoring`.

## Phase 1 Specialist Additions

Shipped at `0.1.0` `experimental`:

- `injection-hardening` (AI Security) — prompt-injection test matrix, controls,
  defence placement, and bounded findings.
- `sycophancy-calibration` (AI Alignment) — paired sycophancy tests and
  confidence-calibration buckets.

## Not Started

The following remain later opportunities, not active work:

- Data and model lifecycle beyond the two shipped AI Engineering skills.
- AI engineering architecture and reliability skills.
- Governance, risk, and impact skills.
- Advanced research packages.
- Healthcare, financial, education, legal, industrial, and public-sector
  profiles.

Industry profiles require a qualified domain reviewer. Do not create them
before the general technical skills are useful and reviewed.
