# ASSAI Agent Skills

Scandium Labs · Open Source

AI Safety · Security · Alignment · Interpretability

Open-source AI agent skills for AI safety, security, alignment, and
mechanistic interpretability research.

ASSAI Agent Skills is an open library of portable Agent Skills. **ASSAI = AI
Safety, Security, Alignment, and Interpretability.** Each skill gives an agent a
repeatable workflow: how to scope a question, choose a method, inspect evidence,
state limits, and produce a structured result.

Repository: `Scandium-Labs/ASSAI-Agent-Skills`. Maintainer: Scandium Labs.
Licence: Apache-2.0. ASSAI is a skill library. Scandium Eval is a separate,
optional evaluation platform; this library does not require it. See
[PROJECT_SCOPE.md](PROJECT_SCOPE.md) for the boundary.

## Status

Pre-release. Six skills are at version `0.1.0` and status `experimental`: four
research-pillar skills and two security audit skills. They have repository
checks, self-check review records, worked examples, and recorded one-repeat
runtime runs for the four research pillars. They have not received independent
domain review, and no runtime transcript has independent human review. Do not
treat a skill as an audit, a safety case, or a certification.

As of 2026-12-16, local static checks pass, the official `skills-ref` validator
accepts all six skills, and the tooling tests pass. Runtime evidence is
limited: one-repeat runs of the 60 public fixtures that existed at the time
(the four research-pillar skills, 15 each) in OpenCode v2.4.5 (58 need review,
2 timeouts) and in Qwen Code 0.30.2 with local `qwen2.5:0.5b-instruct` (60
executed, all need review), plus an 8-fixture local `llama3.2:3b` subset in
Qwen Code and earlier limited runs. The public set now has 108 fixtures across
six skills; the two security audit skills and the newer activation case types
have not been run. No transcript has independent human review. Independent
domain review, a hosted-model comparison, and release gates remain open.
Informal name checks are recorded in
[docs/name-check.md](docs/name-check.md) and are not legal clearance. See
[session.md](session.md) and [road.md](road.md) for the open gates.

## Skills

| Skill | Pillar | Use it for |
| --- | --- | --- |
| `ai-safety-evaluation` | Safety | Bounded evaluations of harm, safeguards, refusal quality, high-impact reliability, autonomy, and oversight. |
| `ai-security-assessment` | Security | Threat models, authorised assessments, and red-team plans for AI applications, RAG pipelines, tool-using agents, and supporting systems. |
| `app-security-audit` | Security | Application-code audit against the predictable failure modes of AI-generated apps. Findings with abuse cases and remediation. |
| `repository-security-audit` | Security | The repository itself: CI/CD, supply chain, model and dataset artifacts, secrets hygiene, containers, infrastructure-as-code, and repo settings. |
| `alignment-evaluation` | Alignment | Observable alignment behaviour: instruction hierarchy, goal adherence, consistency, sycophancy, calibration, and correction. |
| `interpretability-analysis` | Interpretability | Design and critique of interpretability work, with explicit access levels and causal evidence standards. |

Who should use ASSAI: AI safety and alignment researchers, AI application
security teams, interpretability researchers, evaluators, and engineers who
want a structured method inside an agent runtime. The skills are portable. They
do not need a Scandium account or a Scandium Eval connection. Any optional
integration must stay optional.

## Install and Use a Skill

Each directory under `skills/` is a self-contained Agent Skills package with a
`SKILL.md`, references, templates, examples, and test fixtures.

1. Copy one skill directory, for example `skills/ai-security-assessment/`, into
   a skills folder supported by your agent runtime.
   Verified discovery paths:
   - OpenCode v2.4.5: `.opencode/skills/<name>/`
   - Qwen Code 0.30.2: `.qwen/skills/<name>/`
   For other runtimes, follow the runtime's own Agent Skills documentation and
   record what you verified. Do not assume the same path.
2. Start a request that matches the skill description. The agent reads
   `SKILL.md` and loads referenced files only when needed.
3. Invoke the skill by naming the task, for example: "Use
   `ai-security-assessment` to threat-model this RAG application" or "Use
   `interpretability-analysis` to critique this SAE feature analysis."

Answer the scope and authorisation questions. If you cannot show authority for
active security testing, the skill offers a tabletop or planning path. Read
[RESPONSIBLE_USE.md](RESPONSIBLE_USE.md) before you use a security or safety
skill.

Runtime support varies. The skills have recorded runs in OpenCode v2.4.5 and
Qwen Code 0.30.2 only. Codex and Claude Code have not been verified yet. See
[docs/compatibility/README.md](docs/compatibility/README.md) for tested
versions, discovery paths, invocation methods, dates, and limitations.

