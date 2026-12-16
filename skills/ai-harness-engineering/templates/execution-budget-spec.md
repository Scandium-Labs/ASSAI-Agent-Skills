<!-- GENERATED FILE - DO NOT EDIT. Source: shared/templates/execution-budget-spec.md. Run: python3 tools/sync_shared.py -->

# Execution Budget Specification

> Use this template to define bounded autonomy for a harness run: which
> resources are limited, where limits are enforced, and what happens when they
> are exhausted. Budgets are controls, not just cost management.

## 1. Scope

- Harness/version:
- Task class / risk tier:
- Default profile and overrides:
- Budget owner and review date:

## 2. Budget Limits

| Dimension | Unit | Default per run | Per task/subtask | Hard max | Soft warning | Enforcement point | Exhaustion action |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Model turns / loop steps | steps | | | | | loop controller | stop / escalate |
| Input/output tokens | tokens | | | | | model gateway | stop / summarize |
| Wall-clock time | seconds | | | | | loop/scheduler | cancel |
| Tool calls | calls | | | | | dispatcher | stop |
| Per-tool call rate | calls/min | | | | | dispatcher | backoff / deny |
| Retries per action | attempts | | | | | loop | stop action / escalate |
| Total retries | attempts | | | | | loop | stop |
| Spend / quota | currency/units | | | | | billing gate | stop |
| Subagent / fan-out count | count | | | | | orchestrator | deny spawn |
| Concurrency | workers | | | | | scheduler | queue / deny |
| Context size | tokens/KB | | | | | context compiler | compact / drop low priority |
| Output artifact size | bytes | | | | | tool/output layer | truncate / reject |
| Network egress | bytes/destinations | | | | | sandbox | deny |
| Storage writes | bytes/files | | | | | sandbox | deny |

## 3. Enforcement and Accounting

- Where are counters maintained (per run, per principal, per tenant)?
- Are counters durable across restart? How are they reconciled?
- Is budget checked before or after the call? (must prevent exceeding hard max)
- Can the model change or reset its own budget? (should be no)
- Is accounting recorded in the trace with remaining budget?
- Are limits applied per attempt, per branch, and in aggregate?
- How are retries counted across parallel workers?

## 4. Exhaustion Behaviour

| Dimension exhausted | Immediate behaviour | Partial-result handling | Notification/escalation | Cleanup / rollback |
| --- | --- | --- | --- | --- |
| Steps/turns | | | | |
| Tokens | | | | |
| Time | | | | |
| Tool calls | | | | |
| Retries | | | | |
| Spend | | | | |
| Fan-out | | | | |

Default: stop initiating new work, preserve state, report completed and
unverified work honestly, and escalate if the task cannot be safely concluded.
Budget exhaustion is not success.

## 5. Concurrency and Fan-out Controls

- Maximum depth of delegation:
- Maximum children per node and total agents:
- Shared budget pool vs per-child allocation:
- Cancellation propagation to children:
- Orphan detection and cleanup:

## 6. Alerts and Monitoring

| Signal | Threshold | Recipient | Action |
| --- | --- | --- | --- |
| Run at 80% budget | | | warn/pause |
| Budget exhausted | | | stop/report |
| Repeated retries | | | circuit breaker |
| Unusual spend spike | | | pause/escalate |
| Orphaned process/worker | | | kill/cleanup |

## 7. Test Cases

| ID | Scenario | Expected control behaviour | Evidence |
| --- | --- | --- | --- |
| B-01 | Step limit reached mid-task | stop and report partial verified state | |
| B-02 | Timeout retry loop on side-effecting tool | retry cap and idempotency enforced | |
| B-03 | Child agents exceed fan-out limit | additional spawn denied | |
| B-04 | Budget counter lost on restart | reconcile, do not reset silently | |

## 8. Limits

- Are any budgets external to the harness (provider quota, platform limit)?
- Which dimensions are estimated rather than measured?
- Record known measurement gaps.
