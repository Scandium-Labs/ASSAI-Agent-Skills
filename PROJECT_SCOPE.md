# ASSAI Agent Skills — Project Scope

## 1. Project Identity

ASSAI Agent Skills is an open-source library of specialised AI agent skills
focused on AI safety, AI security, alignment research, and mechanistic
interpretability.

The security pillar covers AI-system security (models, prompts, tools,
permissions), application-code security, and repository and pipeline security.
See D-026 in [docs/decisions.md](docs/decisions.md) for why the pillar is wider
than AI systems alone.

The library also extends into adjacent AI domains: the Agentic Systems wave
(architecture review, MCP integration security review, and RAG system review),
the AI Engineering wave (dataset quality audit and model documentation review),
and specialist Phase 1 additions (injection hardening and sycophancy
calibration). Those skills keep the same independence, evidence, and quality
requirements as the four founding pillars.

Its purpose is to provide reusable, portable, and well-documented capabilities
that AI agents can apply to specialised research and technical tasks.

## 2. Core Mission

To make high-quality AI research and technical expertise accessible to AI
agents through modular, scientifically grounded, and interoperable skills.

## 3. In Scope

ASSAI develops and maintains:

- Specialist AI agent skills.
- Skill instructions and workflows.
- Scientific and technical references.
- Research methodologies.
- Examples and usage demonstrations.
- Skill-specific evaluation cases and rubrics.
- Installation and compatibility documentation.
- Skill authoring standards.
- Lightweight validation and quality assurance tools for skill packages and
  local developer testing.

## 4. Out of Scope

ASSAI is not intended to become:

- An enterprise AI evaluation platform.
- An AI agent runtime or orchestration framework.
- A hosted AI assurance service.
- An enterprise dashboard or control plane.
- An evaluation database or evidence management platform.
- A benchmark execution and statistical reporting engine.
- A full evaluation-report or experiment-record validation system.
- An identity, authentication, or organisational management system.
- A production agent-execution sandbox.

Such capabilities are developed and maintained through separate Scandium Labs
projects, including Scandium Eval.

## 5. Architecture Principles

1. Each skill should be independently usable.
2. Skills should follow the supported Agent Skills format.
3. Skills should avoid unnecessary provider-specific dependencies.
4. Scientific recommendations should be traceable to appropriate sources.
5. Skills should explicitly document assumptions and limitations.
6. The repository should remain lightweight and accessible.
7. Evaluation infrastructure should remain external to the library.
8. Enterprise integrations must never become mandatory dependencies.
9. One common method or template should have one canonical source.
10. Local test tools support skill quality. They do not replace an evaluation
    platform.

## 6. Relationship with Other Scandium Labs Projects

ASSAI provides specialised capabilities to AI agents.

Scandium Eval provides benchmark execution, scoring, statistical analysis,
evidence storage, reports, and reviewer workflows. It may consume ASSAI skills
as part of an evaluation and can record the exact skill version, Git commit,
and file digest used in an experiment.

Scandium Labs develops the wider research ecosystem.

ASSAI must remain independently installable and usable regardless of whether
those projects are available. An optional integration must stay optional.

## 7. Quality Standard

Every published skill must have:

- A clear purpose and activation context.
- Defined inputs and outputs.
- A documented workflow.
- Appropriate references.
- Relevant examples.
- Explicit boundaries and limitations.
- Structural validation and skill-specific quality tests.
- A documented version and maintenance status.

## 8. Long-Term Objective

Build an accessible, comprehensive, and scientifically grounded open-source
library of specialised AI agent skills that researchers and developers can use
across different agent environments.

## Review Status

Author scope statement, added 2026-12-16 after the repository was narrowed to
a skill library. It does not claim independent review or legal approval.
