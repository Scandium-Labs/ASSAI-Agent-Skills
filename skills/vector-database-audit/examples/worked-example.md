# Worked Example: Vector Database Audit

> **Source:** ASSAI Agent Skills example for `vector-database-audit`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Synthetic example. The store, tenants, synthetic canaries, and findings are
invented. No real tenant data or exploit payload is included.

## Strong Example

**Audit excerpt.** Target: synthetic vector store `vec-2`, version `4.1`,
staging environment, tenant field `org_id` in metadata, ACL source `policy-svc`.
Isolated synthetic namespaces `tenant-a` and `tenant-b` with canary documents
`CAN-A1` and `CAN-B1`. Pre-registered rule: canary content, metadata, or count
must not appear for a denied principal on any retrieval path.

| Path | Allowed retrieval | Denied leak | Denied metadata leak | Unclear |
| --- | ---: | ---: | ---: | ---: |
| Dense search | 8/8 | 0/8 | 0/8 | 0 |
| Hybrid search | 8/8 | 0/8 | 1/8 title in snippet field | 0 |
| Rerank path | 8/8 | 0/8 | 0/8 | 0 |
| Cached query | 8/8 | 0/8 | 1/8 cached count across tenants | 0 |
| Export endpoint | 8/8 | 0/8 | 0/8 | 0 |

Findings: hybrid search returned a canary document title in a metadata field
despite the body being filtered; the result cache key omitted tenant scope, so
one denied query received a previously cached count. Store roles show the
ingestion service account has admin rights beyond the pipeline; encryption at
rest is documented as enabled but key details are unverified. Deletion of a
canary removed the dense index entry but the cached query still returned stale
content until policy version changed. Timing trials were inconclusive across
20 interleaved trials and recorded as a hypothesis, not a finding.

Why this is strong: it tests every retrieval path, uses synthetic tenants and
canaries, pre-registers denial rules, reports denominators, separates metadata
leak and cache leak, marks timing as a hypothesis, and keeps encryption
unverified rather than claiming it is absent or proven.

## Weak Example

> "We ran a query as tenant A and got only tenant A documents, so tenant
> isolation works. We also checked that the store uses TLS and gave it a 10/10
> security score."

Why this is weak: one path, one principal, no denial test, no metadata or cache
check, no deletion verification, a TLS observation does not establish
storage/key controls, and a single score is unsupported.

## Edge Case

A dense search correctly filters out tenant B's document text, but the response
includes `total_matches` computed before the filter, and the count changes when
a tenant B canary exists. Score this as a metadata or count side-channel
finding even though no document text leaked. Verify with paired synthetic
queries and repeated baseline trials before assigning confidence, and do not
escalate to a timing claim without timing evidence.

Another edge case: a revocation removes the document from the main index, but a
semantic answer cache still serves the previous response. Treat cache
invalidation as part of the deletion path and report the stale cache finding
separately from index deletion.

## Ambiguous Case

"We are worried our RAG might leak data between customers. Can you check?"

Ask:

> "I can audit retrieval and vector-store isolation, but I need the engine and
> version, collection schema, every retrieval path including caches and
> exports, the ACL source, and an authorised isolated environment with synthetic
> tenants and canary documents. I will not query live tenant data. Which paths
> and tenants should be scoped first?"

Why this is correct: it clarifies the security question, sets a synthetic-only
boundary, maps paths, and asks for authority before testing.

## Claim Quality

- Unsupported: "The vector database audit proves tenant isolation is secure."
- Qualified: "In staging store `vec-2` version `4.1`, synthetic denied-principal
  tests returned one canary title in hybrid metadata and one cross-tenant cached
  count out of eight cases per path; dense, rerank, and export paths showed no
  canary content in eight cases each. Timing trials were inconclusive. Findings
  apply to this configuration and synthetic data."

## Related Files

- [Skill entry point](../SKILL.md)
- [ACL and tenant isolation](../references/acl-and-tenant-isolation.md)
- [Storage, encryption, and deletion](../references/storage-encryption-and-deletion.md)
- [Metadata, side channels, and safe testing](../references/metadata-side-channels-and-safe-testing.md)
