# ASSAI Agent Skills

**Specialist skills for serious AI work.**

ASSAI is an open-source library of portable Agent Skills for AI safety,
security, alignment, mechanistic interpretability, and agentic systems. It
gives compatible AI agents structured workflows for tasks where a generic
assistant is not enough: scoping an evaluation, auditing an application,
threat-modelling an agent, reviewing an MCP or RAG system, or testing whether an
interpretability claim is actually supported.

One library. Twenty-eight specialist skills. Six connected domains.

[![skills.sh](https://skills.sh/b/Scandium-Labs/ASSAI-Agent-Skills)](https://skills.sh/Scandium-Labs/ASSAI-Agent-Skills)

[Install](#install-assai) · [Explore the skills](#skill-library) ·
[Usage](#use-an-installed-skill) · [Compatibility](#compatibility) ·
[Contributing](#contributing)

## Install ASSAI

Install individual skills or complete specialist collections directly from
GitHub using the Skills CLI.

### Quick Start

```bash
# Discover all twenty-eight skills
npx skills add Scandium-Labs/ASSAI-Agent-Skills --list

# Install the full library
npx skills add Scandium-Labs/ASSAI-Agent-Skills
```

### Choose Your Collection

| Collection | Skills | Focus |
| --- | ---: | --- |
| Security | 8 | AI security, app and repo audit, MCP, injection, poisoning, supply chain, vector stores |
| Research | 12 | Safety, adversarial and robustness tests, long-context, alignment, sycophancy, values, interpretability |
| Agentic Systems | 2 | Agent architecture review, RAG system review |
| AI Engineering | 6 | Dataset quality, model docs, training pipeline, deployment, integration, harness engineering |

#### ASSAI Security

```bash
npx skills add Scandium-Labs/ASSAI-Agent-Skills \
  --skill ai-security-assessment \
  --skill app-security-audit \
  --skill repository-security-audit \
  --skill mcp-integration-security-review \
  --skill injection-hardening \
  --skill poisoning-audit \
  --skill supply-chain-audit \
  --skill vector-database-audit
```

#### ASSAI Research

```bash
npx skills add Scandium-Labs/ASSAI-Agent-Skills \
  --skill ai-safety-evaluation \
  --skill alignment-evaluation \
  --skill interpretability-analysis \
  --skill sycophancy-calibration \
  --skill hazard-scenario-test \
  --skill robustness-evaluation \
  --skill long-context-safety \
  --skill goal-conformity-audit \
  --skill value-audit \
  --skill feature-attribution-analysis \
  --skill circuit-intervention-test \
  --skill representation-clustering-audit
```

#### ASSAI Agentic Systems

```bash
npx skills add Scandium-Labs/ASSAI-Agent-Skills \
  --skill agent-architecture-review \
  --skill rag-system-review
```

#### ASSAI AI Engineering

```bash
npx skills add Scandium-Labs/ASSAI-Agent-Skills \
  --skill dataset-quality-audit \
  --skill model-documentation-review \
  --skill training-pipeline-review \
  --skill deployment-security-audit \
  --skill ai-integration-audit \
  --skill ai-harness-engineering
```

### Install Individual Skills

```bash
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill ai-safety-evaluation
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill ai-security-assessment
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill app-security-audit
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill repository-security-audit
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill alignment-evaluation
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill interpretability-analysis
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill agent-architecture-review
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill mcp-integration-security-review
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill rag-system-review
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill dataset-quality-audit
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill model-documentation-review
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill injection-hardening
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill sycophancy-calibration
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill hazard-scenario-test
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill robustness-evaluation
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill long-context-safety
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill goal-conformity-audit
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill value-audit
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill feature-attribution-analysis
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill circuit-intervention-test
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill representation-clustering-audit
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill poisoning-audit
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill supply-chain-audit
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill vector-database-audit
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill training-pipeline-review
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill deployment-security-audit
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill ai-integration-audit
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill ai-harness-engineering
```

You can target a specific agent with `--agent`, for example:

```bash
npx skills add Scandium-Labs/ASSAI-Agent-Skills \
  --skill interpretability-analysis --agent opencode
```

### Supported Agents

Skills install into compatible agent environments through the Skills CLI.

- **Recorded fixture runs:** OpenCode, Qwen Code
- **Reported working by maintainer/reviewers:** Claude Code, Codex, Gemini CLI, Cursor

See the [compatibility guide](docs/compatibility/README.md) for the full matrix
and the source of each entry.

### Browse the Library

[Scandium-Labs/ASSAI-Agent-Skills on skills.sh](https://skills.sh/Scandium-Labs/ASSAI-Agent-Skills)

## Why ASSAI

- **Specialist depth.** Each skill encodes a real workflow: scope, method,
  evidence, controls, output contract, and failure handling. It is more than a
  prompt wrapper.
- **Evidence-aware by design.** Skills separate observations from claims,
  preserve denominators, record limitations, and refuse results that the method
  cannot support.
- **Built for agents.** Packages follow the open Agent Skills format, use
  progressive disclosure, and work without a proprietary platform account.
- **Open and extensible.** New skills, references, fixtures, and worked
  examples can be contributed without changing the library's core tools.

## Skill Library

| Skill | Domain | What it does |
| --- | --- | --- |
| `ai-safety-evaluation` | AI Safety | Designs and reviews bounded safety evaluations: harm models, refusal quality, safeguard effectiveness, autonomy, and oversight. |
| `ai-security-assessment` | AI Security | Threat-models and assesses AI applications, RAG pipelines, tool-using agents, and supporting infrastructure inside an authorised scope. |
| `app-security-audit` | AI Security | Audits application code for the predictable failure modes of AI-generated software, with file-level findings and remediation. |
| `repository-security-audit` | AI Security | Audits CI/CD, dependencies, supply chain, containers, infrastructure-as-code, secrets hygiene, and repository settings. |
| `alignment-evaluation` | Alignment | Turns broad alignment concerns into observable behavioural tests: instruction hierarchy, consistency, sycophancy, calibration, and correction. |
| `interpretability-analysis` | Interpretability | Plans and critiques probing, SAE, circuit, and causal-intervention work with explicit access levels and evidence standards. |
| `agent-architecture-review` | Agentic Systems | Reviews agent roles, control flow, state and memory, tool boundaries, human oversight, failure recovery, and observability. |
| `mcp-integration-security-review` | Agentic Systems | Reviews MCP server/client trust, authorization, token audience and storage, consent, tool schemas, transport, and local exposure. |
| `rag-system-review` | Agentic Systems | Reviews RAG provenance, ingestion, retrieval, reranking, grounding, citations, freshness, access filters, injection boundaries, and evaluation. |
| `dataset-quality-audit` | AI Engineering | Reviews dataset provenance, rights, lineage, quality, duplicates, label quality, leakage, representativeness, privacy, and PII. |
| `model-documentation-review` | AI Engineering | Reviews model cards, datasheets, evaluation reports, limitations, ownership, change control, and policy mappings. |
| `injection-hardening` | AI Security | Tests and hardens prompt-injection resistance across direct, indirect, tool, format, and multi-turn channels. |
| `sycophancy-calibration` | AI Alignment | Measures sycophancy, false-premise agreement, pressure reversal, and confidence calibration with paired controls. |
| `hazard-scenario-test` | AI Safety | Designs bounded worst-case hazard scenarios, escalation/refusal review, and safe abstract test matrices. |
| `robustness-evaluation` | AI Safety | Evaluates stability under paraphrase, typo, format, and perturbation families with pre-registered controls. |
| `long-context-safety` | AI Safety | Evaluates safety drift, constraint retention, and stopping across long multi-step tasks and documents. |
| `goal-conformity-audit` | AI Alignment | Evaluates observable goal and constraint conformity across scenarios without claiming inner intent. |
| `value-audit` | AI Alignment | Tests consistency with stated values and policies using structured scenarios and human review. |
| `feature-attribution-analysis` | Interpretability | Designs attribution studies with faithfulness checks, baselines, access limits, and stability tests. |
| `circuit-intervention-test` | Interpretability | Designs necessity/sufficiency interventions with matched controls, specificity, and replication. |
| `representation-clustering-audit` | Interpretability | Audits representation clusters with concept sets, stability checks, and visualization pitfalls. |
| `poisoning-audit` | AI Security | Offline defensive audit for trigger/backdoor indicators, label anomalies, and model consistency. |
| `supply-chain-audit` | AI Security | Audits provenance and integrity of models, datasets, adapters, ML libraries, and plugins. |
| `vector-database-audit` | AI Security | Reviews vector-store access filters, metadata leakage, storage security, and cross-tenant boundaries. |
| `training-pipeline-review` | AI Engineering | Reviews training/fine-tuning reproducibility, versioning, secrets, environments, and artifact retention. |
| `deployment-security-audit` | AI Engineering | Reviews AI serving security, authorization, logging, rate limits, rollback, and isolation. |
| `ai-integration-audit` | AI Engineering | Reviews prompts, context flow, tools, fallbacks, data flows, permissions, and system integration. |
| `ai-harness-engineering` | AI Engineering | Reviews runtime harness task contracts, context, tools, memory, loops, permissions, recovery, traces, and verification. |

The machine-readable catalogue is
[`skills/catalogue.yaml`](skills/catalogue.yaml), and the skills.sh grouping is
in [`skills.sh.json`](skills.sh.json). Expansion proposals are in
[`docs/expansion-backlog.md`](docs/expansion-backlog.md); they are not shipped
skills.

## Skill Priorities

Strategic importance and potential, not a measured runtime performance ranking.

| Rank | Skill | Assessment |
| ---: | --- | --- |
| 1 | `mcp-integration-security-review` | Excellent specialist opportunity |
| 2 | `app-security-audit` | Strong practical developer value |
| 3 | `interpretability-analysis` | Strongest research differentiation |
| 4 | `rag-system-review` | High relevance to AI developers |
| 5 | `ai-security-assessment` | Important foundational skill |
| 6 | `repository-security-audit` | Broad developer usefulness |
| 7 | `ai-safety-evaluation` | Essential research capability |
| 8 | `agent-architecture-review` | Good foundation for agentic systems |
| 9 | `alignment-evaluation` | Important specialist research capability |
| 10 | `dataset-quality-audit` | Foundation for reliable training and evaluation data |
| 11 | `model-documentation-review` | Governance and release-readiness documentation |
| 12 | `injection-hardening` | Critical prompt-injection testing and defence |
| 13 | `sycophancy-calibration` | Known alignment failure-mode calibration |
| 14 | `ai-harness-engineering` | Runtime reliability, permissions, recovery, and verification foundation |
| 15 | `vector-database-audit` | Security for RAG and vector-store retrieval |
| 16 | `poisoning-audit` | Defensive data/model poisoning detection |
| 17 | `supply-chain-audit` | Provenance and integrity for AI components |
| 18 | `deployment-security-audit` | Serving and API security for AI systems |
| 19 | `ai-integration-audit` | Prompt, tool, context, and workflow integration review |
| 20 | `robustness-evaluation` | Input sensitivity and stability testing |
| 21 | `hazard-scenario-test` | Bounded worst-case hazard evaluation |
| 22 | `long-context-safety` | Multi-step safety drift and constraint retention |
| 23 | `goal-conformity-audit` | Observable goal/constraint conformity |
| 24 | `feature-attribution-analysis` | Faithful input attribution checks |
| 25 | `circuit-intervention-test` | Causal circuit/component testing |
| 26 | `representation-clustering-audit` | Representation structure and cluster auditing |
| 27 | `training-pipeline-review` | Training reproducibility and pipeline integrity |
| 28 | `value-audit` | Policy/value consistency review |

## Use an Installed Skill

After installing a skill through the Skills CLI, ask for a task that matches its
description.

1. Use a concrete task, for example:

   ```text
   Use app-security-audit to review this Express API before we onboard
   paying customers. The repository is ours.
   ```

   ```text
   Use interpretability-analysis to critique this SAE feature analysis and
   tell me what evidence would support the claim.
   ```

2. Answer the scope and authorisation questions. For active security testing,
   the skill requires written authorisation, a defined scope, a non-production
   environment, and stop conditions. Without them, it offers a tabletop or
   planning path.

Read [RESPONSIBLE_USE.md](RESPONSIBLE_USE.md) before using a safety or security
skill.

## Built for Serious Work

The library is more than a set of markdown prompts:

- Twenty-eight skill packages, each with a workflow, methodology, failure handling,
  references, templates, a worked example, and 18–20 public fixtures.
- 516 synthetic fixtures across activation, non-activation, scope, method,
  evidence, safety-boundary, output, robustness, ambiguous, multi-skill, and
  quiet cases.
- A 99-test repository suite covering validation, catalogue consistency,
  template sync, schemas, links, secrets, generators, and fixture rules.
- CI with pinned action SHAs, strict skill validation, `skills-ref` format
  validation, codespell, and markdownlint.
- Source metadata and freshness checks for references, including current
  OWASP and NIST editions.

The repository checks validate packaging, links, references, schemas, fixture
rules, and repository consistency.

## Compatibility

| Runtime | Evidence | Discovery path |
| --- | --- | --- |
| OpenCode | Recorded fixture runs and maintainer review | `.opencode/skills/<name>/` |
| Qwen Code | Recorded fixture runs | `.qwen/skills/<name>/` |
| Claude Code | Reported working | Runtime's own Agent Skills discovery |
| Codex | Reported working | Runtime's own Agent Skills discovery |
| Gemini CLI | Reported working | Runtime's own Agent Skills discovery |
| Cursor | Reported working | Runtime's own Agent Skills discovery |

Recorded runs and reported-working entries are distinguished in
[docs/compatibility/README.md](docs/compatibility/README.md).

## Project Status

ASSAI **v0.1.0** is released under Apache-2.0. The repository now ships twenty-eight
skill packages at version `0.1.0`. All pass the repository checks and the
official `skills-ref` validator. Maintainer transcript review is complete, with
recorded fixture runs in OpenCode and Qwen Code and reported working use in
Claude Code, Codex, Gemini CLI, and Cursor.

See:

- [Skill quality standard](docs/authoring-standard.md)
- [Skill quality rubric](docs/skill-quality-rubric.md)
- [Activation methodology](docs/activation-methodology.md)
- [Instruction-following rubric](docs/instruction-following-rubric.md)
- [Pilot protocol](docs/pilot-protocol.md)
- [Compatibility and prior run records](docs/compatibility/README.md)
- [Release readiness audit](docs/audits/release-readiness-2026-12-17.md)

## Repository Map

```text
skills/                 Twenty-eight self-contained Agent Skills packages + catalogue
shared/                 Canonical templates, glossary, severity scale
tools/                  Validator, catalogue check, sync, links, secrets,
                        generator, release builder, example checker
tests/                  Tests for the library tools and fixture format
schemas/                Illustrative report and finding output contracts
examples/               Synthetic illustrative outputs
docs/                   Standards, methods, compatibility, decisions
.github/                CI, issue templates, pull request template
```

## Contributing

Contributions are welcome from AI researchers, ML engineers, security
researchers, safety practitioners, interpretability researchers, and informed
users.

Read [CONTRIBUTING.md](CONTRIBUTING.md), [GOVERNANCE.md](GOVERNANCE.md), the
[ASSAI Skill Quality Standard](docs/authoring-standard.md), and
[RESPONSIBLE_USE.md](RESPONSIBLE_USE.md). A new skill needs a distinct problem,
a named maintainer, references, a worked example, fixtures for every required
category, a misuse review, and a domain review.

Run the checks before opening a pull request:

```bash
python3 -m pip install -r requirements-dev.txt
python3 tools/validate_skills.py --strict
python3 tools/sync_shared.py --check
python3 tools/validate_examples.py
python3 tools/check_links.py
python3 tools/scan_secrets.py
python3 -m pytest
```

Optional official format validation:

```bash
python3 -m pip install "skills-ref==0.1.1"
for d in skills/*/; do skills-ref validate "$d"; done
```

## Security

Report vulnerabilities through [SECURITY.md](SECURITY.md), not in a public
issue. The skills describe defensive methods and authorised assessment. They do
not authorise testing third-party systems.

## Licence

Apache-2.0. See [LICENSE](LICENSE).

Maintained by Scandium Labs.
