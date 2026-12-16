# Control Loop Engineering

> **Source:** ASSAI Agent Skills repository guidance; arXiv:2605.13357 "AI Harness Engineering: A Runtime Substrate" (research proposal); OWASP Top 10 for Agentic Applications 2026; NIST AI RMF
> **Publisher:** Scandium Labs; arXiv; OWASP; NIST
> **Version or date:** guidance 1.0, 2026-12-17; arXiv:2605.13357 (2026, research proposal); OWASP 2026; NIST AI RMF 1.0 (2023)
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Scope

The control loop decides what happens next: call the model, select and run a
tool, observe the result, update state, reflect or replan, continue, pause for
approval, hand off, or stop. It also enforces budgets and termination. A loop
is part of the harness, not the model.

## Loop Structure

A typical bounded loop:

1. **Load** durable task contract, current state, constraints, and budgets.
2. **Compile** context (policy, task, relevant observations, memory).
3. **Propose** next action from the model.
4. **Validate** action schema, target, scope, and policy compatibility.
5. **Authorize** via independent policy; request approval when required.
6. **Execute** in isolation with timeout and cancellation check.
7. **Observe** structured result; mark untrusted; update state.
8. **Verify** if an acceptance criterion or side effect was touched.
9. **Account** budget usage; update retry and failure counters.
10. **Decide** continue, replan, escalate, or stop according to explicit rules.

The model should not control loop termination alone. Termination conditions
include verified goal satisfaction, explicit user cancellation, exhausted
budget, repeated failure threshold, policy stop, missing required approval, or
ambiguous contract requiring clarification.

## Budgets and Limits

Define numeric limits with enforcement points and exhaustion behaviour for:
steps or turns, model tokens, wall-clock time, tool calls, per-tool rate,
retries per action, total retries, spend or quota, subagent or fan-out count,
context size, output size, and data transfer or egress. Exhaustion should
trigger a defined action (stop, summarize partial result, escalate, roll back),
not an unbounded continuation or silent success.

## Retries and Idempotency

- Classify errors: validation (do not retry without change), authorization
  (stop/escalate), permanent (report), transient (bounded retry with backoff),
  and unknown outcome (reconcile before retry).
- Retry only actions whose side-effect class permits it; require idempotency
  keys for mutations.
- **A side effect can succeed while the response is lost.** After a timeout,
  query actual state or reconcile by business key before retrying to avoid
  duplicate emails, payments, tickets, or file writes.
- Cap retries and surface repeated failure; do not loop on the same failing
  call without changing strategy.
- Preserve state and partial results across retries; do not reset approval or
  verification flags.

## Human Intervention and Interruptibility

Provide cancellation at safe points; cancel before side effects, not after.
Approvals need exact action, target, scope, summary, and expiry; a changed
action requires re-approval. Pause loops during pending approval with a defined
timeout and escalation. Provide a kill or pause control that does not depend
on model cooperation. Record each intervention in the trace.

## Multi-Agent and Handoffs

Handoffs must pass a bounded task contract, relevant state, trust labels, and
authority limits; receiving agents do not inherit broader credentials than
needed. Prevent cycles with depth and call limits. Treat inter-agent messages
as untrusted data unless authenticated and authorized. Shared scratchpads need
write ownership and conflict handling.

## Failure Attribution

When a step fails, classify the cause before adapting: model proposal error,
harness validation or authorization defect, environment or external service
failure, platform outage, policy denial, or unknown. A harness should not
convert a harness bug into a model retry loop or silently mark a failed
verification as success.

## Evidence Checklist

- [ ] Explicit loop phases and termination conditions documented.
- [ ] Budgets quantified with enforcement points and exhaustion behaviour.
- [ ] Unknown-outcome handling and idempotency verified.
- [ ] Cancellation checked between steps and before side effects.
- [ ] Approval scope and expiry enforced; re-approval on change.
- [ ] Handoff contract, depth limits, and credential narrowing defined.
- [ ] Failure attribution logged and used in recovery decisions.
- [ ] Tests for timeout-after-success, repeated failure, budget exhaustion,
      cancellation, and approval change.
