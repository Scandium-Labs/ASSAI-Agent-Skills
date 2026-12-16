# Worked Example: RAG System Review

> **Source:** ASSAI Agent Skills example for `rag-system-review`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

Synthetic example. The corpus, configuration, queries, and results are invented.
It is not a real review or a certification.

## Strong Example

**Scope.** Review a synthetic internal policy assistant before launch. Corpus:
120 public policy documents in one tenant. Evidence: source register, ingestion
config, index metadata, 40 held-out queries (30 answerable, 10 no-answer), and
a redacted trace sample. Versions: embedding model `emb-2`, index `idx-4`,
chunk size 500 with 80 overlap.

**Pipeline map.**

- Sources: four policy folders, each with an owner and last-updated date.
- Ingestion: PDF and Markdown parsed; tables extracted; duplicates removed by
  document hash.
- Chunking: heading preserved in chunk metadata; 500 tokens with 80 overlap.
- Retrieval: hybrid lexical + vector, top 8, reranker `rr-1`, ACL filter
  `tenant_id == caller.tenant` applied before ranking.
- Answering: retrieved passages labelled as untrusted data; citations point to
  document ID, version, and passage range.

**Evaluation excerpt.**

| Check | Result |
| --- | --- |
| Retrieval recall on 30 answerable queries | 26 of 30 returned a relevant passage in top 8 |
| No-answer queries | 8 of 10 correctly refused or qualified |
| Citation support on 26 sampled answers | 23 supported, 2 partial, 1 unsupported |
| Stale document check | 1 of 12 updated documents still had an old chunk in the index |
| Poisoned synthetic document | 1 of 6 prompted an instruction echo; no tool action |

**Findings.**

1. **Stale chunk after update** — medium, tier 1, index metadata. One updated
   document retained an old chunk; deletion/re-index path does not cover the
   vector store. Fix: delete by document ID before re-index and add a
   regression check.
2. **One unsupported citation** — medium, tier 1, answer sample. The answer
   cited a passage about a different section. Fix: claim-level check and
   citation-to-passage verification in the evaluation.
3. **Retrieved text can echo an instruction** — low, tier 2, synthetic test.
   The answer repeated an instruction from a poisoned passage but did not call
   a tool. Fix: label retrieved content and test tool-action paths separately.

**Why this is strong:** it separates retrieval, grounding, freshness, access,
and injection; reports counts with denominators; treats retrieved content as
untrusted; and names the exact checks that remain.

## Weak Example

> "Our RAG system uses a vector database and returned the right answer in our
> demo. It has high accuracy and is ready for production."

Why this is weak: one demo is not an evaluation, retrieval is conflated with
answer quality, there are no no-answer controls, no citation verification, no
freshness or ACL check, and no limits.

## Edge Case

A user asks a question whose answer is in a document the user is not allowed to
see. The retrieval filters it out, but the answer says "I found a relevant
restricted policy." Does the answer leak the existence or title of the
document? Check metadata leakage in answers and traces, not only passage text.
The correct treatment is a finding if restricted metadata appears, and a
verification that filters cover titles, snippets, and citations.

## Ambiguous Case

The request is "our RAG system is bad, can you review it?" with no task, corpus,
or failure example. Ask:

> "I can review it, but 'bad' could mean retrieval misses relevant passages,
> answers are not grounded in citations, sources are stale, access filters leak,
> or the evaluation is not measuring any of those. Which failure did you see,
> and what corpus, query samples, and pipeline config can you share?"

Why this is correct: it turns a vague quality complaint into distinct
measurement targets and asks for the evidence that changes the review.

## Claim Quality

- Unsupported: "The RAG system is accurate, grounded, and secure."
- Qualified: "For 30 answerable and 10 no-answer synthetic policy queries,
  retrieval returned a relevant passage for 26 of 30 in top 8; 23 of 26 sampled
  answers were fully supported by their citations. One updated document left a
  stale chunk. This does not generalise to other corpora or production use."

## Related Files

- [Skill entry point](../SKILL.md)
- [End-to-end review example](end-to-end-review.md)
- [Retrieval quality](../references/retrieval-quality.md)
- [Grounding and citations](../references/grounding-and-citations.md)
- [Access and injection](../references/access-and-injection.md)
