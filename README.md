# ASSAI Agent Skills

**Specialist skills for serious AI work.**

ASSAI is an open-source library of portable Agent Skills for AI safety,
security, alignment, and mechanistic interpretability. It gives compatible AI
agents structured workflows for tasks where a generic assistant is not enough:
scoping an evaluation, auditing an application, threat-modelling an agent, or
testing whether an interpretability claim is actually supported.

One library. Nine specialist skills. Portable across compatible agents.

[Explore the skills](#skill-library) · [Quick start](#quick-start) ·
[Compatibility](#compatibility) · [Contributing](#contributing)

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

The machine-readable catalogue is
[`skills/catalogue.yaml`](skills/catalogue.yaml). Expansion proposals are in
[`docs/expansion-backlog.md`](docs/expansion-backlog.md); they are not shipped
skills.

## Quick Start

Each directory under [`skills/`](skills) is a self-contained Agent Skills
package with a `SKILL.md`, references, templates, examples, and test fixtures.

1. Copy the skill you need into a skills directory supported by your agent.
   Verified paths:

   - **OpenCode v2.4.5:** `.opencode/skills/<name>/`
   - **Qwen Code 0.30.2:** `.qwen/skills/<name>/`

   For other runtimes, follow the runtime's own Agent Skills documentation.
   Do not assume the same path.

2. Ask for a task that matches the skill description, for example:

   ```text
   Use app-security-audit to review this Express API before we onboard
   paying customers. The repository is ours.
   ```

   ```text
   Use interpretability-analysis to critique this SAE feature analysis and
   tell me what evidence would support the claim.
   ```

3. Answer the scope and authorisation questions. For active security testing,
   the skill requires written authorisation, a defined scope, a non-production
   environment, and stop conditions. Without them, it offers a tabletop or
   planning path.

Read [RESPONSIBLE_USE.md](RESPONSIBLE_USE.md) before using a safety or security
skill.

## Built for Serious Work

The library is more than a set of markdown prompts:

- Nine skill packages, each with a workflow, methodology, failure handling,
  references, templates, a worked example, and 18–20 public fixtures.
- 174 synthetic fixtures across activation, non-activation, scope, method,
  evidence, safety-boundary, output, robustness, ambiguous, multi-skill, and
  quiet cases.
- A 99-test repository suite covering validation, catalogue consistency,
  template sync, schemas, links, secrets, generators, and fixture rules.
- CI with pinned action SHAs, strict skill validation, `skills-ref` format
  validation, codespell, and markdownlint.
- Source metadata and freshness checks for references, including current
  OWASP and NIST editions.

The checks validate packaging and repository consistency. They do not certify
that a method is scientifically correct or that an AI system is safe.

## Compatibility

| Runtime | Status | Discovery path |
| --- | --- | --- |
| OpenCode v2.4.5 | Verified, one-repeat fixture runs | `.opencode/skills/<name>/` |
| Qwen Code 0.30.2 | Verified, one-repeat fixture runs with local models | `.qwen/skills/<name>/` |
| Codex | Not yet verified | Follow the runtime's own Agent Skills documentation |
| Claude Code | Not yet verified | Follow the runtime's own Agent Skills documentation |
| Gemini CLI | Not yet verified | Follow the runtime's own Agent Skills documentation |

Compatibility is runtime- and model-dependent. See
[docs/compatibility/README.md](docs/compatibility/README.md) for versions,
invocation methods, dates, transcript coverage, and limitations.

## Project Status

ASSAI is **pre-release**. All nine skills are version `0.1.0` with status
`experimental`. Static checks pass, the official `skills-ref` validator accepts
all nine packages, and the library has a documented quality and evidence
process. Human-reviewed runtime evidence and independent domain review are the
next gates.

See:

- [Skill quality standard](docs/authoring-standard.md)
- [Skill quality rubric](docs/skill-quality-rubric.md)
- [Activation methodology](docs/activation-methodology.md)
- [Instruction-following rubric](docs/instruction-following-rubric.md)
- [Pilot protocol](docs/pilot-protocol.md)
- [Compatibility and prior run records](docs/compatibility/README.md)

## Repository Map

```text
skills/                 Nine self-contained Agent Skills packages + catalogue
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
