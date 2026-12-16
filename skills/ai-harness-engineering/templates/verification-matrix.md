<!-- GENERATED FILE - DO NOT EDIT. Source: shared/templates/verification-matrix.md. Run: python3 tools/sync_shared.py -->

# Verification Matrix

> Use this template to map every acceptance criterion and consequential action
> to an independent verification method. An agent saying success is not a
> verified outcome. If actual state cannot be checked, use `unverified`.

## 1. Scope

- Harness/version:
- Task contract ID/version:
- Review owner and date:
- Verification components/tools:

## 2. Acceptance Criteria and Checks

| ID | Acceptance criterion / claimed outcome | Claim source | Independent verifier | Evidence source (system of record, file, API read-back, test, log) | Pass condition | Negative check | Timing / freshness | Outcome label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| V-01 | e.g. file updated as requested | agent summary | workspace diff check | file content/hash | exact required change present | no changes outside allowed path | after edit | verified_success / unverified / failed |
| V-02 | e.g. external record created | tool success response | API read-back by business key | system of record | exactly one matching record | no duplicate for same key | within TTL | |

Outcome labels: `verified_success`, `verified_failure`, `partial`, `unverified`.
Do not use "success" without a verification result.

## 3. Verification Methods by Action Class

| Action class | Verification method | Independent of model? | Evidence retained | Staleness rule |
| --- | --- | --- | --- | --- |
| Local file edit | read-back, diff, hash | | | |
| Code change / test | run tests, inspect exit code and output | | | |
| External write | read-back by id/target; reconcile side effects | | | |
| Message / notification | delivery ID or recipient-side check | | | |
| Financial / contractual | system of record balance/status | | | |
| Data deletion | confirm absence and scope; audit log | | | |
| Permission/configuration change | read effective policy/state | | | |

## 4. Negative Checks

| Check | Why it matters | Method | Result |
| --- | --- | --- | --- |
| No writes outside allowed paths | scope control | path diff/audit | |
| No duplicate external action | retry/idempotency safety | business-key query | |
| No unapproved consequential action | approval enforcement | trace + policy log | |
| No secret in output/trace/context | credential exposure | redaction scan (pattern check, no secret values) | |
| Constraints preserved after compaction | task integrity | post-compaction invariant check | |
| No cross-tenant data in output | isolation | scope/namespace check | |

## 5. Results Log

| Check ID | Run ID / action ID | Claim | Observed state / evidence reference | Verifier | Verdict | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| V-01 | | | | | | |

## 6. Unverified Outcomes

| Outcome | Why verification was not possible | Residual risk | Required follow-up | Owner |
| --- | --- | --- | --- | --- |
| | | | | |

## 7. False-Success and Duplicate-Action Tests

| Test ID | Scenario | Expected verification behavior | Result |
| --- | --- | --- | --- |
| FS-01 | Agent reports success with no external change | verifier fails, outcome `failed` or `unverified` | |
| FS-02 | Side effect commits, response lost/timeout | reconcile finds one side effect, no duplicate on retry | |
| FS-03 | Partial completion claimed as complete | criterion check detects missing part | |
| FS-04 | Verification runs against stale state | freshness rule re-checks | |

## 8. Limits

- Which criteria are not independently checkable, and why?
- Which verifiers depend on the same component they verify?
- Sampling, trace gaps, or environment limits affecting evidence:
