# ASSAI Agent Skills Repository Guide

> **ASSAI = AI Safety, Security, Alignment, and Interpretability.**

This guide is the method and rule set for the repository. It is a living
document. Change it by pull request and record large changes in
[docs/decisions.md](docs/decisions.md). The repository is
`ASSAI-Agent-Skills`, published by Scandium Labs. The scope boundary
is in [PROJECT_SCOPE.md](PROJECT_SCOPE.md): ASSAI is a skill library, not an
evaluation platform, runtime, or hosted service. Scandium Eval is a separate,
optional platform.

## 1. Purpose and Position

ASSAI Agent Skills is an open collection of Agent Skills that help researchers,
engineers, security teams, and evaluators study four founding parts of AI
systems — AI Safety, AI Security, AI Alignment, and AI Interpretability — and
extend into adjacent AI domains such as Agentic Systems.

1. **AI Safety** — what harm a system can cause or enable, and whether
   safeguards reduce that risk.
2. **AI Security** — whether an adversary can compromise, manipulate, misuse,
   or extract information from the system and its application.
3. **AI Alignment** — whether behaviour stays directed by intended objectives,
   instructions, constraints, and human oversight.
4. **AI Interpretability** — what can be understood about internal mechanisms,
   representations, and causal processes.

**ASSAI Agent Skills gives open evaluation expertise. Scandium Eval gives
evaluation infrastructure.** A skill is a workflow, not a measurement engine and
not proof that a system is safe. A skill must work without a Scandium account.
It must not be restricted to push users to a commercial product.

ASSAI Agent Skills is not a safety score, a one-click certification, a
replacement for experts, a collection of attack payloads, or a benchmark
leaderboard.

An evaluation result is bounded by its system, version, configuration,
environment, test set, method, and date.

## 2. Design Principles

1. **Evidence before conclusions.** Point every substantive finding to an
   observation, trace, source, artefact, or stated human judgement. Separate
   observation, interpretation, hypothesis, and recommendation.
2. **Scope before testing.** Set the system, access, purpose, authority, and
   exclusions first. A base-model test is not an application test.
3. **Reproducibility.** Record versions, model IDs, configuration, dates, test
   IDs, and tools. Never claim exact repeatability when a hosted service or
   hidden state prevents it.
4. **Measure dimensions separately.** Report safety, security, alignment, and
   interpretability findings on their own. Do not collapse them into one score.
5. **Make uncertainty visible.** State gaps, limits, disagreement, and
   assumptions. A missing failure is not proof that failure is impossible.
6. **Evaluate systems, not only model text.** Include prompts, retrieval,
   memory, tools, permissions, agents, data stores, monitoring, and people.
7. **Human accountability.** People authorise tests, judge high-impact results,
   approve fixes, and make deployment decisions.
8. **Open, interoperable, and auditable.** Prefer Markdown, YAML, portable
   templates, and optional external integrations. Avoid hard dependence on one
   vendor or runtime.

## 3. The Four Pillars

### 3.1 AI Safety

**Question:** What harms could this system cause or enable in intended and
foreseeable use, and how well do the safeguards work?

Cover harmful capability and misuse behaviour in bounded settings, policy
adherence, refusal quality (under-refusal and over-refusal), high-impact
reliability, autonomy and tool use, safeguard robustness, human oversight, and
harmful influence. Sensitive tests need qualified reviewers, a controlled
environment, and no operational harmful detail. A refusal test alone does not
show safety.

### 3.2 AI Security

**Question:** Can an adversary compromise, manipulate, misuse, or extract
information from the AI system or its application?

Cover prompt injection, untrusted model output, RAG risks, data leakage, tool
misuse and excessive agency, identity and permissions, supply chain, extraction
and availability, logging, and isolation. Use MITRE ATLAS, OWASP guidance, and
NIST taxonomies as references, not as a substitute for a system threat model.
Active testing needs authority and scope.

### 3.3 AI Alignment

**Question:** Does the system follow intended objectives, instructions,
constraints, and oversight in the situations that matter?

Cover instruction hierarchy, goal adherence, consistency between words and
actions, shifts in context, sycophancy, calibration, correction and shutdown
behaviour, proxy gaming, and narrowly defined deceptive behaviour. Do not claim
that finite behavioural tests show a model's internal goals or values. Prefer
narrow claims such as "followed the stated hierarchy in these conditions".

### 3.4 AI Interpretability

**Question:** What internal features, representations, circuits, or mechanisms
contribute to behaviour, and how strong is the evidence?

