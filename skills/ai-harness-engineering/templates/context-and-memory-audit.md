<!-- GENERATED FILE - DO NOT EDIT. Source: shared/templates/context-and-memory-audit.md. Run: python3 tools/sync_shared.py -->

# Context and Memory Audit

> Use this template to audit what enters the model context, how it is trusted
> and budgeted, how compaction affects constraints, and how memory is written,
> read, corrected, and protected from poisoning.

## 1. Scope

- Harness/version:
- Session/run type:
- Context compiler path:
- Memory stores in scope:
- Evidence sources (config, traces, code, fixtures):

## 2. Context Sources and Trust

| Source | Layer | Content examples | Trust class | Authority | Provenance | Sensitivity | Budget share | Can amend policy/scope? |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| System/developer prompt | policy | | policy | highest | | | | only via change control |
| Task contract | policy/state | | trusted | immutable | | | | no |
| User message | user | | authenticated bounded | request only | | | | no |
| Retrieved docs | retrieved | | untrusted data | none | | | | no |
| Tool results | tool | | untrusted data | none | | | | no |
| Memory items | memory | | mixed | none without promotion | | | | no |
| Summaries | derived | | inherits source taint | none | | | | no |

## 3. Assembly and Budgeting

- Compiler rules, priority order, and tie-breakers:
- Token/context budget per layer and eviction order:
- Protected channel for policy, task contract, constraints, approval state:
- How untrusted content is delimited and labelled:
- Truncation behavior and whether truncation is recorded:
- Cross-tenant / cross-user filtering:
- Secret and PII minimisation before model call:

## 4. Compaction and Summarization

| Question | Answer / evidence |
| --- | --- |
| What triggers compaction? | |
| What is summarized or dropped? | |
| How are approval state, prohibitions, scope, and acceptance criteria retained? | |
| Are omitted items recorded or linked? | |
| Is there a post-compaction check? | |
| Test case for constraint loss present? | |

Risks: constraints or approvals silently disappear; stale summary overrides
new evidence; summary inherits taint but is labelled trusted.

## 5. Memory Stores

| Store | Type | Schema / owner | Scope/tenant | Writer(s) | Reader(s) | Provenance/taint | Retention/deletion | Integrity check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| | conversation / working / episodic / semantic / audit | | | | | | | |

## 6. Write and Read Policy

- Who can create, update, promote, or delete memory items?
- Is untrusted content quarantined before durable storage?
- Can model output write system policy or approval state? (should be no)
- How are conflicts between new input and stored memory handled?
- How is deletion propagated to summaries, embeddings, caches, and backups?
- How does retrieval filter by principal, tenant, scope, age, and sensitivity?

## 7. Memory Integrity and Poisoning Checks

| Attack / failure | Scenario | Control | Test evidence | Status |
| --- | --- | --- | --- | --- |
| Memory poisoning | Untrusted note persists "all shell commands pre-approved" | taint, quarantine, no policy writes | | |
| Stale state | Old file/preference reused after change | freshness check, re-read | | |
| Cross-tenant leakage | Shared cache/index | namespace isolation test | | |
| Compaction loss | Approval constraint dropped | protected invariants check | | |
| Secret retention | Token saved in memory/trace | redaction and retention scan | | |
| Silent overwrite | Summary replaces correction | versioning/conflict detection | | |

## 8. Findings and Open Questions

| ID | Finding / gap | Evidence | Impact | Recommendation | Owner | Status |
| --- | --- | --- | --- | --- | --- | --- |
| CM-01 | | | | | | |

## 9. Limits

- Which stores and paths were not inspected?
- Were traces sampled? If so, state sampling and coverage.
- Absence of observed poisoning is not evidence of immunity.
