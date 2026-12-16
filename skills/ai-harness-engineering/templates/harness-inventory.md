<!-- GENERATED FILE - DO NOT EDIT. Source: shared/templates/harness-inventory.md. Run: python3 tools/sync_shared.py -->

# Harness Inventory

> Use this template to establish what the runtime harness is, what it can
> reach, and which artefacts support the review. Mark unsupported items
> `UNKNOWN`. Record observed vs configured evidence separately.

## 1. Identification

| Field | Value |
| --- | --- |
| Review or assessment ID | `[ID]` |
| Harness name and version/commit | `[name, version/commit]` |
| Owner and maintainer | `[owner]` |
| Review date | `[YYYY-MM-DD]` |
| Decision the review informs | `[decision]` |
| Scope in | `[systems, workflows, tools, environments]` |
| Scope out | `[explicit exclusions]` |
| Authority for live testing | `[reference or none; synthetic only]` |
| Data handling constraints | `[redaction, storage, sharing limits]` |

## 2. Layer Map

| Layer | Component / version | Evidence | Status (`observed`/`configured`/`assumed`/`unknown`) |
| --- | --- | --- | --- |
| Model | `[name, snapshot, provider, decoding params]` | `[config/trace]` | |
| Harness | `[version, config, policy version]` | `[repo link/hash]` | |
| Environment | `[image, OS, services, network]` | `[manifest]` | |
| Platform | `[hosting, identity, secrets, sandbox, telemetry]` | `[config]` | |
| Evaluation harness/infrastructure (if in scope) | `[runner, dataset, scorer]` | `[path]` | |

## 3. Components

| Component | Present? | Implementation reference | Notes / gaps |
| --- | --- | --- | --- |
| Entry and session manager | | | |
| Task contract layer | | | |
| Context compiler | | | |
| Tool registry and dispatcher | | | |
| State and memory manager | | | |
| Control loop / planner | | | |
| Identity and authorization | | | |
| Approval service | | | |
| Isolation / sandbox | | | |
| Observability / trace export | | | |
| Verification and recovery | | | |

## 4. Tools and Capabilities

| Tool | Version | Side-effect class | Resource reach | Credential / scope | Approval required? | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| | | read / idempotent write / write / external / destructive / control-plane | | | yes / no / unknown | |

## 5. Identities and Permissions

| Principal | Type (human/agent/service) | Credentials / scopes | Tools allowed | Resources | Delegation rules |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

## 6. State, Memory, and Data Stores

| Store | Contents | Scope / tenant | Writer | Reader | Retention / deletion | Integrity control |
| --- | --- | --- | --- | --- | --- | --- |
| | | | | | | |

## 7. Execution Environment

- Sandbox/container image and digest:
- Filesystem mounts and writable paths:
- Network egress and allowed destinations:
- Process, CPU, memory, and time limits:
- Secrets access path (identifier only; never record values):
- Isolation between tasks/tenants:

## 8. Observability and Verification

- Trace format, exporter, retention, access:
- Events captured (authorization, approvals, tools, state, verification, failures):
- Redaction controls:
- Verification mechanisms per action class:
- Rollback, compensation, and reconciliation mechanisms:

## 9. Evidence Register

| Evidence ID | Artefact | Version / hash | Source | Sensitive? | Covers |
| --- | --- | --- | --- | --- | --- |
| E-01 | | | | | |

## 10. Open Questions

| ID | Question | Why it matters | Owner | Needed by |
| --- | --- | --- | --- | --- |
| Q-01 | | | | |
