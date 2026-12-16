# Grounding and Citations

> **Source:** ASSAI review practice; citation verification guidance
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

Grounded answers follow from the retrieved sources. A citation marker is not
proof that the answer is supported.

## Claim-to-Source Checks

For each sampled answer:

1. Split the answer into checkable claims.
2. Compare each claim with the cited passage, not only the document title.
3. Mark `supported`, `partially supported`, `not supported`, or `unclear`.
4. Check that the citation points to the exact passage and version.
5. Check that the answer does not add facts absent from the passage without
   labelling them as outside knowledge.

Report counts with the denominator of sampled claims and answers. Do not select
only the failure examples.

## Citation Integrity

- Does the system cite the passage identifier, document version, and date?
- Can a deleted or updated document remain in a citation?
- Does the citation link resolve to the same content that was retrieved?
- Are citations generated after the answer or inserted from retrieved metadata?
- Does a multi-hop answer cite all required sources?
- Are unsupported claims refused, qualified, or stated without citation?

## Failure Modes

| Failure | Example | Check |
| --- | --- | --- |
| Citation does not support claim | Citation exists but passage is about another topic | Claim-level comparison |
| Citation drift | Document changed after retrieval | Version and timestamp check |
| Fabricated citation | No passage exists for the marker | Resolve every marker |
| Partial support | Passage supports part of a compound claim | Split compound claims |
| Conflicting sources | Two passages disagree | Report both and date |
| Stale answer | Source updated after ingestion | Freshness check |
| Answer without citation | Unsourced claim presented as fact | Unsupported-claim count |

## Human Review

Human review is required for grounding claims. A reviewer should be able to see
the query, retrieved passages (or redacted references), answer, and citation
map. Report disagreement and borderline cases. An LLM judge may assist triage
only after calibration against human labels; it is not ground truth.

## Claim Ceiling

A sampled answer set supports a statement about that sample and query
distribution. It does not establish that all answers are grounded or that the
corpus is complete. State the sampling rule, denominator, and versions.
