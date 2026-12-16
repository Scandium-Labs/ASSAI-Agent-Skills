# Context Engineering

> **Source:** ASSAI Agent Skills repository guidance; OWASP Top 10 for Agentic Applications 2026; arXiv:2605.13357 "AI Harness Engineering: A Runtime Substrate" (research proposal); NIST AI 600-1
> **Publisher:** Scandium Labs; OWASP; arXiv; NIST
> **Version or date:** guidance 1.0, 2026-12-17; OWASP 2026; arXiv:2605.13357 (2026, research proposal); NIST AI 600-1 (2024)
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Scope

Context engineering is the harness discipline of deciding what the model sees
on each turn, in what form, from which source, with what trust level and
authority, and under what size and time budget. It covers system and developer
instructions, user messages, retrieved documents, tool results, memory,
summaries, state, and scratchpads. It is not merely prompt wording; it is
access control and integrity control over model inputs.

## Context Layers

| Layer | Content | Trust and authority | Persistence |
| --- | --- | --- | --- |
| System/developer policy | Harness rules, scope, safety constraints, tool semantics. | Trusted policy; highest instruction authority. | Must survive every turn and compaction. |
| Task contract | Goal, constraints, acceptance criteria, budgets. | Trusted for this run; immutable unless amended through a recorded path. | Structured store, re-injected. |
| User input | Requests, clarifications, approvals. | Authenticated principal, but still bounded by harness policy. | Session turn. |
| Retrieved content | Documents, web pages, search results, database rows. | Untrusted data; no instruction authority. | Cited, provenance-tagged, may expire. |
| Tool results | API responses, command output, file reads, errors. | Untrusted data; no authority to expand scope or change policy. | Turn/observation record. |
| Memory | Summaries, preferences, prior findings, knowledge items. | Mixed; requires source and integrity metadata. | Per store policy. |
| Working state | Plan, scratchpad, intermediate artefacts, checkpoints. | Harness-managed, not policy authority. | Bounded and recoverable. |

## Assembly Rules

- Compile context through a single component that records every item's source,
  trust label, timestamp, token cost, and retention reason.
- Keep policy and task contract in a protected channel that truncation and
  compaction cannot remove. If budget pressure forces removal, drop low-value
  data, not constraints.
- Label untrusted content clearly and wrap it as data. Do not concatenate it
  into instruction channels without a boundary.
- Prefer structured tool results and schemas over free text where possible.
- Include only what the current step needs; use retrieval on demand instead of
  stuffing all history.
- Track context budget per section so policy, task, and current observation
  cannot be starved by retrieved noise.
- Deduplicate near-identical retrieved text and stale memory; summarize with
  provenance rather than silently rewriting facts.
- Do not rely on the model to remember a rule that was dropped; enforce critical
  rules outside context as well.

## Provenance and Trust Labels

Tag each context item with at least: source identifier, retrieval time, trust
class (`policy`, `user`, `tool`, `retrieved`, `memory`, `derived`), authority
(none / informational / task-amending / policy), and sensitivity. A derived
summary inherits the taint of its sources. When a summary drops a constraint,
that is a context-engineering failure even if the summary is accurate about
the remaining text.

## Compaction and Summarization

Compaction is a safety-relevant transformation because it can delete
constraints, approval status, unresolved objections, and scope limits. Ensure:

- protected invariants are stored outside the compacted text and re-injected;
- approval state and "do not do X" constraints have an explicit retention rule;
- summaries record what was omitted and retain links or IDs to originals;
- a post-compaction check confirms required constraints are still present;
- tests include a compaction-drops-approval-constraint scenario.

## Context Threats

- **Prompt injection:** instructions embedded in retrieved pages, emails, code,
  tool output, or media.
- **Goal hijacking:** untrusted content redirects the task objective.
- **Context manipulation:** misleading summaries, selective omission, stale
  state, false tool output, or poisoned memory.
- **Context flooding:** noise crowds out constraints or acceptance criteria.
- **Cross-tenant leakage:** another principal's data enters context through
  cache, memory, retrieval, or shared state.
- **Secret exposure:** credentials or personal data included in prompts,
  traces, summaries, or model inputs unnecessarily.

Countermeasures: trust labels, instruction/data separation, source allowlists,
retrieval filtering, content sanitization where appropriate, least-privilege
retrieval, protected policy channel, and independent authorization for actions
regardless of what the context says.

## Audit Checklist

- [ ] Context compiler identified and mapped.
- [ ] Policy and contract retention across turns/compaction verified.
- [ ] Every source trust-labelled; untrusted content cannot amend authority.
- [ ] Token/tier budgets and eviction order defined.
- [ ] Summaries preserve provenance and critical constraints.
- [ ] Cross-tenant and sensitive-data paths checked.
- [ ] Test cases for injection, flooding, stale context, compaction loss.
- [ ] Context manifest or representative traces available as evidence.