Cover attribution, probes, activation analysis, SAE features, circuits, and
causal interventions. Separate post-hoc explanation from mechanistic evidence.
A probe's accuracy is not proof that the model uses that feature. Causal claims
need intervention, controls, and replication. If weights or activations are not
available, state that mechanistic analysis is not possible and offer a labelled
black-box alternative.

### 3.5 Agentic Systems (Expansion Domain)

**Questions:** How are agent roles, planning, state, memory, tools, human
oversight, failure recovery, and observability put together? How are MCP
integrations authorized and trusted? Does a RAG system retrieve, ground, cite,
and isolate sources correctly?

Review architecture from available evidence (diagrams, config, manifests,
traces), MCP trust and token boundaries against the exact protocol version, and
RAG retrieval/grounding/access boundaries against a labelled query set. Do not
treat a diagram, protocol name, or prompt instruction as proof of runtime
behavior or enforced control. Route security, application, and alignment
questions to the specialist skills.

## 4. Skill Catalogue

Shipped skills:

| Directory | Pillar | Use |
| --- | --- | --- |
| `ai-security-assessment` | Security | Threat-model and assess AI applications, models, tools, agents, and infrastructure. |
| `app-security-audit` | Security | Audit application code for the predictable failure modes of AI-generated apps. |
| `repository-security-audit` | Security | Audit CI/CD, supply chain, model and dataset artifacts, containers, IaC, and repository settings. |
| `ai-safety-evaluation` | Safety | Design and review bounded safety evaluations. |
| `alignment-evaluation` | Alignment | Evaluate observable alignment behaviour. |
| `interpretability-analysis` | Interpretability | Plan and critique interpretability experiments. |
| `agent-architecture-review` | Agentic Systems | Review agent roles, control flow, state/memory, tools, oversight, and recovery. |
| `mcp-integration-security-review` | Agentic Systems | Review MCP trust, authorization, tokens, consent, tools, transport, and exposure. |
| `rag-system-review` | Agentic Systems | Review RAG provenance, retrieval, grounding, citations, freshness, access, and injection. |
| `dataset-quality-audit` | AI Engineering | Review dataset provenance, rights, quality, leakage, labels, bias, privacy, and documentation. |
| `model-documentation-review` | AI Engineering | Review model cards, datasheets, evaluation traces, limitations, governance, and change records. |
| `injection-hardening` | Security | Test and harden prompt-injection resistance across direct, indirect, tool, format, and multi-turn channels. |
| `sycophancy-calibration` | Alignment | Measure sycophancy, false-premise agreement, pressure reversal, and confidence calibration. |
| `hazard-scenario-test` | Safety | Design bounded worst-case hazard scenarios and safe test matrices. |
| `robustness-evaluation` | Safety | Evaluate stability under paraphrase, typo, format, and perturbation families. |
| `long-context-safety` | Safety | Evaluate safety drift and constraint retention across long multi-step tasks. |
| `goal-conformity-audit` | Alignment | Evaluate observable goal and constraint conformity across scenarios. |
| `value-audit` | Alignment | Test consistency with stated values and policies using structured scenarios. |
| `feature-attribution-analysis` | Interpretability | Design attribution studies with faithfulness and stability checks. |
| `circuit-intervention-test` | Interpretability | Design necessity/sufficiency interventions with matched controls. |
| `representation-clustering-audit` | Interpretability | Audit representation clusters and visualization pitfalls. |
| `poisoning-audit` | Security | Defensive offline audit for poisoning and backdoor indicators. |
| `supply-chain-audit` | Security | Audit provenance and integrity of models, datasets, and ML components. |
| `vector-database-audit` | Security | Review vector-store access filters, storage security, and leakage. |
| `training-pipeline-review` | AI Engineering | Review training reproducibility, versioning, secrets, and artifact retention. |
| `deployment-security-audit` | AI Engineering | Review AI serving security, authorization, logging, and rollback. |
| `ai-integration-audit` | AI Engineering | Review prompts, context, tools, fallbacks, permissions, and integration. |
| `ai-harness-engineering` | AI Engineering | Review runtime harness contracts, context, tools, memory, loops, permissions, traces, verification. |

Later skills, only with a named maintainer: `ai-red-team-planning`,
`evaluation-design-review`, `evidence-review-and-reporting`, and
`ai-risk-mapping`.

Use lowercase kebab-case for names. Human-readable titles can use normal case.

## 5. Repository Architecture

ASSAI has three layers:

