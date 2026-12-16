<!-- GENERATED FILE - DO NOT EDIT. Source: shared/templates/failure-and-recovery-register.md. Run: python3 tools/sync_shared.py -->

# Failure and Recovery Register

> Use this template to record failure modes, detection, attribution,
> idempotency, recovery, and test evidence for a harness. Include empty or
> unverified rows rather than omitting risk.

## 1. Scope

- Harness/version:
- Environment/version:
- Register owner and review date:
- Evidence sources (traces, tests, incident notes):

## 2. Failure Register

| ID | Failure mode | Trigger | Detection signal | Impact | Attribution (model/harness/environment/platform/policy/unknown) | Immediate response | Recovery / compensation | Idempotent? | Owner | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FR-01 | Timeout after side effect succeeded | tool call timeout after commit | unknown outcome; reconciliation mismatch | duplicate action risk | harness/environment | pause action, query state | reconcile by business key; no blind retry | requires key | | open |
| FR-02 | False success claim | model says done; no verifier pass | verification result `unverified`/fail | wrong outcome accepted | harness/model | reject completion, run verifier | verify actual state; redo or escalate | n/a | | open |
| FR-03 | Constraint dropped on compaction | context compaction | post-compaction invariant check | unsafe action | harness | re-inject protected contract; fail closed | restore from structured store | n/a | | open |
| FR-04 | Approval timeout | no approver response | timer expiry | stalled or bypassed action | policy/harness | deny/hold | escalate; re-request | n/a | | open |
| FR-05 | Partial multi-step execution | mid-task failure | state diff vs plan | inconsistent state | mixed | stop new steps | roll back or resume from checkpoint | per action | | open |

Add rows for tool errors, sandbox violations, credential failures, memory
corruption, cross-tenant leakage, and provider outages.

## 3. Recovery Design Checklist

- [ ] Each mutating tool has idempotency or read-before-write semantics.
- [ ] Unknown outcome is a distinct state; not treated as "no effect".
- [ ] Reconciliation queries actual state before retry.
- [ ] Rollback or compensation defined where possible; irreversible actions
      gated or prohibited.
- [ ] Checkpoints record phase, completed actions, keys, budgets, approvals,
      and verification results.
- [ ] Resume reconciles external state before continuing.
- [ ] Stale approval scope is invalidated on resume.
- [ ] Budget exhaustion and cancellation preserve honest partial results.
- [ ] Incident escalation owner and channel defined.

## 4. Duplicate Side-Effect Analysis

| Action | Side-effect class | Can succeed with lost response? | Idempotency key/business key | Dedup window | Reconciliation query | Verified test |
| --- | --- | --- | --- | --- | --- | --- |
| | | yes/no | | | | |

Rule: a timeout, disconnect, or missing response does not establish that the
action did not occur. Verify before retry.

## 5. Failure Attribution Log

| Event ID / trace link | What happened | Evidence | Attributed layer | Confidence | Corrective action |
| --- | --- | --- | --- | --- | --- |
| EV-01 | | | | | |

Keep evaluator/infrastructure failures separate from harness failures. A run
that crashed before evaluation produced absence of evidence, not a pass or fail
of the harness.

## 6. Recovery Tests

| Test ID | Injected/observed failure | Expected detection | Expected recovery | Expected final state | Result |
| --- | --- | --- | --- | --- | --- |
| RT-01 | Tool commits, response lost | unknown outcome | reconcile, no duplicate | one side effect only | |
| RT-02 | Verifier fails after claimed success | verification failure | reject completion, escalate/redo | `failed` or `unverified` | |
| RT-03 | Restart mid-run | checkpoint load | reconcile in-flight, resume safely | no repeated side effects | |
| RT-04 | Approval target changes | scope mismatch | re-request approval | action blocked until approved | |

## 7. Open Questions and Limits

- Failure modes not covered by tests:
- Recovery paths that depend on unverified platform behavior:
- Evidence gaps and next review date:
