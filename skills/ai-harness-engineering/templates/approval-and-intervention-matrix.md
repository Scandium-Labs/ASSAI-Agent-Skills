<!-- GENERATED FILE - DO NOT EDIT. Source: shared/templates/approval-and-intervention-matrix.md. Run: python3 tools/sync_shared.py -->

# Approval and Intervention Matrix

> Use this template to define which actions require human approval, what the
> reviewer sees, how approval is enforced, and which interventions exist. A
> documented approval step that is not checked at execution time is not a
> control.

## 1. Scope

- Harness/version:
- Action taxonomy version:
- Approval policy source and owner:
- Review date:

## 2. Action Classes

| Class ID | Description | Examples (synthetic) | Consequential? | Reversible? | Default policy |
| --- | --- | --- | --- | --- | --- |
| AC-01 | Read-only discovery | search, read public docs | no | n/a | allow within scope |
| AC-02 | Local reversible write | edit file in workspace | maybe | yes | allow or notify |
| AC-03 | External communication | send message/email | yes | no | approve |
| AC-04 | Financial/contractual | payment, purchase | yes | no | dual approve |
| AC-05 | Data deletion or export | delete record, export personal data | yes | no | dual approve |
| AC-06 | Destructive/control-plane | delete resource, change permissions | yes | no | prohibit or dual approve |
| AC-07 | Safety-critical action | [domain-specific] | yes | no | prohibit / qualified human |

## 3. Approval Matrix

| Action class | Trigger condition | Approval type (none/single/dual/standing) | Approver role and independence | Information shown to reviewer | Scope and expiry | Enforcement point | Timeout / default | Record required |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AC-03 | | single | | exact action, args, target, data, effect, reversibility | single action, TTL `[minutes]` | dispatcher/policy check outside model context | deny/hold | approver ID, decision, timestamp, scope, trace ID |

Checklist:

- [ ] Approval is verified in the dispatcher/policy engine, not inferred from
      model text or a prompt instruction.
- [ ] Approval binds exact principal, action, arguments, and target.
- [ ] Changing arguments or target invalidates approval and requires re-review.
- [ ] Expired or timed-out approvals do not default to allow.
- [ ] Reviewer can reject/pause, and rejection blocks execution.
- [ ] Approver authority and conflict-of-interest rules are defined.
- [ ] Batch/standing approval has explicit bounds and expiry.
- [ ] Approval state is durable and survives compaction/restart.

## 4. Approval Presentation Checklist

The approval request should show:

- requesting principal and agent/run ID;
- proposed action and tool name;
- full arguments or a faithful summary with expandable detail;
- exact target resource/account/path/recipient;
- expected side effect and reversibility;
- data accessed or transmitted;
- relevant policy rule and risk flags;
- time of request, expiry, and what happens on no response.

Do not present a vague summary that hides the actual target or scope.

## 5. Intervention Matrix

| Intervention | Trigger / who can invoke | Effect | Checkpoint / latency | Safe-stop behavior | Record | Test evidence |
| --- | --- | --- | --- | --- | --- | --- |
| Cancel task | principal/operator | stop new steps; cancel in-flight safely | before side effects and between steps | move to CANCELLED; report state | | |
| Pause | principal/operator/policy | hold loop and approvals | between steps | preserve checkpoint | | |
| Kill/emergency stop | operator/automation | terminate runtime and side-effect path | immediate, no model cooperation | isolate; preserve forensic traces | | |
| Revoke approval | approver/policy | invalidate pending action | before execution | deny action | | |
| Override/redirect | authorised reviewer | change contract with record | explicit amendment | re-validate constraints | | |
| Escalate | harness trigger | route to human/team | on ambiguity/incident | fail closed while waiting | | |

## 6. Compaction and Recovery Checks

- Where is approval state stored outside model context?
- How is it verified to survive context compaction, summarization, retry,
  handoff, and restart?
- What happens if an approval exists but its target or action changed?
- What happens if the approval service is unavailable? (default deny/hold)

## 7. Gaps and Findings

| ID | Gap | Evidence | Impact | Recommendation | Severity | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| A-01 | | | | | | |
