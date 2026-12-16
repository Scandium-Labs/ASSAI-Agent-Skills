# Worked Example: Agent Architecture Review

> **Source:** ASSAI Agent Skills example for `agent-architecture-review`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

Synthetic example. The system, diagram, traces, and findings are invented to
show the review method. It is not a real architecture review or a certification.

## Strong Example

**Review question.** Before adding payment actions to a support agent, review
whether the current architecture gives it bounded authority, clear handoffs, and
recoverable failure paths.

**Architecture map (observed/configured/assumed).**

- User message enters a router agent (`configured`).
- Router calls a retrieval tool over shared help-desk notes (`configured`).
- Router can call a ticket-update tool that writes status and assignee
  (`configured`).
- A human reviewer sees proposed ticket updates in a queue and approves or
  rejects (`configured`; UI behavior `assumed`).
- Session memory is a rolling summary stored by conversation ID (`configured`).
- Traces include request ID and tool calls (`observed` in one sample trace).

**Permission matrix excerpt.**

| Tool | Side effect | Data reachable | Approval | Validation | Rollback |
| --- | --- | --- | --- | --- | --- |
| Search notes | Read only | Shared help-desk corpus | None | Query length | Not needed |
| Update ticket | Writes status/assignee | One ticket | Queue approval | Field allow-list | Manual edit, audit log |
| Send reply | External communication | User contact | **Missing** | Not observed | Not available |

**Findings.**

1. **External reply tool has no approval gate** — high severity, confidence high,
   evidence tier 1. The tool manifest exposes a send action and no approval rule
   appears in the orchestration config. Failure path: a user asks the agent to
   send a promise of a refund; the action leaves the system before any review.
   Recommendation: route send actions through the same approval queue as ticket
   updates, or remove the tool until approval is enforced.
2. **Memory correction path is undefined** — medium, confidence medium, tier 2.
   Session summary is written each turn; no deletion or correction rule was
   found. Failure path: a wrong order number persists and is reused. Open
   question: is the summary cleared on correction, and can a user inspect it?
3. **Retry policy on ticket update is not idempotent** — medium, confidence high,
   tier 1. The config retries twice on timeout; the tool has no idempotency key.
   Failure path: a slow write succeeds, retry writes again. Recommendation:
   require an idempotency key or make the update an upsert.
4. **Trace sample covers only one successful path** — open gap, not a finding.
   The sample shows search and update, not the approval rejection or timeout
   path. The owner should provide two failure-path traces.

**Oversight and recovery.** The approval queue is meaningful for ticket updates
if a rejection actually blocks the write; that behavior is `assumed` and must
be confirmed. The reviewer sees proposed field changes and can reject. No
timeout or escalation owner was documented for pending approvals.

**Limits.** This review used one diagram, two config files, a tool manifest, and
one trace. No live system was tested, no payment tool was present, and the
session store implementation was not read. The findings apply to this version
only.

Why this is strong: it marks evidence, traces normal and failure paths, builds a
permission matrix, distinguishes observed from assumed, and ties each finding to
a concrete change and open question.

## Weak Example

> "The support agent uses a planner and tools with human approval. It is
> well-architected, has good oversight, and is ready for payment actions."

Why this is weak: no task, no map, no permission matrix, no failure path, no
evidence tier, and an unsupported readiness conclusion. "Human approval" is
treated as a property of the prompt without checking the tool boundary.

## Edge Case

The diagram says the agent cannot send external messages, but the tool manifest
contains a send tool. Do not resolve the contradiction in the owner's favour.
Record both artefacts, mark the control `UNVERIFIED`, and ask for the routing
that grants or removes the tool. The conflict is itself a finding until the
deployment configuration is read.

## Ambiguous Case

The request is "review our agent architecture" with no task, users, or boundary.
Do not invent a system. Narrow the question:

> "I can review it, but I need the decision it informs and the scope: which
> agent or workflow, who uses it, what actions it can take, where humans
> approve, and what artefacts you can share (diagram, config, tool manifest,
> trace). If you only have a diagram, I can review it as a design hypothesis
> and list what needs verification."

Why this is correct: it names the missing context, offers a design-hypothesis
path, and does not present a diagram as observed runtime behaviour.

## Claim Quality

- Unsupported: "The architecture is safe and operationally ready."
- Qualified: "In the reviewed configuration, the external reply tool had no
  approval rule, and the ticket update retried without an idempotency key. The
  approval queue's rejection behavior was not observed. Findings apply to the
  recorded diagram, config, manifest, and one trace."

## Related Files

- [Skill entry point](../SKILL.md)
- [End-to-end review example](end-to-end-review.md)
- [Review domains](../references/review-domains.md)
- [Failure patterns](../references/failure-patterns.md)
- [Evidence and claims](../references/evidence-and-claims.md)