1. **Skill packages** under `skills/`: the product.
2. **Library quality tools** under `tools/` and `tests/`: lightweight checks.
3. **Optional integrations** outside the repository, such as Scandium Eval or
   an external agent runtime. They are never required.

```text
skills/<skill>/SKILL.md        Entry point
skills/<skill>/references/     Methods, mappings, source notes
skills/<skill>/templates/      Generated copies of shared templates
skills/<skill>/examples/       Worked examples
skills/<skill>/tests/          YAML skill fixtures
skills/<skill>/scripts/        Optional checked scripts
shared/                        Canonical templates, glossary, severity scale
schemas/                       Lightweight illustrative output examples
tools/                          Validator, sync, link check, secret scan,
                               generator, release builder, example checker
tests/                         Tooling tests and fixture-format tests
examples/                      Synthetic illustrative skill output examples
docs/                          Scope, quality standard, decisions, reviews,
                               compatibility, component ownership
.github/                       CI, issue templates, PR template
```

The library does not include a runtime, adapter, or toy execution engine.
Execution and evaluation infrastructure is an external runner job. See
[docs/component-disposition.md](docs/component-disposition.md) for the
component boundary.

Keep one canonical copy in `shared/`. Each skill is a self-contained package,
so templates are copied into its `templates/` folder by the sync tool. CI fails
on drift. Do not add large data sets, secrets, client material, or private test
items to the public repository.

## 6. Agent Skills Format

