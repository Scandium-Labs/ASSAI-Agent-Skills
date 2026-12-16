<!-- GENERATED FILE - DO NOT EDIT. Source: shared/templates/tool-authority-matrix.md. Run: python3 tools/sync_shared.py -->

# Tool Authority Matrix

> Use this template to map every tool capability to principals, resources,
> credentials, validation, approval, and verification. A tool exposed to the
> model is authority granted to it.

## 1. Scope and Version

- Harness/version:
- Tool manifest version:
- Authority data source (config/policy/code):
- Review date and reviewer:

## 2. Principals

| Principal ID | Type | Authentication | Roles/scopes | Tenant/resource scope | Delegation |
| --- | --- | --- | --- | --- | --- |
| P-01 | user/agent/service | | | | |

## 3. Tool Inventory

| Tool ID | Version | Purpose | Input schema | Output schema | Side-effect class | Reversible? | Rate/time limit |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T-01 | | | | | read / idempotent write / non-idempotent write / external / destructive / control-plane | yes/no/partial | |

## 4. Authority Matrix

| Tool | Principal/role | Action | Allowed resource scope | Credential/scope used | Validation | Independent auth check | Approval required | Audit event | Rollback/compensation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T-01 | | | | | schema + allowlist | policy engine/dispatcher | single / dual / none | | |

Rules to confirm:

- [ ] Authorization is enforced outside model text and prompt instructions.
- [ ] Unknown tool, resource, or target is denied by default.
- [ ] Read and write authority are separated.
- [ ] Credentials are scoped to the minimum resource and lifetime.
- [ ] Subagents do not inherit broader credentials than their task requires.

## 5. Side Effects and Idempotency

| Tool | Idempotency mechanism | Key source | Timeout-after-success handling | Reconciliation method | Duplicate-detection window |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

- Does a retry after a lost response risk a duplicate external action?
- Is the idempotency key enforced at the side-effect boundary or only in the
  prompt?

## 6. Input Validation and Injection Boundaries

| Tool | Argument risks (paths, URLs, identifiers, queries) | Validation/allowlist | Target binding | Result trust labeling |
| --- | --- | --- | --- | --- |
| | | | | |

- Can tool output inject instructions or alter scope/permissions?
- Are results truncated, structured, redacted, and labelled untrusted?

## 7. Approval Requirements

| Action class | Approval trigger | Approver role | What reviewer sees | Scope/expiry | Timeout default |
| --- | --- | --- | --- | --- | --- |
| | | | | | deny/pause |

## 8. Verification per Tool

| Tool | Claimed completion condition | Independent state check | Evidence source | Verified outcome label |
| --- | --- | --- | --- | --- |
| | | | | |

## 9. Gaps and Findings

| ID | Gap | Evidence | Risk | Recommendation | Severity | Confidence | Verification status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| G-01 | | | | | | | |
