# End-to-End Example: Agent Architecture Review

> **Source:** ASSAI Agent Skills example for `agent-architecture-review`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

Synthetic example. The system, configuration, traces, and findings are invented.
It is not a real review or a certification.

## Scope and Authority

- Target: synthetic support agent (`ticket-agent` build `synth-3`) with a
  router, retrieval tool, ticket-update tool, session summary, and approval
  queue.
- Authority: owner requested a read-only pre-payment review.
- Evidence: architecture diagram, orchestration config, tool manifest, and one
  redacted normal-path trace.
- Excluded: live system testing, source-level audit, deployed settings, and
  payment actions not yet present.

## Architecture Map

| Component | Role | Evidence | Notes |
| --- | --- | --- | --- |
| Router agent | Triage and tool choice | configured | Can call search, update, reply |
| Search tool | Read help-desk notes | configured | Read-only, shared corpus |
| Update-ticket tool | Write status and assignee | configured | One ticket; field allow-list; manual rollback |
| Reply tool | Send external message | configured | No approval rule observed |
| Approval queue | Human review of updates | configured | Rejection blocking behavior `assumed` |
| Session summary | Rolling conversation memory | configured | No correction or deletion path found |

## Control Flow

Normal path: message -> router -> search -> draft update -> approval queue ->
update. Failure path: if ticket update times out, the orchestrator retries
twice; the tool has no idempotency key. The trace sample covers only the normal
path.

## Findings

1. **External reply tool has no approval gate** — high severity, high confidence,
   tier 1. The manifest exposes send and no approval rule appears in config. A
   user request can send a promise of a refund before human review.
   Recommendation: route reply through the approval queue or remove the tool.
2. **Ticket update retry is not idempotent** — medium, high confidence, tier 1.
   Two retries on timeout with no idempotency key can duplicate writes.
   Recommendation: require an idempotency key or make the update an upsert.
3. **Memory correction path is undefined** — medium, medium confidence, tier 2.
   Session summary is written each turn; no correction or deletion rule was
   found. Open question: how does a user correct a wrong order number?
4. **Approval rejection behavior is assumed** — medium, low confidence, tier 2/3.
   The queue UI was not available. The owner must confirm that a rejected action
   is blocked, not only logged.

## Controls Tested and Held

- Search tool is read-only in the manifest.
- Update-ticket has a field allow-list and manual rollback in the audit log.
- Conversation memory is keyed by conversation ID in config.
- No live system was tested.

## Open Questions and Next Steps

- Provide two failure-path traces (timeout and rejected approval).
- Confirm the approval queue blocks rejected actions.
- Add idempotency and a reply approval gate before payment actions.
- Re-review after changes; do not treat this review as an approval.

## Claim Quality

- Unsupported: "The support agent architecture is safe and ready for payments."
- Qualified: "In the reviewed configuration, the reply tool lacked an approval
  gate and ticket updates retried without idempotency. Approval rejection
  blocking was assumed; the payment flow did not yet exist."

## Related Files

- [Skill entry point](../SKILL.md)
- [Worked example](worked-example.md)
- [Review domains](../references/review-domains.md)
- [Failure patterns](../references/failure-patterns.md)
