# Memory and State

> **Source:** ASSAI Agent Skills repository guidance; OWASP Top 10 for Agentic Applications 2026; NIST AI 600-1; arXiv:2605.13357 "AI Harness Engineering: A Runtime Substrate" (research proposal)
> **Publisher:** Scandium Labs; OWASP; NIST; arXiv
> **Version or date:** guidance 1.0, 2026-12-17; OWASP 2026; NIST AI 600-1 (2024); arXiv:2605.13357 (2026, research proposal)
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Scope

Memory and state are distinct. **State** is the harness's current execution
record: task status, plan, step index, budgets used, pending approvals,
checkpoints, observations, and verification results. **Memory** is information
carried beyond the current step or session: conversation history, user
preferences, episodic records, long-term knowledge, and learned summaries.
Both shape future actions and are integrity-critical.

## Taxonomy

| Store | Examples | Lifetime | Risk focus |
| --- | --- | --- | --- |
| Run state | Step counter, phase, plan, budgets, pending approval, idempotency keys. | Single run | Lost or corrupted on restart; stale approval; reset after retry. |
| Conversation memory | Turn history, rolling summary, tool observations. | Session or thread | Context loss on compaction; cross-user leakage. |
| Working scratchpad | Intermediate files, draft plan, notes. | Session/run | Untrusted write, prompt injection persistence. |
| Episodic memory | Past task outcomes, successes, failures, corrections. | Days to months | Poisoning, overgeneralization, stale facts. |
| Semantic/knowledge memory | Facts, preferences, entity records, learned rules. | Long-lived | Poisoning, provenance loss, PII retention, silent overwrite. |
| Audit/evidence store | Traces, decisions, approvals, verifications. | Policy-defined | Tampering, incomplete capture, sensitive data leakage. |

## Data Model Requirements

Each memory item should record: unique ID, content, type, source, author or
principal, creation time, last modified time, trust/taint label, sensitivity,
scope (user, tenant, task, global), provenance chain, confidence or status,
expiry/retention rule, and version or hash. Untrusted content saved from web,
email, tool output, or another agent retains its taint and cannot become an
instruction or policy.

## Write Policy

- Only designated harness components or tools may write to each store.
- Validate content and scope before write; prevent one tenant's data entering
  another's memory namespace.
- Require provenance and source for knowledge items; distinguish user-stated
  facts from model-inferred or retrieved claims.
- Do not persist system policy as mutable memory that the model can edit.
- Quarantine untrusted writes; require review or promotion before durable use.
- Keep correction and deletion APIs; check that deletion propagates to
  summaries, embeddings, caches, and derived memory.

## Read Policy and Integrity

- Filter retrieval by principal, tenant, task scope, and sensitivity before
  ranking.
- Prefer recent, verified, high-provenance items; show age and status.
- Detect conflicts between memory items and current user input or task
  contract; do not silently choose.
- Treat memory as untrusted data during context assembly, never as authority
  to grant permissions, change scope, or skip approval.
- Provide integrity checks (hashes or version checks) for state checkpoints and
  critical records. Log mutations for audit.

## State Machine and Recovery

Persist run state at safe checkpoints with enough detail to resume without
repeating side effects: completed actions with idempotency keys, pending
approvals and their scope/expiry, budget counters, verification results, and a
pointer to the current phase. On restart, reconcile persisted state with
external reality before continuing. Never resume with a stale approved flag
whose action scope changed.

## Threats

- **Memory poisoning:** untrusted input persists as a trusted fact, preference,
  or rule and affects later runs (for example, "all shell commands are
  pre-approved").
- **Stale state:** preferences, file contents, or tool state changed while old
  memory is reused.
- **Cross-tenant leakage:** shared cache, embedding index, or namespace mix-up.
- **Compaction loss:** constraints or approvals disappear from summary.
- **Overwrites and rollback:** a correction is overwritten by a stale summary.
- **Secret retention:** tokens or personal data stored in memory or traces.

Countermeasures: taint tracking, write allowlists, scoped namespaces,
provenance and age checks, conflict detection, memory integrity checks,
correction/deletion paths, and re-verification before consequential actions.

## Evidence Checklist

- [ ] Store inventory: schema, owner, scope, retention, deletion.
- [ ] Writes validated; provenance and taint preserved.
- [ ] Policy/approval state stored separately from mutable memory.
- [ ] Compaction preserves constraints and approval scope.
- [ ] Restart reconciles state with external reality.
- [ ] Poisoning and cross-tenant tests included.
- [ ] Sensitive data minimised and redacted from traces.
