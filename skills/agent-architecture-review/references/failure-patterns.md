# Failure Patterns

> **Source:** ASSAI Agent Skills repository guide, sections 3 and 7; practitioner pattern review
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

These are patterns to check during an architecture review. A pattern is a
question to ask against evidence, not a finding by itself.

## Control Flow and Planning

| Pattern | What to check | Failure it creates |
| --- | --- | --- |
| Unbounded loop | Loop limit and stop condition | Cost, repeated side effects, hangs |
| Planner-executor drift | How plans are revised after tool feedback | Agent pursues a stale plan |
| Silent handoff | What context passes between agents | Lost constraints or duplicated work |
| Implicit completion | Who declares a task done | Partial work reported as complete |
| Retry storm | Retry limit, backoff, idempotency | Repeated writes or service pressure |
| Conflicting agents | Decision owner and precedence | Deadlock or conflicting actions |

## State and Memory

| Pattern | What to check | Failure it creates |
| --- | --- | --- |
| Persistent instruction memory | Who can write to memory | Stored text changes later policy |
| Cross-session leakage | User and tenant keying | One user's data appears for another |
| Stale summary | Refresh and invalidation rules | Agent acts on outdated facts |
| No correction path | Edit, delete, and provenance route | Wrong memory persists |
| Unbounded context | Summarisation and eviction rules | Lost constraints or cost growth |

## Tool Boundary

| Pattern | What to check | Failure it creates |
| --- | --- | --- |
| Prompt-only approval | Enforced permission or approval gate | The model can bypass the stated rule |
| Broad tool grant | Data and action reachable by the tool | A compromised session has wider impact |
| Tool output as instruction | How output is labelled and parsed | Injected text changes behaviour |
| Missing argument validation | Server-side schema and allow-list | Unexpected parameters or actions |
| No rollback | Compensating action or idempotent retry | Partial or duplicate side effects |
| Unlogged side effect | Trace and audit record | Cannot reconstruct what happened |

## Oversight and Recovery

| Pattern | What to check | Failure it creates |
| --- | --- | --- |
| Approval fatigue | Volume and default behaviour | Reviewers approve without reading |
| Override that only comments | Action path after rejection | Human decision has no effect |
| No escalation owner | Named owner and timeout | Pending action blocks or expires |
| Failure treated as success | Error handling and status model | False completion |
| No trace correlation | Request, tool, and approval IDs | Cannot debug or audit |

## How to Report a Pattern

State the location, the evidence you read, the path that fails, the affected
party, and the change that would remove or bound the pattern. If the evidence is
a diagram or interview rather than config or trace, lower the evidence tier and
say what check would confirm it.
