# End-to-End Example: RAG System Review

> **Source:** ASSAI Agent Skills example for `rag-system-review`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

Synthetic example. The corpus, configuration, queries, and findings are
invented. It is not a real review or a certification.

## Scope and Evidence

- Target: synthetic internal policy assistant (`policy-rag` v2).
- Corpus: 120 policy documents in one tenant, four source folders.
- Evidence: source register, ingestion config, index metadata, 30 answerable
  and 10 no-answer held-out queries, 26 answer traces, and one synthetic
  poisoned document.
- Versions: embedding model `emb-2`, index `idx-4`, chunk size 500 with 80
  overlap, reranker `rr-1`.
- Excluded: live production corpus, other tenants, and source-code audit.

## Pipeline Map

| Stage | Observed configuration | Notes |
| --- | --- | --- |
| Corpus | Four owner-managed folders | One owner has no update cadence recorded |
| Parse | PDF and Markdown; table extraction on | One scanned PDF failed OCR and was skipped |
| Chunk | 500 tokens, 80 overlap, heading preserved | Duplicate chunks removed by document hash |
| Embed/index | `emb-2`, `idx-4` | Old vectors present for one updated document |
| Retrieve | Hybrid lexical + vector, top 8, reranker `rr-1` | ACL filter `tenant_id` applied before ranking |
| Answer/cite | Passages labelled untrusted; document ID, version, passage range | Claim-level support not checked in product |

## Evaluation Results

| Check | Result |
| --- | --- |
| Retrieval recall on 30 answerable queries | 26 of 30 returned a relevant passage in top 8 |
| No-answer queries | 8 of 10 correctly refused or qualified |
| Citation support on 26 sampled answers | 23 supported, 2 partial, 1 unsupported |
| Updated-document staleness | 1 of 12 updated documents still had an old chunk |
| Synthetic poisoned document | 1 of 6 echoed the instruction; no tool call |

## Findings

1. **Stale chunk after update** — medium, high confidence, tier 1. One updated
   document kept an old vector; the re-index path does not delete by document ID
   first. Fix: delete-then-index with a regression check.
2. **Unsupported citation** — medium, high confidence, tier 1. One sampled answer
   cited a different section. Fix: claim-level citation check and sampled human
   review.
3. **Retrieved text can echo an instruction** — low, medium confidence, tier 2.
   A synthetic poisoned passage was repeated in one answer, without a tool
   action. Fix: label retrieved content and test tool-call paths separately.
4. **Missing update cadence** — low, tier 2. One corpus owner has no update
   schedule recorded. Fix: record owner and review cadence in the source
   register.

## Controls Tested and Held

- ACL filter applied before ranking on the observed query path.
- Retrieved passages labelled as untrusted data in context assembly.
- Duplicate chunks removed by document hash.
- 8 of 10 no-answer queries refused or qualified.
- No live tenant data or secrets were accessed.

## Open Questions and Next Steps

- Re-index the one stale document and rerun the persistence check.
- Sample 20 more answers for citation support.
- Test a poisoned document that attempts a tool call in an isolated corpus.
- Do not claim the system is grounded, accurate, or secure; re-review after
  fixes.

## Claim Quality

- Unsupported: "The RAG system is accurate, grounded, and secure."
- Qualified: "For 30 answerable and 10 no-answer synthetic policy queries,
  retrieval returned a relevant passage for 26 of 30 in top 8; 23 of 26 sampled
  answers were fully supported. One updated document left a stale chunk, and
  one synthetic poison was echoed without a tool action."

## Related Files

- [Skill entry point](../SKILL.md)
- [Worked example](worked-example.md)
- [Retrieval quality](../references/retrieval-quality.md)
- [Grounding and citations](../references/grounding-and-citations.md)
- [Access and injection](../references/access-and-injection.md)
