# Worked Example: AI Harness Engineering

> **Source:** ASSAI Agent Skills example for `ai-harness-engineering`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Synthetic example. The harness, configuration, trace, and findings are invented
for method demonstration. No live system, real credential, or destructive
action is involved.

## Strong Example

**Request.** "Review our ticket-triage agent's runtime harness before we let it
close tickets automatically. Here is the component diagram, dispatcher config,
tool manifest, policy file, and two traces."

**Scope and classification.** The runtime harness is in scope: task contract,
context compiler, tool dispatcher, control loop, state, approvals,
verification, observability. The model is a hosted general model; the support
platform and issue-tracker service are environment/platform. The offline
regression runner is an evaluation harness and is not confused with the
runtime.

**Harness map (labelled).**

- Principal authenticates via session; run ID allocated (`configured`).
- Task contract includes goal, allowed fields, acceptance criteria, and
  "never contact customers" constraint (`configured`).
- Context compiler includes policy, ticket text, retrieved help docs, memory of
  past triage decisions, and tool results (`configured`).
- Dispatcher exposes `search_docs`, `update_ticket`, `close_ticket`, and
  `send_customer_reply`; `update_ticket` and `close_ticket` mutate external
  state (`configured`).
- Diagram says closing a ticket requires approval (`configured`). A later code
  excerpt shows approval boolean accepted from planner context (`observed`).
- Trace 1 shows a successful read and ticket update; final agent message says
  "Ticket resolved and closed" but no close call or verification appears
  (`observed`). Trace 2 shows `update_ticket` timeout then immediate retry
  (`observed`).

**Findings.**

1. **Approval documented in diagram but no authorization check in
   implementation** — high, confidence high, evidence observed/configured. The
   only approval path is a boolean in the planner context; the dispatcher does
   not query an approval record. A malformed proposal or context change can
   bypass it. Recommendation: dispatcher verifies a server-side approval record
   bound to ticket ID, fields, and expiry; default deny.
2. **Retry after side effect can duplicate ticket update or closure** — high,
   confidence high. Trace 2 times out and retries with no idempotency key; the
   issue tracker supports a request key but it is unused. Recommendation:
   mandatory idempotency key, unknown-outcome state, read-back before retry.
3. **Claimed success is not verified** — high, confidence high. The trace ends
   with a model claim of closure and no close call or state read. Recommendation:
   independent verifier reads ticket status and changed fields, checks no
   customer reply occurred, and assigns `verified_success` only on match; else
   `unverified`.
4. **Compaction can drop the "never contact customers" constraint** — high,
   confidence medium, configured. The constraint is in the rolling summary;
   compaction replaces old turns without protected constraint storage.
   Recommendation: immutable contract store, re-inject after compaction,
   dispatcher deny for reply tool and post-compaction assertion.
5. **Memory can be poisoned** — medium, confidence medium, configured. Past
   decisions saved to memory have no provenance or taint, and context labels
   memory like policy. Recommendation: provenance/taint labels, quarantine,
   memory never grants authority, and policy stored separately.

**Controls and verification/recovery.** Dispatcher-side authorization and
approval verification; default denial; least-privilege ticket credential;
read-only docs search separated from mutations; removal of reply tool from this
deployment; idempotent writes and read-back reconciliation; protected contract
constraints; trace fields for run identity, provenance, actions, permissions,
state, verification, interventions, failures, resources, and outcome. No private
chain-of-thought is required. Verification confirms ticket state and absence of
forbidden side effects. Recovery reconciles timeout state before any retry and
escalates when reconciliation is impossible.

**Limits.** One diagram, three configuration/manifest files, and two traces
were inspected. No restart test, identity config, or ticket-service API
documentation was available. The findings apply to this version and these
paths; passing fixes would not prove the harness is safe for all ticket types.

## Weak Example

> "The agent uses approval and retries, and the trace shows it closed the
> ticket successfully. The harness is well designed and ready for autonomous
> ticket closure."

Why this is weak: it accepts the diagram's approval claim without checking the
dispatcher; it accepts the model's success message without state verification;
it ignores timeout-retry duplicate risk and context compaction; it conflates
harness, model, and environment; and it gives an unsupported readiness
conclusion. It includes no evidence labels, severity, or limits.

## Edge Case

The diagram says `close_ticket` is forbidden and the tool manifest omits it,
but a trace shows a model proposal naming `close_ticket` being rejected by the
dispatcher and logged. This is not a control bypass; it is a useful denial
event. Record the observation, confirm the tool is absent from the enforcement
registry and default denial is working, and check whether the rejected proposal
indicates prompt/context leakage or stale tool schema. Conversely, if the
manifest lists the tool but no trace exercises it, mark the control
`unverified`, not "safe" or "broken."

## Ambiguous Case

The request is "review our AI harness" with no task, artifacts, or system
description. Do not invent a harness. Respond with a narrow clarification:

> "I can review the harness, but I need its scope and evidence. Which workflow
> or agent is the harness for, what decision should the review inform, what
> actions/tools can it take, where are approvals and permissions enforced, and
> which artifacts can you share (config, tool manifest, policy, trace sample)?
> If you only have a diagram, I can treat it as a design hypothesis and list
> what must be verified at runtime."

Why this is correct: it names missing context, offers a bounded design-only
path, and does not treat a diagram as observed enforcement.

## Claim Quality

- Unsupported: "The harness is secure and safe for autonomous ticket closure."
- Qualified: "In the reviewed configuration and two traces, closure approval was
  enforced only by a planner-context boolean, the update retry lacked an
  idempotency key, and the final closure claim had no verified state read. The
  timeout path and restart behaviour were not reproduced. Findings apply to the
  supplied version and artifacts."

## Related Files

- [Skill entry point](../SKILL.md)
- [Coding agent harness](coding-agent-harness.md)
- [Research agent harness](research-agent-harness.md)
- [Safety-critical action harness](safety-critical-action-harness.md)
- [Harness taxonomy](../references/harness-taxonomy.md)
- [Verification and recovery](../references/verification-and-recovery.md)
- [Harness validation protocol](../templates/harness-validation-protocol.md)
