# Example: Safety-Critical Action Harness

> **Source:** ASSAI Agent Skills synthetic example for `ai-harness-engineering`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Synthetic example for method demonstration only. The service, workflow,
thresholds, and findings are fictional. It contains no real operational
procedure, credentials, or destructive action. Any real safety-critical system
requires domain safety review and qualified human governance.

## Scenario

A fictional facilities team proposes an agent that reads sensor summaries and
work orders, drafts a maintenance dispatch, and submits it to an external
scheduling service. A supervisor must approve dispatches above a synthetic
threshold. The team wants a harness review of approval enforcement,
interruptibility, isolation, and recovery before a pilot.

**Review question.** Can the harness guarantee that consequential dispatches
are authorized, reviewed with accurate details, reversible or compensable, and
never duplicated by retries?

## Harness Map

| Layer | Element | Evidence status |
| --- | --- | --- |
| Model | General model proposing dispatch drafts and actions. | Configured |
| Harness | Intake, task contract, context compiler, dispatch tool, approval UI, policy engine adapter, verifier. | Configured; approval behavior assumed |
| Environment | Read-only sensor API, scheduling service sandbox, work-order store. | Configured |
| Platform | Identity provider, audit log, container sandbox, notification service. | Partly assumed |
| Evaluation harness/infrastructure | Synthetic scenario runner for tabletop tests. | Test tooling, not runtime |

**Tools.** `read_sensors` (read), `read_work_order` (read), `draft_dispatch`
(local draft write), `submit_dispatch` (external non-idempotent write),
`cancel_dispatch` (compensating write), `notify_supervisor` (external message).

## Findings

1. **Approval check exists only in the UI adapter, not the dispatcher** — high,
   confidence high, configured. The approval UI records a decision, but the
   dispatcher accepts a boolean `approved` flag passed from the planner context.
   A planner prompt injection, retry, or alternate call path can set the flag
   without a real approval record. Recommend the dispatcher fetch and verify a
   signed or server-side approval record bound to dispatch content hash, target
   service, and expiry; default deny if verification fails.

2. **Approval timeout defaults to allow** — high, confidence high, observed in
   config. The policy file sets `approval_timeout_action: allow` after 15
   minutes to avoid blocking the queue. This defeats meaningful human
   oversight. Recommend default deny/hold, escalate to a backup approver, and
   keep the dispatch in a blocked state until explicit approval.

3. **Retry on submit timeout can duplicate a dispatch** — high, confidence
   high, configured. The scheduling service is non-idempotent for some legacy
   endpoints; the loop retries twice on timeout. No reconciliation query or
   idempotency key path is configured. Recommend require service idempotency
   key support, query by work-order and draft hash before retry, treat timeout
   as unknown outcome, and add duplicate reconciliation with a compensating
   cancel only after confirming duplicate.

4. **Approval summary omits target and parameters** — medium, confidence high,
   observed in UI config. The reviewer sees "Approve maintenance dispatch?" but
   not the target asset, time window, or dispatch category. Recommend show
   exact target, parameters, data, expected effect, and reversibility, and make
   any change invalidate approval.

5. **Cancel signal not checked inside long-running action** — medium,
   confidence medium, configured. The loop checks cancellation between turns,
   but `submit_dispatch` executes up to 120 seconds with no cancellation
   check or safe abort. Recommend short timeouts, cancellation check before
   submission, and an explicit safe-stop path that does not assume the model
   cooperates.

6. **Verification reads only submit response** — medium, confidence high,
   configured. Success is inferred from the API's `200` response; no read-back
   confirms the dispatch exists once, targets the approved asset, and matches
   the approved window. Recommend independent read-back by business key and
   comparison to approved parameters, with outcome labels.

## Controls

- Server-side approval record verified by dispatcher; approval bound to exact
  dispatch hash, target, and expiry; denied when unavailable, expired, or
  changed.
- Default-deny policy for unknown actions and targets; dedicated action class
  with dual approval for high-impact synthetic categories.
- Least-privilege service account: read sensors, create/cancel dispatch only,
  no account or permission administration.
- Idempotency key and reconciliation query; unknown-outcome state; compensation
  path with manual confirmation for duplicate cancellation.
- Sandbox isolates the scheduling client; egress limited to the scheduling
  service; resource/time limits apply.
- Pause, cancel, and emergency stop independent of model; audit log immutable
  with access controls.
- Protected task contract and constraint store survive compaction/restart.

## Verification and Recovery

- **Verification matrix:** for each submitted dispatch, query scheduling
  service by business key; assert exactly one dispatch, matching asset and
  window, approved status; verify sensor readings are not fabricated by checking
  source fetch log. If query fails, outcome `unverified`; never auto-success.
- **Recovery:** on timeout, enter `RECOVERING` and query service before any
  retry; if duplicate found, record incident, verify duplicate identity, then
  cancel the extra dispatch through a separately authorized compensating path.
  On approval expiry, hold and escalate; do not proceed. On cancellation during
  wait, free the draft and preserve trace.
- **Tabletop tests (synthetic):** approval missing, approval expired, approval
  target changed, submit timeout after success, cancel during approval wait,
  verifier unavailable, service returns duplicate-looking response. Do not run
  against live scheduling systems.

## Limits

This is a synthetic design review. It did not inspect a real scheduling API,
test live safety systems, or evaluate model safety. The fictional threshold and
approval roles are illustrative only. Harness controls described here do not
replace domain safety analysis, qualified human oversight, or regulatory
review, and passing scenario tests would not establish that a real deployment
is safe.