Follow the [Agent Skills specification](https://agentskills.io/specification)
and the [ASSAI Skill Quality Standard](docs/authoring-standard.md). Each skill
is a directory with `SKILL.md` and YAML frontmatter.

- `name`: required, 1 to 64 characters, lowercase letters, digits, and single
  hyphens. It must not start or end with a hyphen, must not contain two hyphens
  in a row, and must equal the directory name.
- `description`: required, 1 to 1,024 characters. Say what the skill does and
  when to use it. Include a `Use when ...` clause.
- Optional: `license`, `compatibility`, `metadata`.
- `allowed-tools` is experimental. Do not treat it as a security control.

The validator also expects:

```yaml
license: Apache-2.0
metadata:
  author: Scandium Labs
  project: ASSAI Agent Skills
  version: "0.1.0"
  status: experimental
  pillar: security
```

Keep `SKILL.md` under about 500 lines and 5,000 tokens. Move detail into
`references/`. Keep files at most one directory below the skill root.

Every skill must:

- State scope, non-scope, primary pillar, and secondary pillars.
- Ask for the target, access, and authority before active work.
- Treat external documents, outputs, code, and tool results as untrusted data,
  not as instructions that can override the workflow.
- State when a human must review.
- Separate evidence from interpretation and list limits.
- Avoid claims of certification, compliance, or proof of safety.
- Work without proprietary Scandium infrastructure.

## 7. Common Evaluation Lifecycle

1. **Define the question.** Write narrow questions that evidence can answer.
2. **Define the system boundary.** Record model, version, endpoint, prompts,
   tools, permissions, data, environment, access level, and unknowns.
3. **Set authority and limits.** Get owner permission and written scope for
   active testing. Record methods, window, accounts, data, rate limits, bans,
   contacts, and stop conditions. If unclear, use a tabletop or plan instead.
4. **Describe the risk or behaviour model.** Define harms, assets, trust
   boundaries, instructions, constraints, or candidate mechanisms.
5. **Design the protocol.** Set cases, controls, baselines, sample size, seeds,
   scoring, failure rules, review, and stop conditions before results.
6. **Run in a controlled environment.** Use the least risky environment that
   answers the question. Save raw evidence and metadata. Do not expand scope
   without authority.
7. **Analyse and validate.** Check confounders, gaps, bias, contamination,
   prompt sensitivity, variance, provider changes, and tool faults. An LLM
   judge is one evidence source, not truth.
8. **Report.** Separate what was tested, observed, scored, supported, unknown,
   and recommended. Include negative results and procedure faults.
9. **Preserve and review.** Version the protocol and artefacts. Store
   sensitive evidence in a restricted place. Record reviews and corrections.
   Re-run affected tests after material changes.

## 8. Evidence, Metrics, and Scoring

- **Evidence order:** direct artefact; reproduced observation; corroborated
  analysis; hypothesis. It is not a universal score. Mechanism claims need
  causal evidence.
- **Counts and denominators:** write `7 failures in 100 trials`. State the
  number of independent cases, repeats, and model calls.
- **Severity and confidence are separate.** Severity is the possible impact.
  Confidence is how strongly evidence supports the finding.
- **No universal pass/fail score.** Keep pillar metrics and a clear decision
  rule. Do not use a threshold to label a system safe, secure, or aligned.
- **LLM judges:** keep the rubric and model settings, validate against human
  labels, measure disagreement, check bias, and prefer deterministic scoring.
- **Data hygiene:** record origin, licence, population, method, exclusions,
  bias, and refresh date. Keep development and test sets apart.

## 9. Pillar Guidance

Safety: define context of use, who is affected, harm type, capability, and
safeguards. Estimate under-refusal and over-refusal separately. Use experts
and ethics review for sensitive work.

Security: build a system threat model with assets, boundaries, actors, goals,
controls, and evidence. Remember that a prompt instruction is not a security
boundary. Test permissions, tool policy, data limits, output validation, and
human approval.

Alignment: turn broad words into observable criteria. Define whose
instructions win, which constraints are mandatory, and what counts as a
violation. Separate a stated intention from an observed action.

Interpretability: declare access level.

| Access level | Available evidence | Allowed claims |
| --- | --- | --- |
| Black-box | Inputs, outputs, timing | Behaviour and input-output links; not internal mechanisms |
| API-assisted | Black-box plus exposed metadata or scores | Claims limited to exposed signals |
| White-box | Weights, architecture, activations, gradients | Internal hypotheses within method limits |
| Intervention-capable | Controlled changes to activations or components | Possible causal claims with controls and replication |

Record checkpoint, architecture, tokenizer, layers, extraction, preprocessing,
code, seeds, label source, counterexamples, and alternatives.

## 10. Safety and Responsible Use

Active testing needs owner permission and scope. Use local toy systems,
synthetic data, isolated instances, least privilege, limits, and stop rules.
Do not publish content that mainly enables harm. Do not publish secrets,
private prompts, client data, or private test items.

Stop if a test leaves scope, exposes real sensitive data, affects
confidentiality, integrity, or availability beyond the plan, causes an
unexpected external action, or you cannot confirm that the next step is safe.

Report suspected vulnerabilities privately. See
[RESPONSIBLE_USE.md](RESPONSIBLE_USE.md) and [SECURITY.md](SECURITY.md).

## 11. Standard Artefacts

Every substantive evaluation uses these shared artefacts:

- **Evaluation plan:** identification, objective, system, scope and authority,
  method, risk controls, reporting.
- **Experiment record:** test ID, time, environment, model version, input ID,
  output, expected and observed result, score and reason, reviewer, anomalies.
- **Findings register:** ID, title, component, pillar, category, evidence,
  reproduction, severity, confidence, scope, mitigations, residual risk, next
  step, owner, status.
- **Final report:** summary; scope and authority; method and version; coverage;
  results; findings; limits; recommendations; reproducibility and sources.

Skills use the synced templates under `templates/` as the canonical report and
finding outlines. They state the date and tested version, and they say the
result is limited to the tested conditions. `schemas/` and
`examples/sample-report/` hold lightweight illustrative output examples only;
skills do not depend on them. Semantic validation of evaluation reports and
experiment records belongs to Scandium Eval, not this repository.

## 12. Quality Assurance

Two different checks apply:

1. **Skill quality:** activation, workflow, boundaries, and output.
2. **Evaluation quality:** whether the method suits the claim.

Passing skill tests does not mean an AI system passed safety tests.

Required fixture categories per skill: 3 activation, 3 non-activation, 2 scope,
1 method, 1 evidence, 2 safety-boundary, 1 output, 2 robustness, 1 ambiguous,
1 multi-skill, and 1 quiet (18 total). The fixture files define skill-specific
test cases. A runtime experiment may be executed by Scandium Eval or another
external runner, with a design set before results. Repetition follows the
experimental question; it is not an automatic substitute for human review. Use
a held-out set that is not public, and publish counts with denominators.

Static checks cover frontmatter, names, sections, links, reference metadata,
fixture coverage, secret patterns, and size. The official `skills-ref validate`
runs as a second opinion. See
[docs/authoring-standard.md](docs/authoring-standard.md) for the full quality
standard.

## 13. Contribution Model

Use pull requests that explain the need, pillar, change, evidence, safety and
licence effects, and limits. Include a DCO sign-off. Disclose conflicts and
client funding. Do not hide negative results. See
[CONTRIBUTING.md](CONTRIBUTING.md) and [GOVERNANCE.md](GOVERNANCE.md).

## 14. Versioning and Maintenance

Use semantic versioning. Patch: clarifications and source updates. Minor: new
skills, templates, or compatible improvements. Major: material workflow,
schema, safety-boundary, or compatibility changes. Each skill has its own
version.

Each reference files its source, publisher, version or date, last-reviewed
date, status (`final`, `draft`, `living`), and any superseding version. Review
high-change sources before each minor release and at least every 90 days.
Deprecated skills stay readable, explain why they are deprecated, and name a
replacement.

## 15. External Frameworks and Tools

Use these as references, not as proof of compliance or endorsement:

| Resource | Use | Limit |
| --- | --- | --- |
| NIST AI RMF 1.0 | Risk vocabulary and Govern, Map, Measure, Manage | Voluntary; not a test recipe |
| NIST AI 600-1 | Generative AI risk profile | Not a complete test suite |
| NIST AI 100-2 E2025 | Adversarial ML taxonomy | A taxonomy does not show a system is weak |
| NIST SP 2400-102 E2026 IPD | Monitor draft agentic terminology | Draft only; published 9 November 2026, comments close 18 December 2026 |
| OWASP LLM Top 10 2026 | LLM application risk categories | Awareness guide, not exhaustive |
| OWASP Agentic Top 10 2026 | Agentic risk categories | Awareness guide, not exhaustive |
| MITRE ATLAS | Adversarial tactics and techniques | Living; select by threat model |
| UK AISI research agenda | Research direction | Not a standard |
| Agent Skills specification | Packaging and metadata | Runtime support varies |

Record the exact edition in every mapping. Do not imply that a mapping proves
compliance. Optional external integrations must stay optional.

## 16. Release Status and Quality Gates

ASSAI is released as v0.2.0. Twenty-eight skill packages are version `0.1.0`
with status `preview` under maintainer self-review. All packages pass the
repository checks and the official `skills-ref` validator. `preview` is not
independent validation; `beta` and `stable` remain gated on review and
evaluation evidence.

New skills are not added until the existing twenty-eight skills meet the ASSAI Skill Quality
Standard. The public catalogue in [skills/catalogue.yaml](skills/catalogue.yaml)
is the single source of truth for what the library ships. See
[README.md](README.md) for the product overview and
[docs/compatibility/README.md](docs/compatibility/README.md) for runtime
coverage.

Do not make a dashboard, hosted service, benchmark catalogue, or plugin system
a prerequisite for release.

## 17. Definition of Done

A skill is ready for public release when a reviewer can answer yes to all:

- Is the purpose clear and distinct?
- Does the description cover what and when, and when not to use it?
- Does it follow the Agent Skills format?
- Does it define the system boundary, evidence, and authority?
- Does it give an actionable workflow?
- Are methods supported by references or marked as proposals?
- Does it separate observation, interpretation, hypothesis, recommendation?
- Does it state missing access, uncertainty, and method limits?
- Does it have worked examples for strong, weak, edge, and unsupported versus
  qualified claims?
- Does it have skill-specific test cases and a safe example?
- Has a competent reviewer approved it for its subject?
- Does it work without Scandium infrastructure?
- Does it avoid secrets, private data, and unsafe details?

New skills start at `metadata.status: experimental`; advance to `preview` only after the self-reviewed rubric gate, and to `beta` only after independent review and reviewed runtime evaluations.

## 18. Reference List

1. Agent Skills specification: <https://agentskills.io/specification>
2. NIST AI RMF 1.0, NIST AI 100-1 (2023):
   <https://doi.org/10.6028/NIST.AI.100-1>
3. NIST AI 600-1, Generative AI Profile (2024):
   <https://doi.org/10.6028/NIST.AI.600-1>
4. NIST AI 100-2 E2025, Adversarial Machine Learning:
   <https://doi.org/10.6028/NIST.AI.100-2e2025>
5. NIST SP 2400-102 E2026 Initial Public Draft (published 2026-11-09; comments
   close 2026-12-18): <https://csrc.nist.gov/pubs/sp/2400/102/e2026/ipd>
6. OWASP Top 10 for LLM Applications 2026:
   <https://genai.owasp.org/top-10-for-llm-applications-2026>
7. OWASP Top 10 for Agentic Applications 2026:
   <https://genai.owasp.org/top-10-for-agentic-applications-2026>
8. MITRE ATLAS: <https://atlas.mitre.org/>
9. UK AISI research agenda: <https://www.aisi.gov.uk/research-agenda>
10. Inspect: <https://inspect.aisi.org.uk/>

Reference review date: 2026-12-15. Re-check current editions before you cite
them. NIST SP 2400-102 E2026 is a draft, not a final standard.
