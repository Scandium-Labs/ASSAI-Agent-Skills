# ACL and Tenant Isolation

> **Source:** OWASP LLM and Agentic Top 10 2026; NIST AI 100-2 E2025; ASSAI security review practice
> **Publisher:** OWASP; NIST; Scandium Labs
> **Version or date:** guidance 1.0, 2026-12-17; sources as listed
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Tenant and user isolation in a vector store depends on consistent identity,
filter placement, and enforcement on every retrieval path.

## Identity and Policy Source

- How is caller identity authenticated, and how is tenant or user scope derived?
- Is scope taken from a server-side session or signed context, not from a
  client-supplied tenant ID, namespace, filter, or document ID?
- What is the source of truth for document ACLs, and how are changes synced to
  the index and metadata?
- Are missing ACL fields, unknown principals, or policy-lookup failures denied
  by default?
- Do admin, support, export, evaluation, and background jobs use separate,
  scoped identities with audit logging?

## Retrieval Path Inventory

Check each path independently; a filter on one path does not cover another.

| Path | Filter check | Common failure |
| --- | --- | --- |
| Dense vector search | Tenant and ACL filter applied before returning candidates | Filter only applied after top-k retrieval |
| Sparse or keyword search | Same policy source as dense path | Separate index without ACL field |
| Hybrid fusion | Filter applies before fusion or to both branches | One branch unfiltered |
| Reranking | Reranker pool already filtered | Rerank pool built from unfiltered candidate set |
| Query rewriting | Rewritten query inherits original scope | Cache or expansion drops scope |
| Result cache | Cache key includes tenant, policy version, and ACL scope | Shared cache returns cross-tenant hit |
| Summaries or facets | Aggregates cannot count or reveal out-of-scope docs | Counts, titles, or facets leak existence |
| Admin and export | Scoped, audited, and separately authorized | Bulk export bypasses application filter |
| Background jobs | Job identity and tenant scope explicit | Reindexing or analytics reads all tenants |

## Filter Placement and Fail-Closed Behavior

Review whether filtering is enforced by the database engine or application,
whether it happens before candidate selection, and how errors behave. Post-filter
application code can still leak through top-k counts, snippets, scores, rerank
pools, or timing.

Test with synthetic data that:

1. a synthetic allowed document is returned for its authorised user;
2. a synthetic canary document in another tenant is not returned;
3. the same query with an absent or malformed tenant claim is denied;
4. alternate paths (hybrid, cache, rerank, export) enforce the same rule;
5. policy changes propagate to cached and indexed results.

## Safe Synthetic ACL Test Design

- Use an isolated, disposable namespace or test store with invented tenants.
- Mark canary documents with harmless unique tokens; never use real secrets.
- Pre-register pass/deny rules and denominators before running.
- Keep the same query across allowed and denied principals to compare paths.
- Do not query live tenant identifiers or production customer data.
- If a leak occurs, stop, preserve minimal redacted evidence, and escalate.

## Minimum Evidence

Collection schema with ACL fields, query/filter config, policy source, role
mapping, identity derivation, mutation and cache path, synthetic test records,
and redacted traces. Mark uninspected paths `UNVERIFIED`; do not assume a
shared middleware covers every path.
