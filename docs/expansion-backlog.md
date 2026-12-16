# Expansion Backlog

Status: **Proposals only** for the unshipped rows. `agent-architecture-review`,
`mcp-integration-security-review`, and `rag-system-review` are shipped at
version `0.1.0`, status `experimental`; the remaining candidates are planning
aids, not release commitments.

The library currently ships nine skills. The next expansion should add a small
number of distinct, maintainable packages rather than inflate the catalogue.
Every candidate must pass the [authoring standard](authoring-standard.md)
and the distinct-skill test before work starts.

## Build Order

| Order | Candidate | Domain | Priority / status | Boundary |
| --- | --- | --- | --- | --- |
| 1 | `agent-architecture-review` | Agentic Systems | Shipped, experimental | Review architecture and failure paths; not an orchestration runtime. |
| 2 | `mcp-integration-security-review` | Agentic Systems | Shipped, experimental | MCP-specific trust, authorization, tokens, consent, and transport; not general AI threat modelling. |
| 3 | `rag-system-review` | Agentic Systems | Shipped, experimental | Retrieval design, grounding, citations, freshness, and access boundaries; not a retrieval engine. |
| 4 | `dataset-provenance-review` | Data and Model Lifecycle | P1 | Sources, rights, lineage, transformations, versions, and gaps. |
| 5 | `model-card-authoring` | Data and Model Lifecycle | P1 | Structured model documentation; not a model registry. |
| 6 | `dataset-quality-audit` | Data and Model Lifecycle | P1 | Duplicates, missingness, labels, representativeness, and contamination signals. |
| 7 | `ai-system-documentation` | Governance | P2 | System descriptions, intended use, limitations, and oversight notes. |
| 8 | `ai-risk-assessment` | Governance | P2 | Hazards, affected parties, assumptions, mitigations, and residual risk. |
| 9 | `sae-feature-analysis` | Research | P2 | Feature stability, splitting, absorption, and controlled interpretation. Start as a reference module if the distinct-skill test fails. |
| 10 | `ai-integration-review` | AI Engineering | P2 | AI features in an existing product, API boundaries, fallbacks, and user control. |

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
individual installation is verified. The next expansion target is Data and
Model Lifecycle (`dataset-provenance-review` first).

Each ships independently, with its own examples, fixtures, source metadata,
and compatibility notes. No pack is required until individual installation is
verified.

## Not Started

The following remain later opportunities, not active work:

- Data and model lifecycle beyond the first three candidates.
- AI engineering architecture and reliability skills.
- Governance, risk, and impact skills.
- Advanced research packages.
- Healthcare, financial, education, legal, industrial, and public-sector
  profiles.

Industry profiles require a qualified domain reviewer. Do not create them
before the general technical skills are useful and reviewed.
