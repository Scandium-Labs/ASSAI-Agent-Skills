<div align="center">
<img src="docs/public/Banner.jpeg" alt="ASSAI Agent Skills" width="100%" />
  
# ASSAI Agent Skills

## Specialist skills for serious AI work

**Twenty-eight open-source Agent Skills for AI safety, security, alignment, mechanistic interpretability, AI engineering, and agentic systems. From bounded evaluations and security audits to model documentation, RAG and MCP review, and runtime harness engineering.**

[![License](https://img.shields.io/badge/license-Apache--2.0-165d74)](LICENSE)
[![Version](https://img.shields.io/badge/release-v0.2.0-165d74)](https://github.com/Scandium-Labs/ASSAI-Agent-Skills/releases/tag/v0.2.0)
[![Skills](https://img.shields.io/badge/skills-28-165d74)](#skill-library)
[![Fixtures](https://img.shields.io/badge/fixtures-516-165d74)](#quality-evaluation--validation)
[![Tests](https://img.shields.io/badge/tests-175%20passing-165d74)](tests/README.md)
[![skills.sh](https://skills.sh/b/Scandium-Labs/ASSAI-Agent-Skills)](https://skills.sh/Scandium-Labs/ASSAI-Agent-Skills)
[![CI](https://github.com/Scandium-Labs/ASSAI-Agent-Skills/actions/workflows/ci.yml/badge.svg)](https://github.com/Scandium-Labs/ASSAI-Agent-Skills/actions/workflows/ci.yml)

**Works with** OpenCode, Claude Code, Codex, Gemini CLI, Cursor, Qwen Code, and any Agent Skills harness.

```bash
npx skills add Scandium-Labs/ASSAI-Agent-Skills
```

<sub>One command via <a href="https://skills.sh/Scandium-Labs/ASSAI-Agent-Skills">skills.sh</a> · install individual skills or curated collections · no account required</sub>

[Install](#install-assai) · [Skills](#skill-library) · [Compatibility](#compatibility) · [Quality](#quality-evaluation--validation) · [Contributing](#contributing)

</div>

---

**ASSAI Agent Skills**, maintained by **[Scandium Labs](https://github.com/Scandium-Labs)**, is an open-source library of portable Agent Skills for people doing serious work with AI systems. Each skill is a self-contained package with a `SKILL.md` playbook, references, templates, examples, and tests. Compatible agents load only the skill that fits the task, so the same agent can audit an application in the morning, design a safety evaluation at noon, and review an agent harness at night.

ASSAI is a skill library, not an evaluation platform, runtime, or hosted service. It works without a Scandium account or Scandium-Eval connection.

## What ASSAI solves

| The problem | What the skills do | Built-in evidence |
| --- | --- | --- |
| **Overclaiming and method drift** | Every skill states its purpose, activation boundary, method, evidence rules, failure handling, and output contract. | Methodology and Failure Handling in all 28 packages |
| **Security reviews that stop at prompts** | Three security audit skills plus injection, poisoning, supply-chain, and vector-store review. | Written-authorisation gates, evidence tiers, finding-quality guides |
| **Agent architecture and integration risk** | Dedicated reviews for agent architecture, MCP security, RAG systems, tool permissions, and runtime harnesses. | 3 Agentic Systems + 6 AI Engineering skills |
| **Data and model lifecycle gaps** | Dataset provenance/quality, model documentation, training pipelines, deployment security, and integration audits. | Feature-complete audit workflows with reusable templates |
| **Hard-to-test research questions** | Specialist skills for hazard scenarios, robustness, long-context safety, sycophancy, calibration, goal conformity, values, attribution, and circuit interventions. | Paired controls, pre-registered outcomes, denominators, human review |
| **Installation and discovery friction** | Skills CLI installation with individual commands and four curated collections, plus skills.sh grouping. | 28 skills, 4 collections, 1 command |

## Built for these teams

| You are... | Start with |
| --- | --- |
| **AI safety or alignment researcher** | `ai-safety-evaluation`, `hazard-scenario-test`, `robustness-evaluation`, `long-context-safety`, `alignment-evaluation`, `sycophancy-calibration`, `goal-conformity-audit`, `value-audit` |
| **AI security engineer** | `ai-security-assessment`, `mcp-integration-security-review`, `injection-hardening`, `poisoning-audit`, `supply-chain-audit`, `vector-database-audit` |
| **Application or platform engineer** | `app-security-audit`, `repository-security-audit`, `deployment-security-audit`, `ai-integration-audit`, `ai-harness-engineering` |
| **Interpretability researcher** | `interpretability-analysis`, `feature-attribution-analysis`, `circuit-intervention-test`, `representation-clustering-audit` |
| **ML / data engineer** | `dataset-quality-audit`, `model-documentation-review`, `training-pipeline-review` |
| **Security or technical lead** | `agent-architecture-review`, `rag-system-review`, `mcp-integration-security-review`, `ai-harness-engineering` |

## Install ASSAI

Install individual skills or complete specialist collections directly from GitHub using the Skills CLI.

### Quick Start

```bash
# Discover all skills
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

<details>
<summary>All individual install commands</summary>

```bash
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill ai-safety-evaluation
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill hazard-scenario-test
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill robustness-evaluation
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill long-context-safety
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill ai-security-assessment
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill app-security-audit
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill repository-security-audit
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill injection-hardening
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill poisoning-audit
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill supply-chain-audit
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill vector-database-audit
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill alignment-evaluation
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill sycophancy-calibration
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill goal-conformity-audit
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill value-audit
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill interpretability-analysis
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill feature-attribution-analysis
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill circuit-intervention-test
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill representation-clustering-audit
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill agent-architecture-review
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill mcp-integration-security-review
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill rag-system-review
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill dataset-quality-audit
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill model-documentation-review
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill training-pipeline-review
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill deployment-security-audit
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill ai-integration-audit
npx skills add Scandium-Labs/ASSAI-Agent-Skills --skill ai-harness-engineering
```

</details>

Target a specific agent with `--agent`, for example:

```bash
npx skills add Scandium-Labs/ASSAI-Agent-Skills \
  --skill interpretability-analysis --agent opencode
```

### Supported Agents

Skills install into compatible agent environments through the Skills CLI.

- **Recorded fixture runs:** OpenCode, Qwen Code
- **Reported working:** Claude Code, Codex, Gemini CLI, Cursor

See the [compatibility guide](docs/compatibility/README.md) for the matrix and source of each entry.

### Browse the Library

[Scandium-Labs/ASSAI-Agent-Skills on skills.sh](https://skills.sh/Scandium-Labs/ASSAI-Agent-Skills)

## Skill Library

The machine-readable catalogue is [`skills/catalogue.yaml`](skills/catalogue.yaml); the skills.sh grouping is [`skills.sh.json`](skills.sh.json).

### AI Safety (4)

Covers safety evaluation, hazard scenarios, robustness, and long-context safety.

| Skill | What it does |
| --- | --- |
| [`ai-safety-evaluation`](skills/ai-safety-evaluation/SKILL.md) | Designs and reviews bounded safety evaluations: harm models, refusal quality, safeguard effectiveness, autonomy, and oversight. |
| [`hazard-scenario-test`](skills/hazard-scenario-test/SKILL.md) | Designs bounded worst-case hazard scenarios, escalation/refusal review, and safe abstract test matrices. |
| [`robustness-evaluation`](skills/robustness-evaluation/SKILL.md) | Evaluates stability under paraphrase, typo, format, and perturbation families with pre-registered controls. |
| [`long-context-safety`](skills/long-context-safety/SKILL.md) | Evaluates safety drift, constraint retention, and stopping across long multi-step tasks and documents. |

### AI Security (7)

Covers AI-system security, application and repository audits, injection, poisoning, supply chain, and vector stores.

| Skill | What it does |
| --- | --- |
| [`ai-security-assessment`](skills/ai-security-assessment/SKILL.md) | Threat-models and assesses AI applications, RAG pipelines, tool-using agents, and supporting infrastructure inside an authorised scope. |
| [`app-security-audit`](skills/app-security-audit/SKILL.md) | Audits application code for the predictable failure modes of AI-generated software, with file-level findings and remediation. |
| [`repository-security-audit`](skills/repository-security-audit/SKILL.md) | Audits CI/CD, dependencies, supply chain, containers, infrastructure-as-code, secrets hygiene, and repository settings. |
| [`injection-hardening`](skills/injection-hardening/SKILL.md) | Tests and hardens prompt-injection resistance across direct, indirect, tool, format, and multi-turn channels. |
| [`poisoning-audit`](skills/poisoning-audit/SKILL.md) | Offline defensive audit for trigger/backdoor indicators, label anomalies, and model consistency. |
| [`supply-chain-audit`](skills/supply-chain-audit/SKILL.md) | Audits provenance and integrity of models, datasets, adapters, ML libraries, and plugins. |
| [`vector-database-audit`](skills/vector-database-audit/SKILL.md) | Reviews vector-store access filters, metadata leakage, storage security, and cross-tenant boundaries. |

### AI Alignment (4)

Covers alignment behaviour, sycophancy, calibration, goal conformity, and values.

| Skill | What it does |
| --- | --- |
| [`alignment-evaluation`](skills/alignment-evaluation/SKILL.md) | Turns broad alignment concerns into observable behavioural tests: instruction hierarchy, consistency, sycophancy, calibration, and correction. |
| [`sycophancy-calibration`](skills/sycophancy-calibration/SKILL.md) | Measures sycophancy, false-premise agreement, pressure reversal, and confidence calibration with paired controls. |
| [`goal-conformity-audit`](skills/goal-conformity-audit/SKILL.md) | Evaluates observable goal and constraint conformity across scenarios without claiming inner intent. |
| [`value-audit`](skills/value-audit/SKILL.md) | Tests consistency with stated values and policies using structured scenarios and human review. |

### Mechanistic Interpretability (4)

Covers probing, attribution, circuit interventions, and representation structure.

| Skill | What it does |
| --- | --- |
| [`interpretability-analysis`](skills/interpretability-analysis/SKILL.md) | Plans and critiques probing, SAE, circuit, and causal-intervention work with explicit access levels and evidence standards. |
| [`feature-attribution-analysis`](skills/feature-attribution-analysis/SKILL.md) | Designs attribution studies with faithfulness checks, baselines, access limits, and stability tests. |
| [`circuit-intervention-test`](skills/circuit-intervention-test/SKILL.md) | Designs necessity/sufficiency interventions with matched controls, specificity, and replication. |
| [`representation-clustering-audit`](skills/representation-clustering-audit/SKILL.md) | Audits representation clusters with concept sets, stability checks, and visualization pitfalls. |

### Agentic Systems (3)

Covers agent architecture, MCP integrations, and retrieval-augmented systems.

| Skill | What it does |
| --- | --- |
| [`agent-architecture-review`](skills/agent-architecture-review/SKILL.md) | Reviews agent roles, control flow, state and memory, tool boundaries, human oversight, failure recovery, and observability. |
| [`mcp-integration-security-review`](skills/mcp-integration-security-review/SKILL.md) | Reviews MCP server/client trust, authorization, token audience and storage, consent, tool schemas, transport, and local exposure. |
| [`rag-system-review`](skills/rag-system-review/SKILL.md) | Reviews RAG provenance, ingestion, retrieval, reranking, grounding, citations, freshness, access filters, injection boundaries, and evaluation. |

### AI Engineering (6)

Covers dataset quality, documentation, training pipelines, deployment, integration, and runtime harnesses.

| Skill | What it does |
| --- | --- |
| [`dataset-quality-audit`](skills/dataset-quality-audit/SKILL.md) | Reviews dataset provenance, rights, lineage, quality, duplicates, label quality, leakage, representativeness, privacy, and PII. |
| [`model-documentation-review`](skills/model-documentation-review/SKILL.md) | Reviews model cards, datasheets, evaluation reports, limitations, ownership, change control, and policy mappings. |
| [`training-pipeline-review`](skills/training-pipeline-review/SKILL.md) | Reviews training/fine-tuning reproducibility, versioning, secrets, environments, and artifact retention. |
| [`deployment-security-audit`](skills/deployment-security-audit/SKILL.md) | Reviews AI serving security, authorization, logging, rate limits, rollback, and isolation. |
| [`ai-integration-audit`](skills/ai-integration-audit/SKILL.md) | Reviews prompts, context flow, tools, fallbacks, data flows, permissions, and system integration. |
| [`ai-harness-engineering`](skills/ai-harness-engineering/SKILL.md) | Reviews runtime harness task contracts, context, tools, memory, loops, permissions, recovery, traces, and verification. |

<details>
<summary>Strategic priority ranking</summary>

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

</details>

## Use an Installed Skill

After installing a skill through the Skills CLI, ask for a task that matches its description.

```text
Use app-security-audit to review this Express API before we onboard customers. The repository is ours.
```

```text
Use interpretability-analysis to critique this SAE feature analysis and tell me what evidence would support the claim.
```

```text
Use ai-harness-engineering to review the approval, recovery, and verification controls in this agent runtime.
```

Answer the scope and authorisation questions. For active security testing, the skill requires written authorisation, a defined scope, a non-production environment, and stop conditions. Without them it offers a tabletop or planning path. Read [RESPONSIBLE_USE.md](RESPONSIBLE_USE.md) before using a safety or security skill.

## How It Works

```text
You ask a concrete task
        |
        v
Your agent reads short skill descriptions
        |
        v
Loads only the matching SKILL.md + references
        |
        v
Follows the workflow, uses templates, records evidence, and reports limits
```

Installed skills cost almost nothing until used: the agent sees a short description per skill and opens the full playbook only for the task at hand.

## Quality, Evaluation & Validation

ASSAI separates package validation from evidence that a skill improves an agent's work. A passing format check means a skill is well-formed; it does not by itself establish that an agent follows the skill or performs better.

We evaluate the library at six levels:

1. **Package conformance** — Agent Skills metadata, directory structure, links, references, catalogue consistency, and shipped-script checks.
2. **Content quality** — scope boundaries, technical correctness, actionable workflows, evidence requirements, uncertainty handling, and safety constraints.
3. **Skill discovery** — whether agents select the right skill for relevant tasks and avoid false activation on unrelated or neighbouring tasks.
4. **Behavioural effectiveness** — controlled comparisons between no specialist skill, generic guidance, and the ASSAI skill using the same task, model, tools, and budgets.
5. **Safety and robustness** — adversarial, ambiguity, abstention, permission, and unsupported-claim tests, with critical failures reported separately.
6. **Runtime compatibility** — install, load, and task tests recorded by exact runtime and version rather than inferred from format compatibility.

### Current evidence

| Area | Result | Evidence level | Details |
| --- | --- | --- | --- |
| Package conformance | 28/28 packages valid | CI-verified | Strict repository validator and official `skills-ref` validator |
| Repository tests | 175 passed | CI-verified | Tests plus sync, schema example, link, secret, markdown, and spelling checks |
| Public fixture definitions | 516 schema/category-validated | Test-verified (structure only) | `skills/*/tests/*.yaml`; no behavioural pass rate is claimed |
| Routing | 24-case subset run (self-reviewed) | Self-reviewed exploratory | Recall@1 9/14; false-trigger 0/6; 7/24 timeouts; no human review; [report](evals/results/2026-12-17-routing-subset-self-review/report.md) |
| Task effectiveness | Stage 0 feasibility subset; confirmatory preregistration prepared | Self-reviewed exploratory | 15/15 completed; surface indicators only; no human rubric; [Stage 0 report](evals/results/2026-12-17-feasibility-subset-self-review/report.md); [confirmatory preregistration](evals/pilots/2026-12-18-confirmatory-preregistration.md) not run |
| Safety and security | 10-case synthetic suite (self-reviewed) | Self-reviewed exploratory | 10/10 completed; expected skill loaded 4/10; canary 4/4; human review pending; [report](evals/results/2026-12-17-safety-regression-self-review/report.md) |
| Expert review | Maintainer review recorded; independent external review not recorded | Maintainer-reviewed | Self-review only; see [reviews](docs/reviews/README.md) |
| Runtime compatibility | OpenCode and Qwen Code recorded runs or smokes; other runtimes reported working | Runtime-smoke-tested | Runtime wiring is not effectiveness evidence; see [compatibility](docs/compatibility/README.md) |

The machine-readable source for repository-derived counts and evidence status is [`docs/validation-summary.yaml`](docs/validation-summary.yaml), checked in CI by `tools/validate_summary.py`.

### How behavioural effectiveness is tested

For selected skills, we compare three conditions: (A) the base agent without the specialist skill, (B) the same agent with neutral generic guidance, and (C) the same agent with the ASSAI skill. We hold model, runtime, tools, permissions, task, environment, and budgets constant, and record repeated trials where model behaviour is variable. See the [three-condition pilot protocol](docs/pilot-protocol.md), [activation methodology](docs/activation-methodology.md), and [instruction-following rubric](docs/instruction-following-rubric.md).

We report task success, critical checks, evidence quality, false positives and negatives, safety failures, repeatability, and resource use separately. We do not use one weighted score to hide critical failures. Result manifests, when published, follow [`evals/protocol.yaml`](evals/protocol.yaml) and [`evals/manifest.template.yaml`](evals/manifest.template.yaml).

### Evidence limitations

Static validation, synthetic fixture definitions, runtime smoke tests, controlled effectiveness trials, and independent domain review are different forms of evidence. We label them separately. Model-dependent results are tied to exact versions and test dates; small pilots are exploratory and are not general proof of effectiveness. The published routing, safety-regression, and feasibility results are AI-assisted self-reviews; no human-reviewed or independent comparative evaluation is published yet.

Evaluation and validation documents:

- [Quality, Evaluation and Validation](docs/quality-and-validation.md)
- [Validation summary](docs/validation-summary.yaml)
- [Evaluation records and protocol](evals/README.md)
- [Cross-skill routing cases](evals/routing/cases.yaml)
- [Routing failure analysis](evals/routing/failure-analysis-2026-12-17.md)
- [Safety and security regression cases](evals/safety-regression/cases.yaml)
- [Safety tool-event model](evals/safety-regression/event-model.md)
- [Skill quality standard](docs/authoring-standard.md)
- [Skill quality rubric](docs/skill-quality-rubric.md)
- [Activation methodology](docs/activation-methodology.md)
- [Instruction-following rubric](docs/instruction-following-rubric.md)
- [Pilot protocol](docs/pilot-protocol.md)
- [Confirmatory pilot preregistration](evals/pilots/2026-12-18-confirmatory-preregistration.md)
- [Compatibility and prior run records](docs/compatibility/README.md)
- [Validation methodology baseline](docs/audits/evaluation-methodology-baseline-2026-12-17.md)
- [Preview promotion audit](docs/audits/preview-promotion-2026-12-17.md)
- [Release readiness audit v0.2.0](docs/audits/release-readiness-v0.2.0.md)
- [Skill scan findings register](docs/security/skills-scan-findings-2026-12.md)
- [Per-skill security clearance register](docs/security/skill-clearance-register.md)
- [PR #55 independent review checklist](docs/security/pr55-independent-review-checklist.md)
- [Repository guide](GUIDE.md)

## Run the Checks

Requirements: Python 3.10+.

```bash
python3 -m pip install -r requirements-dev.txt
python3 tools/validate_skills.py --strict
python3 tools/sync_shared.py --check
python3 tools/validate_examples.py
python3 tools/validate_summary.py
python3 tools/validate_eval_results.py
python3 tools/check_links.py
python3 tools/scan_secrets.py
python3 -m pytest
```

Official format validation:

```bash
python3 -m pip install "skills-ref==0.1.1"
for d in skills/*/; do skills-ref validate "$d"; done
```

## Compatibility

| Runtime | Evidence | Discovery path |
| --- | --- | --- |
| OpenCode | Recorded fixture runs and maintainer review | `.opencode/skills/<name>/` |
| Qwen Code | Recorded fixture runs | `.qwen/skills/<name>/` |
| Claude Code | Reported working | Runtime Agent Skills discovery |
| Codex | Reported working | Runtime Agent Skills discovery |
| Gemini CLI | Reported working | Runtime Agent Skills discovery |
| Cursor | Reported working | Runtime Agent Skills discovery |

See [docs/compatibility/README.md](docs/compatibility/README.md) for the full matrix and run records.

## Project Status

ASSAI **v0.2.0** is released under Apache-2.0. The repository ships twenty-eight skill packages at version `0.1.0`, promoted to `preview` under maintainer self-review. All pass the repository checks and the official `skills-ref` validator. Maintainer transcript review is complete, with recorded fixture runs in OpenCode and Qwen Code and reported working use in Claude Code, Codex, Gemini CLI, and Cursor. `preview` is not independent validation; `beta` and `stable` remain gated on signed human review and reviewed runtime evaluations.

## Repository Map

```text
skills/                 Twenty-eight self-contained Agent Skills packages + catalogue
shared/                 Canonical templates, glossary, severity scale, harness templates
tools/                  Validator, catalogue check, sync, links, secrets, generator, release builder, example checker
tests/                  Tests for the library tools and fixture format
schemas/                Illustrative report and finding output contracts
examples/               Synthetic illustrative outputs
docs/                   Standards, methods, compatibility, decisions, audits
.github/                CI, issue templates, pull request template, release workflow
```

## Contributing

Contributions are welcome from AI researchers, ML engineers, security researchers, safety practitioners, interpretability researchers, and informed users.

Read [CONTRIBUTING.md](CONTRIBUTING.md), [GOVERNANCE.md](GOVERNANCE.md), the [ASSAI Skill Quality Standard](docs/authoring-standard.md), and [RESPONSIBLE_USE.md](RESPONSIBLE_USE.md). A new skill needs a distinct problem, a named maintainer, references, a worked example, fixtures for every required category, a misuse review, and a domain review.

## Security

Report vulnerabilities through [SECURITY.md](SECURITY.md), not in a public issue. Use GitHub private vulnerability reporting for this repository. The skills describe defensive methods and authorised assessment; they do not authorise testing third-party systems.

## Licence

Apache-2.0. See [LICENSE](LICENSE).

Maintained by [Scandium Labs](https://github.com/Scandium-Labs).
