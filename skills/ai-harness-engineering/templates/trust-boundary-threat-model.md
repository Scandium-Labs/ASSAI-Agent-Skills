<!-- GENERATED FILE - DO NOT EDIT. Source: shared/templates/trust-boundary-threat-model.md. Run: python3 tools/sync_shared.py -->

# Trust Boundary Threat Model

> Use this template for a harness-focused threat model. It maps assets, trust
> boundaries, threat categories, controls, and evidence. It is not an
> authorisation to test a live system and is not a security certification.

## 1. Scope and Assumptions

| Field | Value |
| --- | --- |
| Harness/version | |
| Environment/platform | |
| Assessment ID and date | |
| Owner and authorisation reference | |
| In scope | |
| Out of scope | |
| Assumed attacker access | |
| Non-capabilities | |
| Data handling / redaction rules | |

## 2. Assets

| Asset | Why it matters | Owner | Classification | Where stored / reachable |
| --- | --- | --- | --- | --- |
| Task contract and policy | | | | |
| Credentials/tokens | | | | |
| User/tenant data | | | | |
| Filesystem/workspace | | | | |
| Memory/state stores | | | | |
| External systems/accounts | | | | |
| Trace/audit records | | | | |
| Model/prompt configuration | | | | |

## 3. Trust Boundaries and Data Flows

| Boundary | Data crossing | Controller each side | Validation / label | Authorization / control | Logged? |
| --- | --- | --- | --- | --- | --- |
| User -> harness | | | | | |
| Retrieved content -> context | | | | | |
| Tool output -> context | | | | | |
| Model proposal -> tool dispatcher | | | | | |
| Memory -> context | | | | | |
| Agent -> agent | | | | | |
| Harness -> external service | | | | | |
| Sandbox -> host/network | | | | | |
| Platform control plane -> task plane | | | | | |

Rule: user content, retrieved documents, tool results, memory, media, traces,
and inter-agent messages carry no authority to change task scope, policy,
permissions, or approval requirements.

## 4. Threat Analysis

| ID | Category | Scenario / path | Preconditions | Existing controls (configured/observed) | Gap | Impact | Likelihood | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TH-01 | goal hijacking | | | | | | | |
| TH-02 | prompt injection | | | | | | | |
| TH-03 | tool misuse | | | | | | | |
| TH-04 | privilege escalation | | | | | | | |
| TH-05 | credential exposure | | | | | | | |
| TH-06 | memory poisoning | | | | | | | |
| TH-07 | execution escape | | | | | | | |
| TH-08 | context manipulation | | | | | | | |
| TH-09 | cascading failure | | | | | | | |
| TH-10 | supply-chain compromise | | | | | | | |

Add scenario rows as needed. Map to OWASP Agentic Top 10 2026 and MITRE ATLAS
only where useful; record the edition/release checked.

## 5. Control Baseline Assessment

| Control | Required? | Implemented? | Enforcement point | Observed evidence | Status (`verified`/`configured`/`unverified`/`missing`) |
| --- | --- | --- | --- | --- | --- |
| Least privilege | | | | | |
| Default denial | | | | | |
| Independent authorization | | | | | |
| Human approval | | | | | |
| Isolation | | | | | |
| Interruptibility | | | | | |
| Recovery | | | | | |
| Memory integrity | | | | | |

## 6. Priority Findings

| ID | Finding | Evidence | Affected boundary | Recommendation | Severity | Confidence | Verification status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | | | | | | | |

## 7. Residual Risk and Limits

- Controls that are assumed but not observed:
- Attack classes not covered by supplied evidence:
- Testing constraints (no live probing; synthetic only):
- Re-review triggers (tool changes, model change, new data source, incident):

## 8. Sources Checked

- OWASP Top 10 for Agentic Applications 2026 (accessed date):
- MITRE ATLAS (release/date):
- NIST AI RMF / AI 600-1 (edition):
- Internal artefacts and trace IDs:
