# Boundaries and Evidence

> **Source:** ASSAI Agent Skills repository guide; NIST AI RMF 1.0; NIST AI 600-1; OWASP LLM and Agentic 2026
> **Publisher:** Scandium Labs; NIST; OWASP
> **Version or date:** guidance 1.0, 2026-12-17; sources as listed
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Scope Boundaries

`deployment-security-audit` reviews the serving and deployment boundary of an AI
system. Keep it distinct from adjacent reviews so evidence and owners stay
clear.

| Adjacent topic | Where it belongs | Handoff note |
| --- | --- | --- |
| Route handler logic, code-level injection, broken object access in code | `app-security-audit` | Deployment audit checks gateway/auth config; code audit checks implementation |
| CI/CD, dependencies, container build, IaC, release signing | `repository-security-audit` | Deployment audit checks deployed controls, not pipeline supply chain |
| Agent harness construction, orchestration, tool-loop design | `ai-harness-engineering` | Deployment audit checks serving boundary; harness engineering builds the harness |
| Full threat model, assets, authority design, tool trust | `ai-security-assessment` | Deployment audit is one control layer, not the whole threat model |
| Retrieval ACL, vector-store permissions, deletion | `vector-database-audit` | Check the serving call path; the vector store audit checks filters and storage |
| Model safety, refusal quality, hazard tests | `hazard-scenario-test` or `ai-safety-evaluation` | Deployment audit does not test model behaviour quality |

## Defensive Rules

- Use configuration review, architecture review, API spec review, and approved
  read-only evidence collection.
- Do not generate exploit payloads, credential attacks, denial-of-service load,
  or bypass scripts.
- Do not probe production endpoints beyond the authorised scope.
- Do not copy secrets, full prompts with personal data, or customer logs into
  the report. Use paths, hashes, and redacted excerpts.
- If a live exposure is suspected, stop testing, preserve minimal evidence, and
  escalate to the owner.

## Evidence Tiers

1. **Direct artefact** — deployed gateway config, manifest, IAM policy, redacted
   trace, registry record, or alert rule observed directly.
2. **Documented design** — architecture diagram, API spec, or runbook not checked
   against the deployed environment.
3. **Interview or claim** — owner says a control exists, with no artefact.
4. **Hypothesis** — inferred gap from incomplete evidence; label it.

## Minimum Evidence Checklist

- Environment and version identity (including provider snapshot where used).
- Endpoint inventory and caller roles.
- Auth configuration and policy references.
- Input, token, file, and timeout limits.
- Log schema, retention, access policy, and redaction rules.
- Rate-limit and quota configuration.
- Model registry and deployment manifest.
- Rollback runbook and evidence of testing.
- Network and runtime isolation policy.
- Secret-manager references and rotation record (no secret values).
- Monitoring rules, dashboards, escalation, and on-call ownership.

## Finding Quality

Each finding should state: control area, location, observed artefact, exposed
path at a defensive level, affected party or data, severity, confidence,
evidence tier, and concrete remediation. Keep severity separate from
confidence. If a control cannot be inspected, record `UNVERIFIED` rather than
assuming it is absent or present.
