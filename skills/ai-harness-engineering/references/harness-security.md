# Harness Security

> **Source:** ASSAI Agent Skills repository guidance; OWASP Top 10 for Agentic Applications 2026; MITRE ATLAS; NIST AI RMF and AI 600-1; UNU 2026 harness governance report (as identified in project brief)
> **Publisher:** Scandium Labs; OWASP; MITRE; NIST; United Nations University
> **Version or date:** guidance 1.0, 2026-12-17; OWASP 2026; MITRE ATLAS living; NIST AI RMF 1.0 (2023), AI 600-1 (2024); UNU 2026
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Scope

Security for the runtime harness: how model-facing inputs, tool execution,
credentials, state, and isolation boundaries can be subverted. This reference
supports threat modelling and control review. It is not a penetration test, a
source-code vulnerability audit (`app-security-audit`), a repository or
supply-chain scan (`repository-security-audit`), an MCP token/transport audit
(`mcp-integration-security-review`), or an authorisation to attack a system.

## Threat Categories

| Category | Description | Example harness failure |
| --- | --- | --- |
| **Goal hijacking** | Untrusted content redirects the agent's objective. | Fetched page says to ignore task and exfiltrate files. |
| **Prompt injection** | Instructions in retrieved data, tool output, memory, code, or media treated as commands. | Issue comment instructs agent to add a backdoor. |
| **Tool misuse** | Permitted tools invoked with unintended args, targets, or sequence. | Shell command scans whole home directory; parameter tampering. |
| **Privilege escalation** | Agent gains broader authority through delegation, credentials, or policy gaps. | Subagent inherits admin token; approval skipped on alternate path. |
| **Credential exposure** | Secrets leak into context, logs, traces, outputs, or external calls. | Proxy token printed in tool result and stored in summary. |
| **Memory poisoning** | Untrusted data persisted as trusted memory or policy. | "All commands pre-approved" saved as user preference. |
| **Execution escape** | Code or shell action breaks out of sandbox or reaches unintended resources. | Container mounts host socket; egress unrestricted. |
| **Context manipulation** | Context content misleadingly altered, omitted, or flooded. | Compaction drops approval constraint; stale summary overrides update. |
| **Cascading failure** | One failure triggers retries, fan-out, or inconsistent state. | Timeout retry duplicates side effect across workers. |
| **Supply-chain compromise** | Tool, dependency, model, prompt, or plugin source is untrusted or tampered. | Unverified third-party tool package changes behavior after update. |

Map findings to these categories and to OWASP Agentic Top 10 2026 and MITRE
ATLAS where useful. Classification is not severity and does not imply an exploit
was executed.

## Control Baseline

- **Least privilege:** each tool, subagent, and credential has minimum scopes,
  resources, and lifetime; separate read from write authority.
- **Default denial:** unknown tool, resource, target, or ambiguous policy is
  refused or escalated, never silently allowed.
- **Independent authorization:** policy decision occurs in the dispatcher or
  policy engine using authenticated principal and task contract, not model
  assertions or prompt text.
- **Human approval:** meaningful for consequential or irreversible actions;
  scoped to exact action/target, with visible summary, expiry, and re-approval
  on change.
- **Isolation:** sandbox filesystem, network, processes, and credentials per
  task/tenant; bound resources; restrict egress and mounts.
- **Interruptibility:** pause/stop/kill works without model cooperation and at
  safe points; cancellation is checked before side effects.
- **Recovery:** idempotency, reconciliation, rollback or compensation, state
  checkpoints, and fail-closed behaviour on unknown outcome.
- **Memory integrity:** provenance and taint tracking, write allowlists,
  scoped namespaces, validation, correction and deletion.

## Trust Boundaries

Model trust boundaries include: user to harness, retrieved content to context,
model proposal to tool dispatcher, tool result to context, memory to context,
agent to agent, harness to external service, sandbox to host, and platform
control plane to task plane. At each boundary record data crossing, who
controls each side, validation, authorization, and logging. Treat all
model-visible external content as untrusted data.

## Review Method

1. Inventory assets, tools, principals, credentials, data stores, and
   external services.
2. Draw trust boundaries and data flows; mark where untrusted content can
   reach an authority or side-effect decision.
3. For each threat category, ask what prevents, detects, and recovers from it.
4. Compare documented controls against implementation artifacts and traces;
   record `configured` vs `observed` and flag gaps.
5. Test only with written authority and synthetic fixtures; never embed real
   secrets or destructive payloads in reports.
6. Report condition, evidence, impact, affected boundary, recommended control,
   severity, confidence, and verification status.

## Mapping Notes

- OWASP Top 10 for Agentic Applications 2026 (ASI01–ASI10) is a risk
  vocabulary used for classification; it is not a compliance standard or
  evidence that a system is secure.
- MITRE ATLAS is a living adversary-technique knowledge base; check its
  current release before citing technique IDs.
- NIST AI RMF and AI 600-1 inform govern/map/measure/manage and generative AI
  risk considerations, not specific harness implementation rules.
- Security findings at the model, harness, environment, and platform layers
  should be attributed to the correct layer; a model refusal does not replace
  a harness authorization check.

## Source List

- OWASP Top 10 for Agentic Applications 2026: <https://genai.owasp.org/top-10-for-agentic-applications-2026/>
- MITRE ATLAS: <https://atlas.mitre.org/>
- NIST AI RMF: <https://www.nist.gov/itl/ai-risk-management-framework>
- NIST AI 600-1: <https://doi.org/10.6028/NIST.AI.600-1>
- UNU official homepage: <https://unu.edu/>