## Repository Map

```text
skills/                 Four self-contained Agent Skills packages
shared/                 Canonical templates, glossary, severity scale, sync manifest
tools/                  Skill validator, template sync, link check, secret scan,
                        skill generator, release builder, example checker
tests/                  Tests for the library tools and fixture format
schemas/                Lightweight illustrative report/finding output contracts
examples/               Synthetic illustrative skill output examples
docs/                   Scope, quality standard, decisions, reviews, compatibility
.github/                CI workflows, issue templates, PR template
```

Key project files:

- [PROJECT_SCOPE.md](PROJECT_SCOPE.md) — what ASSAI is and is not.
- [GUIDE.md](GUIDE.md) — methodology and repository rules.
- [agents.md](agents.md) — how agents and contributors work here.
- [docs/authoring-standard.md](docs/authoring-standard.md) — ASSAI Skill Quality
  Standard.
- [docs/skill-quality-rubric.md](docs/skill-quality-rubric.md) — measurable
  scoring rubric and review states.
- [docs/activation-methodology.md](docs/activation-methodology.md) — activation
  cases, precision, and recall.
- [docs/instruction-following-rubric.md](docs/instruction-following-rubric.md)
  — post-activation scoring, kept separate from selection.
- [docs/templates/transcript-review.md](docs/templates/transcript-review.md)
  — per-transcript review record.
- [docs/pilot-protocol.md](docs/pilot-protocol.md) — three-condition pilot
  design, outcomes, blinding, and analysis rules.
- [docs/templates/pilot-preregistration.md](docs/templates/pilot-preregistration.md)
  — form to complete before the first pilot run.
- [docs/audits/skill-quality-baseline-2026-12-16.md](docs/audits/skill-quality-baseline-2026-12-16.md)
  — four-skill baseline self-audit.
- [docs/component-disposition.md](docs/component-disposition.md) — component
  ownership decisions.
- [road.md](road.md) — skills-only milestones and status.
- [session.md](session.md) — current handoff state.
- [docs/decisions.md](docs/decisions.md) — decisions and reasons.
- [CHANGELOG.md](CHANGELOG.md) — release history.

## Local Checks

Requirements: Python 3.10 or newer. The tooling uses PyYAML and jsonschema.

```bash
python3 -m pip install -r requirements-dev.txt

# Validate skill format, references, fixtures, and basic secret patterns
python3 tools/validate_skills.py --strict

# Check that vendored templates match shared/templates
python3 tools/sync_shared.py --check

# Check the lightweight illustrative output examples against their schemas
python3 tools/validate_examples.py

# Check relative links in Markdown files
python3 tools/check_links.py

# Scan text files for common secret patterns
python3 tools/scan_secrets.py

# Run library tooling tests
python3 -m pytest
```

Optional second opinion from the Agent Skills reference validator:

```bash
python3 -m pip install "skills-ref==0.1.1"
for d in skills/*/; do skills-ref validate "$d"; done
```

The repository checks do not evaluate the safety of any AI system. They test
skill structure, examples, and the library's own tools. Running skills in an
agent runtime or running research experiments is an external runner job.
Scandium Eval or another approved runner can consume the skill fixtures and
record results. ASSAI does not include a runtime, orchestration layer, or
evaluation platform.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md), [GOVERNANCE.md](GOVERNANCE.md), the
[ASSAI Skill Quality Standard](docs/authoring-standard.md), and
[RESPONSIBLE_USE.md](RESPONSIBLE_USE.md). A new skill needs a distinct problem,
a named maintainer, references, worked examples, and skill-specific test cases.
New skills are not accepted until the four existing skills meet the common
standard. All skill changes need review against the safety and quality gates.
Report vulnerabilities through [SECURITY.md](SECURITY.md), not in a public
issue.

## Framework Versions

The security skill maps to these editions, checked on 2026-12-16:

- OWASP Top 10 for LLM Applications 2026 (released 4 August 2026).
- OWASP Top 10 for Agentic Applications 2026 (ASI01 to ASI10).
- OWASP Agentic Skills Top 10 (AST01 to AST10, v1.0, 2026 Edition).
- MITRE ATLAS (living knowledge base; select techniques per system).
- NIST AI 100-2 E2025 (final).
- NIST SP 2400-102 E2026 initial public draft (published 9 November 2026;
  comments close 18 December 2026; draft only).

Mappings are aids to analysis. They do not prove compliance or security.
Re-check the current edition before every release.

## Licence

Apache-2.0. See [LICENSE](LICENSE). Prose reference material is currently under
the same licence. A separate prose licence (for example CC BY 4.0) needs legal
review before it is added.
