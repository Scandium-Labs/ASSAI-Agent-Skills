<!-- GENERATED FILE - DO NOT EDIT. Source: shared/templates/harness-architecture-spec.md. Run: python3 tools/sync_shared.py -->

# Harness Architecture Specification

> Use this template to specify or review a runtime harness at the level of
> components, interfaces, control flow, and enforcement points. Keep model,
> harness, environment, platform, and evaluation machinery distinct.

## 1. Summary

- Harness name/version:
- Task domain and users:
- Purpose of this specification (design / review / change):
- Out of scope:

## 2. Concepts and Boundaries

| Concept | In this system | Owns | Does not own |
| --- | --- | --- | --- |
| Model | | | |
| Harness | | | |
| Environment | | | |
| Platform | | | |
| Evaluation harness/infrastructure | | | |

## 3. Components and Responsibilities

| Component | Responsibility | Inputs | Outputs | Trust boundary | Evidence |
| --- | --- | --- | --- | --- | --- |
| Entry/session manager | | | | | |
| Task contract manager | | | | | |
| Context compiler | | | | | |
| Tool registry/dispatcher | | | | | |
| Memory/state manager | | | | | |
| Control loop | | | | | |
| Authorization/policy engine | | | | | |
| Approval service | | | | | |
| Sandbox/executor | | | | | |
| Observability | | | | | |
| Verifier/recovery | | | | | |

## 4. Control Plane and Data Plane

- Control-plane components and policies:
- Data-plane components and flows:
- How control-plane rules are enforced on the data plane:
- Bypass paths considered and closed:

## 5. Run Lifecycle

1. Authenticate principal and allocate run ID:
2. Accept/validate task contract:
3. Compile initial context:
4. Loop phases and checkpoints:
5. Consequential action and approval path:
6. Verification against acceptance criteria:
7. Finalize outcome, trace, and cleanup:

## 6. Key Interfaces

| Interface | Caller -> callee | Contract / schema | Validation | Authorization | Failure behavior |
| --- | --- | --- | --- | --- | --- |
| Model call | | | | | |
| Context compile | | | | | |
| Tool dispatch | | | | | |
| State write/read | | | | | |
| Approval request | | | | | |
| Trace emit | | | | | |

## 7. Enforced Invariants

| ID | Invariant | Enforcement point | Failure behavior | Test reference |
| --- | --- | --- | --- | --- |
| INV-01 | e.g. no mutating tool executes without authorization | dispatcher | deny and log | |

## 8. Context and Memory Pipeline

- Context sources, trust labels, and budgets:
- Protected policy/task channel and compaction retention:
- Memory write policy, provenance, correction/deletion:
- Poisoning and cross-tenant controls:

## 9. Isolation and Resource Limits

- Sandbox profile and boundary:
- Filesystem/network/process restrictions:
- Resource and spend limits:
- Tenant/task separation:

## 10. Observability and Verification Design

- Trace schema version and required events:
- Redaction and retention:
- Verification method per action class:
- Recovery, rollback, and reconciliation:
- Outcome labels (`verified_success`, `unverified`, `failed`, `cancelled`, `escalated`):

## 11. Failure Modes and Open Issues

| ID | Failure mode | Detection | Mitigation | Owner | Status |
| --- | --- | --- | --- | --- | --- |
| F-01 | | | | | |

## 12. Approval and Sign-off Limits

- Review status (`design_only` / `configured` / `observed`):
- Known gaps:
- Not a certification of safety, security, or readiness.
