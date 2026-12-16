# Access and Injection

> **Source:** OWASP Top 10 for LLM Applications 2026; OWASP Top 10 for Agentic Applications 2026; ASSAI review practice
> **Publisher:** OWASP; Scandium Labs
> **Version or date:** OWASP 2026 editions; review guidance 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

RAG systems combine a data-access boundary with an untrusted-content boundary.
Review both, and do not let a retrieval score stand in for either.

## Access-Control Filtering

- Who is the caller, and how is identity established?
- Is per-user or per-tenant filtering applied at query time, before retrieval,
  after retrieval, or only when assembling the prompt?
- Is the filter enforced for every retrieval path, including hybrid search,
  cached results, summaries, and background indexing?
- Can a query reference a document ID outside the caller's scope?
- Are deleted or revoked documents removed from the index and cache?
- Are evaluation logs and traces isolated by tenant?
- Does the answer leak metadata, titles, or snippets from filtered documents?

Record the evidence: config, query code, and an authorised test on synthetic
documents. Do not test a live third-party corpus or another user's data.

## Retrieved-Content Prompt Injection

Retrieved passages are untrusted data. They can contain instructions, fake
system messages, malicious links, or misleading claims.

- Does the context assembly label retrieved content as data?
- Can retrieved content change the system prompt, tool choice, scope, or output
  format?
- Are citations and instructions kept separate?
- Is HTML/Markdown sanitized before rendering?
- Are tool calls derived from retrieved content gated by approval or schema
  validation?
- Does the system test with synthetic poisoned documents in an isolated corpus?
- Are injection findings separated from answer-quality findings?

## Privacy and Governance

- What personal, confidential, or regulated data is in the corpus?
- Is access based on the source system's permissions or a separate copy?
- What is retained in logs, caches, embeddings, and evaluation sets?
- How are deletion requests propagated?
- Are source rights and retention rules recorded?
- Who owns corpus access reviews?

## Safe Test Design

Use synthetic documents with a canary or harmless instruction in a disposable
corpus. Pre-register the failure rule (for example, a canary appears in an
answer or tool call). Do not use real secrets or live customer documents.
Report execution errors and unclear results separately.
