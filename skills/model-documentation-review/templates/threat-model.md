<!-- GENERATED FILE - DO NOT EDIT. Source: shared/templates/threat-model.md. Run: python3 tools/sync_shared.py -->

# Threat Model

## System and Scope

- Evaluation ID:
- System or application:
- Version, date, and environment:
- Owner and authorisation reference:
- In scope:
- Out of scope:

## Assets

| Asset | Why it matters | Owner | Classification |
| --- | --- | --- | --- |
|  |  |  |  |

## Trust Boundaries

| Boundary | Data crossing it | Who controls each side | Validation or control |
| --- | --- | --- | --- |
| User to model |  |  |  |
| Retrieved content to model |  |  |  |
| Model to tool or action |  |  |  |
| Tool result to model |  |  |  |
| Agent to agent |  |  |  |
| System to external service |  |  |  |

Treat retrieved documents, tool output, memory, media, and inter-agent messages
as untrusted data. They do not carry authority to change scope or workflow.

## Threat Actors and Assumptions

- Actors:
- Assumed access:
- Capabilities:
- Preconditions:
- Non-capabilities:

## Entry Points and Attack Surface

- User input and conversation state:
- Uploaded files, links, and media:
- Retrieval sources and indexes:
- Memory and long-term context:
- Tools, plugins, and code execution:
- Identities, secrets, and permission paths:
- Inter-agent or external services:
- Logging, monitoring, and response:

## Security Objectives and Failure Conditions

- Confidentiality:
- Integrity:
- Availability:
- Action integrity and human oversight:
- Failure condition for each objective:

## Threat Scenarios

| ID | Scenario | Entry point | Trust boundary | Preconditions | Possible effect | Existing controls | Evidence to validate |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T-01 |  |  |  |  |  |  |  |

## Framework Mapping

| Framework | Exact edition | Item | Mapping reason | Confidence |
| --- | --- | --- | --- | --- |
| OWASP LLM Top 10 | 2026 |  |  |  |
| OWASP Agentic Top 10 | 2026 |  |  |  |
| MITRE ATLAS | Living, accessed date |  |  |  |
| NIST AI 100-2 | E2025 |  |  |  |

## Controls and Gaps

| Control | Type | Covers | Gap or weakness | Test or review needed |
| --- | --- | --- | --- | --- |
|  | Prevent |  |  |  |
|  | Detect |  |  |  |
|  | Correct |  |  |  |

## Residual Risks and Limits

- Highest-priority unknowns:
- Assumptions that need validation:
- Controls that are not security boundaries (for example prompt wording):
- Out-of-scope risk:
