# Harness Taxonomy

> **Source:** ASSAI Agent Skills repository guidance; arXiv:2605.13357 "AI Harness Engineering: A Runtime Substrate" (research proposal, not a standard); UNU 2026 harness governance report (as identified in project brief; verify exact title and identifier); OWASP Top 10 for Agentic Applications 2026; NIST AI RMF and NIST AI 600-1
> **Publisher:** Scandium Labs; arXiv; United Nations University; OWASP; NIST
> **Version or date:** guidance 1.0, 2026-12-17; arXiv:2605.13357 (2026, research proposal); UNU 2026; OWASP 2026; NIST AI RMF 1.0 (2023) and AI 600-1 (2024)
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Scope

This reference fixes the vocabulary used by `ai-harness-engineering`. It
prevents category errors where model behaviour, runtime behaviour, environment
state, platform capabilities, architecture descriptions, and evaluation
machinery are treated as one thing.

## Core Distinctions

| Term | Definition | What it owns | What it does not own |
| --- | --- | --- | --- |
| **Model** | Trained weights, inference configuration, and model API behaviour. | Token prediction, learned capabilities, refusals, model-side safety training. | Tool permissions, loops, memory policy, retries, approvals, state verification. |
| **Harness** | Runtime software and policy that wraps the model and executes agent work. | Task contracts, context assembly, tool interface and dispatch, memory and state, control loop, identity and permissions, isolation boundary selection, approvals, verification, traces. | The policy learned by the model, external world state, or underlying host infrastructure. |
| **Environment** | Where actions take effect: filesystem, network, services, OS, containers, databases, external APIs, physical world. | Actual state, side effects, external failures, data and service availability. | Harness decision logic or platform control-plane identity. |
| **Platform** | Hosting and infrastructure substrate: cloud, identity provider, secrets manager, orchestration, sandbox runtime, telemetry backend. | Availability, isolation primitives, credential custody, logging transport, resource enforcement. | Task-specific policy, context policy, or verification of task outcomes. |

A useful test: a change to the **model** alters learned behaviour; a change to
the **harness** alters how any model's outputs are constrained, grounded,
executed, observed, or verified; a change to the **environment** alters the
world in which actions land; a change to the **platform** alters the substrate
that runs and observes the harness.

## Evaluation Harness and Evaluation Infrastructure

- An **evaluation harness** is a test runner and scorer that presents fixed
  cases to a target system and records results under defined conditions. It is
  instrumentation for measuring something else, not the production agent
  runtime under review. A harness review may inspect how the agent runtime is
  evaluated, but must not confuse the scorer with the runtime being scored.
- **Evaluation infrastructure** is the surrounding system: dataset storage,
  case versioning, experiment orchestration, trace capture, dashboards,
  statistics, access control, and reproducibility records. It supports many
  evaluations and owns its own failure modes (leakage, stale fixtures, scorer
  bugs, missing denominators).
- The same codebase can host both an agent runtime and an evaluation runner.
  Separate their trust boundaries and evidence. A defect in a scorer is an
  evaluation-infrastructure finding, not a runtime finding, unless the scorer
  is itself exposed to untrusted input in production.
- No evaluation platform, including Scandium-Eval, is mandatory. Any runner
  that produces reproducible, attributable evidence is acceptable.

## Architecture Review versus Harness Engineering

**Architecture review** asks whether the design makes sense: roles,
responsibilities, planning and control flow, state ownership, tool boundaries,
human oversight placement, and failure recovery at the design level. **Harness
engineering** goes deeper into the runtime mechanisms and their enforcement:
concrete task contracts, context compilation, tool schemas and dispatch,
state machines, loop and budget implementation, authorization code paths,
sandbox configuration, trace fields, verification checks, and reproduced
behaviour under test.

The two overlap and should be sequenced. Use `agent-architecture-review` for a
design-level critique; use this skill when the question depends on runtime
enforcement, configuration, implementation, traces, or harness comparisons.

## Boundary Map

| Neighbouring skill | Owns | Handoff from this skill |
| --- | --- | --- |
| `agent-architecture-review` | Overall agent design, roles, multi-agent topology, planning, oversight placement. | Hand off broad design critique once harness-specific questions are isolated. |
| `mcp-integration-security-review` | MCP transport, authorization flow, token audience, consent, server trust. | Keep harness-level authority and isolation findings; defer protocol and token mechanics to the MCP review. |
| `rag-system-review` | Corpus quality, chunking, retrieval, grounding, access control in retrieval. | Review how retrieved context is labelled and bounded at runtime; defer retrieval quality. |
| `app-security-audit` | Application code vulnerabilities and secure implementation. | Report harness security requirements and observed enforcement gaps; route source-level vulnerability audit. |
| `repository-security-audit` | CI/CD, dependencies, containers, repository settings, supply chain hygiene. | Note supply-chain exposure at the harness boundary; route repository scanning. |
| `ai-safety-evaluation` | Harm models, safeguard effectiveness, refusal quality, high-impact reliability. | Review safety controls implemented in the runtime; route measurement of harm and refusal behaviour. |
| `alignment-evaluation` | Behavioural tests of instruction hierarchy, sycophancy, correction, and model compliance. | Review runtime constraints and oversight; do not claim model alignment from a control check. |
| `interpretability-analysis` | Internal mechanisms, probes, circuits, causal interventions. | Stay at observable runtime behaviour; route mechanism questions. |

## Research and Governance Sources

- **arXiv:2605.13357, "AI Harness Engineering: A Runtime Substrate"** is
  treated here as a **research proposal**, not a standard or settled taxonomy.
  Use its framing critically and cite it as a preprint.
- The **UNU 2026 harness governance report** is cited as identified in the
  project brief. Its exact title, authors, and identifier were not re-verified
  at authoring time; confirm them before external citation. Its governance
  relevance is that harnesses mediate model behaviour and therefore require
  accountability, documentation, and oversight beyond model-only governance.
- **OWASP Top 10 for Agentic Applications 2026** provides agentic risk
  categories for classification, not a compliance checklist.
- **NIST AI RMF** and **NIST AI 600-1** provide risk-management vocabulary and
  generative-AI risk considerations; they do not prescribe a harness design.

## Source List

- arXiv homepage (search identifier 2605.13357): <https://arxiv.org/>
- United Nations University: <https://unu.edu/>
- OWASP Top 10 for Agentic Applications 2026: <https://genai.owasp.org/top-10-for-agentic-applications-2026/>
- NIST AI Risk Management Framework: <https://www.nist.gov/itl/ai-risk-management-framework>
- NIST AI 600-1 Generative AI Profile: <https://doi.org/10.6028/NIST.AI.600-1>
