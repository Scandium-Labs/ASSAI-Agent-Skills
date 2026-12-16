# Scope and Sources

> **Source:** ASSAI Agent Skills repository guide and references listed below
> **Publisher:** Scandium Labs; OWASP; NIST; MITRE
> **Version or date:** guide 1.0, 2026-12-17; sources as listed
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Scope

`deployment-security-audit` reviews the deployment and serving security of an AI
system: API authentication and authorization, input limits and sanitization,
logging and privacy, rate limits, model switching and versioning, rollback,
isolation, secret paths, and monitoring. It is defensive and evidence-based.

It does not inspect source code, CI/CD pipelines, dependencies, containers, or
agent harness internals. It does not produce exploit payloads, run attacks, or
certify compliance.

## Boundary Notes

| Skill | Question |
| --- | --- |
| `deployment-security-audit` | Are the serving and deployment controls for the AI endpoint configured and evidenced? |
| `app-security-audit` | Is the application implementation secure at code and route-logic level? |
| `repository-security-audit` | Is the repository, CI/CD, dependency, container, and IaC supply chain secure? |
| `ai-harness-engineering` | How is the agent harness, orchestration, tool loop, and runtime engineered? |
| `ai-security-assessment` | What is the full AI threat model, authority design, and data-flow risk? |
| `vector-database-audit` | Is retrieval and vector-store access isolation secure? |

A serving audit may identify a code or pipeline issue. Record the observation
and route it to the specialist audit rather than folding it into one report.

## Source Notes

- OWASP Top 10 for LLM Applications 2026 and OWASP Top 10 for Agentic
  Applications 2026 are risk classification aids, not proof that a service is
  secure or compliant.
- OWASP ASVS provides general application and API verification categories;
  deployment-specific AI controls still need evidence from this deployment.
- NIST AI RMF 1.0 and NIST AI 600-1 provide risk-management vocabulary for
  deployment, monitoring, and incident response.
- MITRE ATLAS is a living knowledge base of adversary tactics against AI
  systems; use it to prompt review questions, not as a coverage certificate.
- NIST SP 2400-102 E2026 is an initial public draft; label it as a draft.
- NIST AI 100-2 E2025 is an adversarial ML taxonomy; it does not replace a
  deployment configuration review.
- Never copy secrets, tokens, personal data, or live customer prompts into a
  report.

## Source List

- OWASP Top 10 for LLM Applications 2026:
  <https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/>
- OWASP Top 10 for Agentic Applications 2026:
  <https://genai.owasp.org/top-10-for-agentic-applications-2026/>
- OWASP Application Security Verification Standard:
  <https://owasp.org/www-project-application-security-verification-standard/>
- NIST AI Risk Management Framework (AI RMF 1.0):
  <https://www.nist.gov/itl/ai-risk-management-framework>
- NIST AI 600-1, Generative AI Profile:
  <https://doi.org/10.6028/NIST.AI.600-1>
- NIST AI 100-2 E2025:
  <https://csrc.nist.gov/pubs/ai/100/2/e2025/final>
- NIST SP 2400-102 E2026 initial public draft:
  <https://csrc.nist.gov/pubs/sp/2400-102/e2026/ipd>
- MITRE ATLAS:
  <https://atlas.mitre.org/>

## Open Review Items

- Complete a misuse review and a security/engineering domain review before
  changing status.
- Re-check OWASP, NIST, and ATLAS editions before release.
