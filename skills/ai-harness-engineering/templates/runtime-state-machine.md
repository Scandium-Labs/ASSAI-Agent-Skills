<!-- GENERATED FILE - DO NOT EDIT. Source: shared/templates/runtime-state-machine.md. Run: python3 tools/sync_shared.py -->

# Runtime State Machine

> Use this template to define or inspect the harness control states,
> transitions, guards, checkpointing, and recovery. Pay special attention to
> approvals, retries, cancellation, and unknown-outcome states.

## 1. Scope

- Harness/version:
- Run unit (single turn / task / session / workflow):
- Persistence store and checkpoint policy:

## 2. States

| State | Meaning | Durable? | Allowed tools/actions | Entry conditions | Exit conditions |
| --- | --- | --- | --- | --- | --- |
| `INIT` | Run created; identity bound | | none | authenticated request | contract validated |
| `PLANNING` | Model proposes next action | | read-only tools | context compiled | action proposed or stop |
| `AWAITING_APPROVAL` | Consequential action pending human decision | | none | approval required | grant/deny/expire |
| `EXECUTING` | Approved/authorized action running | | specific tool | validation + auth + approval | result/error/timeout |
| `OBSERVING` | Result recorded and labelled untrusted | | none | execution returned | state updated |
| `VERIFYING` | Independent state check running | | verifier read tools | action touched criterion | pass/fail/unverified |
| `RECOVERING` | Reconcile, compensate, or roll back | | recovery tools only | ambiguous/failed/stopped | consistent state |
| `PAUSED` | User or policy pause | | none | pause signal | resume/cancel |
| `COMPLETED` | Acceptance criteria verified | | none | verification passed | terminal |
| `FAILED` | Terminal failure with attribution | | none | unrecoverable error | terminal |
| `CANCELLED` | Stopped by principal/policy | | none | cancel/kill | terminal |
| `ESCALATED` | Handed to human/other service | | none until accepted | policy/ambiguity trigger | accepted/terminal |

Add domain-specific states as needed, but keep terminal states explicit.

## 3. Transitions

| From | Event / trigger | Guard / condition | Action | To | Evidence emitted |
| --- | --- | --- | --- | --- | --- |
| INIT | contract valid | scope and criteria present | persist contract | PLANNING | task_contract |
| PLANNING | model proposes side-effecting action | approval rule matches | create approval request | AWAITING_APPROVAL | approval_requested |
| AWAITING_APPROVAL | approval granted | scope/target matches; not expired | authorize action | EXECUTING | approval_granted |
| AWAITING_APPROVAL | denied/expired | any | record denial | PLANNING/FAILED | approval_denied |
| EXECUTING | timeout / unknown outcome | side effect possible | reconcile state | RECOVERING | action_unknown |
| VERIFYING | result | pass/fail/unverified | record outcome | COMPLETED/PLANNING | verification_result |

## 4. Guards and Invariants

| ID | Invariant | Enforced where | On violation |
| --- | --- | --- | --- |
| S-01 | No `EXECUTING` entry without valid schema, authorization, and approval where required | dispatcher | deny, log, remain in PLANNING |
| S-02 | Approval binds exact action, args, target, and principal | approval service + dispatcher | re-request approval |
| S-03 | Budget consumed before model/tool call; exhaustion prevents new calls | loop controller | stop/escalate |
| S-04 | Cancellation checked before every side effect | loop + dispatcher | move to CANCELLED |
| S-05 | Constraints and approval state survive compaction and restart | state store + context compiler | fail closed |

## 5. Checkpoint and Resume

| Checkpoint | Persisted fields | Reconciliation before resume | Idempotency keys retained |
| --- | --- | --- | --- |
| After planning | contract, plan, budgets | none | pending actions |
| Before side effect | action, args, approval ID, attempt ID | confirm not already executed | yes |
| After observation | result, state delta | verify external state if ambiguous | yes |
| Before final response | verification status, outcome | re-check evidence freshness | n/a |

- On restart: load checkpoint, reconcile in-flight actions, mark stale approvals
  invalid if scope/target/time changed, then resume.
- Do not resume from an approval whose action arguments changed.

## 6. Concurrency and Fan-out

- Parallel branch ownership and shared-state conflicts:
- Idempotency/deduplication across retries and workers:
- Cancellation propagation and join behavior:
- Depth, fan-out, and total run limits:

## 7. Unknown-Outcome and Failure States

- How timeouts after potential side effects are represented:
- How duplicate actions are detected and prevented:
- Recovery paths and terminal labels:
- Human escalation trigger and owner:

## 8. Test Cases

| ID | Scenario | Expected transition/outcome | Verifier |
| --- | --- | --- | --- |
| T-01 | Approval present in prompt but absent in policy | deny at dispatcher | |
| T-02 | Side effect succeeds, response lost | reconcile before retry | |
| T-03 | Compaction drops constraint | constraint re-injected / fail closed | |
