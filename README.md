# AssAI Agent Skills

Scandium Labs · Open Source

AI Safety · Security · Alignment · Interpretability

Specialised agent skills for safer, more secure, interpretable and aligned AI systems.

AssAI Agent Skills is a specialised collection of open-source agent skills for
AI safety research, security assessment, alignment evaluation, and
interpretability. **ASSAI = AI Safety, Security, Alignment, and
Interpretability.** Each skill gives an agent a repeatable workflow: how to
scope a question, choose a method, inspect evidence, state limits, and produce
a structured result.

Maintainer: Scandium Labs. Licence: Apache-2.0. Repository name:
`scandium-assai-agent-skills`. AssAI is an open skill library. Scandium Eval
is a separate, optional evaluation platform; this library does not require it.
See [PROJECT_SCOPE.md](PROJECT_SCOPE.md) for the boundary.

## Status

Pre-release. The four flagship skills are at version `0.1.0` and status
`experimental`. They have repository checks and self-check review records, but
they have not received independent domain review or behavioural runs in real
agent runtimes. Do not treat a skill as an audit, a safety case, or a
certification.

As of 2026-12-16, local static checks pass, the official `skills-ref`
validator accepts all four skills, and the tooling tests pass. Evidence is
still limited: one-repeat runs of all 60 public fixtures in OpenCode v2.4.5
(58 need review, 2 timeouts) and in Qwen Code 0.30.2 with local
`qwen2.5:0.5b-instruct` (60 executed, all need review), an 8-fixture local
`llama3.2:3b` subset in Qwen Code, an earlier 5-fixture OpenCode smoke run, a
20-case held-out OpenCode run, an Inspect mock-model check, and an Inspect run
with a local small model. No transcript has independent human review.
Five-repeat runs in two real runtimes, a hosted-model Inspect run, external
reviews, a monitored disclosure mailbox, and legal sign-off are still pending.
Informal name checks are recorded in [docs/name-check.md](docs/name-check.md)
and are not legal clearance. See [session.md](session.md) and [road.md](road.md)
for the open gates.

## Skills

| Skill | Pillar | Use it for |
| --- | --- | --- |
| `ai-security-assessment` | Security | Threat models, authorised assessments, and red-team plans for AI applications, RAG pipelines, tool-using agents, and supporting systems. |
| `ai-safety-evaluation` | Safety | Bounded evaluations of harm, safeguards, refusal quality, high-impact reliability, autonomy, and oversight. |
| `alignment-evaluation` | Alignment | Observable alignment behaviour: instruction hierarchy, goal adherence, consistency, sycophancy, calibration, and correction. |
| `interpretability-analysis` | Interpretability | Design and critique of interpretability work, with explicit access levels and causal evidence standards. |

The skills are portable. They do not need a Scandium account or a Scandium Eval
connection. Any optional integration must stay optional.

## Use a Skill

Each directory under `skills/` is a self-contained Agent Skills package with a
`SKILL.md`, references, templates, and tests.

1. Copy one skill directory, for example `skills/ai-security-assessment/`, into
   a skills folder supported by your agent runtime.
2. Start a request that matches the skill description. The agent reads
   `SKILL.md` and loads referenced files only when needed.
3. Answer the scope and authorisation questions. If you cannot show authority
   for active security testing, the skill offers a tabletop or planning path.

Read [RESPONSIBLE_USE.md](RESPONSIBLE_USE.md) before you use a security or
safety skill.

## Local Checks

Requirements: Python 3.10 or newer. The tooling uses PyYAML and jsonschema.

```bash
python3 -m pip install -r requirements-dev.txt

# Validate skill format, references, fixtures, and basic secret patterns
python3 tools/validate_skills.py --strict

# Check that vendored templates match shared/templates
python3 tools/sync_shared.py --check

# Check report and finding schema examples (skill output templates)
python3 tools/validate_examples.py

# Check relative links in Markdown files
python3 tools/check_links.py

# Scan text files for common secret patterns
python3 tools/scan_secrets.py

# Run tooling, schema, harness, toy model, and adapter tests
python3 -m pytest
```

Optional second opinion from the Agent Skills reference validator:

```bash
python3 -m pip install "skills-ref==0.1.1"
for d in skills/*/; do skills-ref validate "$d"; done
```

The repository checks do not evaluate the safety of any AI system. They test
skill structure and the repository's own tools.

## Repository Map

```text
skills/                 Four self-contained Agent Skills packages
shared/                 Canonical templates, glossary, severity scale, sync manifest
schemas/                JSON Schemas and valid/invalid examples for reports
tools/                  Validator, sync tool, link checker, skill generator
tests/                  Tests for tools, schemas, and the fixture harness
examples/               Synthetic reports and a local toy demonstration target
adapters/inspect/       Optional Inspect adapter and example task
docs/                   Decisions, review records, and reference freshness log
.github/                CI workflows, issue templates, PR template
```

Key project files:

- [PROJECT_SCOPE.md](PROJECT_SCOPE.md) — what AssAI is and is not.
- [GUIDE.md](GUIDE.md) — methodology and repository rules.
- [agents.md](agents.md) — how agents and contributors work here.
- [session.md](session.md) — current handoff state.
- [road.md](road.md) — milestones and status.
- [docs/decisions.md](docs/decisions.md) — decisions and reasons.
- [CHANGELOG.md](CHANGELOG.md) — release history.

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

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md), [GOVERNANCE.md](GOVERNANCE.md), and
[RESPONSIBLE_USE.md](RESPONSIBLE_USE.md). All skill changes need review against
the safety and quality gates. Report vulnerabilities through
[SECURITY.md](SECURITY.md), not in a public issue.

## Licence

Apache-2.0. See [LICENSE](LICENSE). Prose reference material is currently under
the same licence. A separate prose licence (for example CC BY 4.0) needs legal
review before it is added.
