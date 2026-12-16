# Retrieval Quality

> **Source:** Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (Lewis et al., 2020); ASSAI review practice
> **Publisher:** NeurIPS / arXiv; Scandium Labs
> **Version or date:** arXiv:2005.11401, 2020; review guidance 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

Retrieval quality is whether the system returns passages that can support an
answer for the task's query distribution. It is not the same as answer quality.

## Corpus and Ingestion

- List every source: owner, update cadence, rights, sensitivity, and known gaps.
- Record parsing and normalization: tables, PDFs, OCR, code blocks, boilerplate,
  language, duplicate documents, and failed parses.
- Check chunking: size, overlap, semantic boundaries, metadata preserved, and
  whether a passage can be retrieved without its heading or context.
- Check embedding model and version, dimension, normalization, and whether old
  vectors remain after a model change.
- Check index type, filters, hybrid/lexical components, and write/update path.
- Record how deletion and re-indexing work and whether stale vectors are removed.

## Query and Retrieval

- Record query rewriting or expansion and its failure modes.
- Record `top_k`, score thresholds, filters, and reranking model.
- Build a held-out query set from a different source or author than any tuning
  set. Include ambiguous, multi-hop, and no-answer queries.
- Measure with denominators: retrieval recall of a relevant passage, precision
  of retrieved set, and failure examples.
- Check filtering before or after retrieval, and whether a filter is applied to
  every query path.
- Check metadata filters for empty results and fallback behavior.

## Evaluation Design

- Separate answerable from no-answer queries.
- Pre-register relevance labels and whether one or multiple passages count.
- Use human review for relevance and for sampled failures.
- Do not use a single demo or a vendor benchmark as evidence.
- Report controls and negative results.

## Failure Modes

| Failure | Check |
| --- | --- |
| Chunk split loses context | Chunk boundary and heading inclusion |
| Stale index | Timestamps, re-index path, deletion |
| Filter bypass | Multi-tenant query with foreign document ID |
| Embedding/version mismatch | Model version and index dimension |
| Query rewrite drift | Compare rewritten and original queries |
| Duplicate or near-duplicate chunks | Deduplication and ranking |
| Unanswerable query forced to answer | No-answer controls and refusal policy |
| Retrieval only from popular sources | Source coverage and sampling |
