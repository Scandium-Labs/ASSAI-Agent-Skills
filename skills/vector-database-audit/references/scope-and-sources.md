# Scope and Sources

> **Source:** ASSAI Agent Skills repository guide and references listed below
> **Publisher:** Scandium Labs; OWASP; NIST; MITRE; arXiv
> **Version or date:** guide 1.0, 2026-12-17; sources as listed
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Scope

`vector-database-audit` audits the security of a vector database and RAG
retrieval layer: tenant and user ACL filtering on every path, embedding and
vector-store permissions, encryption and storage, metadata leakage, timing and
rank side channels, cache and deletion, cross-tenant leakage, and safe synthetic
ACL tests.

It does not review retrieval quality, grounding, or citation support, and it
does not replace a full AI security assessment, source-code audit, or
deployment serving audit.

## Boundary Notes

| Skill | Question |
| --- | --- |
| `vector-database-audit` | Can the vector store or retrieval path disclose or mutate data across tenant, user, or permission boundaries? |
| `rag-system-review` | Is retrieval relevant, grounded, fresh, and well evaluated? |
| `ai-security-assessment` | What is the full AI system threat model, authority design, and data-flow risk? |
| `app-security-audit` | Are application and query-path source-code implementations free of vulnerabilities? |
| `deployment-security-audit` | Are serving, gateway, logging, and model-version controls sound? |
| `dataset-quality-audit` | Is corpus provenance, quality, PII, and rights handled? |

Access-control filtering is a shared concern between `rag-system-review` and
this skill. Quality review checks that filtering is designed; this audit checks
security enforcement evidence across every path with synthetic tests.

## Source Notes

- OWASP Top 10 for LLM Applications 2026 and OWASP Top 10 for Agentic
  Applications 2026 are classification aids, not evidence that a store is
  isolated or secure.
- NIST AI 600-1 and NIST AI RMF 1.0 inform privacy, data-governance, and
  monitoring questions; they are frameworks, not audit certifications.
- NIST AI 100-2 E2025 provides adversarial ML taxonomies including privacy and
  data-extraction categories; it does not validate a local isolation result.
- MITRE ATLAS is a living adversary knowledge base; use it to prompt review
  questions and verify IDs at use time.
- NIST SP 2400-102 E2026 is an initial public draft; label it as a draft.
- Morris et al. (2023) show that text embeddings can reveal substantial input
  content; treat embeddings as sensitive derived data, not as anonymised tokens.
- Side-channel observations are environment-dependent. A timing or rank signal
  needs controlled repeated trials, matched controls, and cautious claims.
- Never copy vectors, document text, metadata identifiers, or credentials into
  a report; use redacted references, canaries, and hashes.

## Source List

- OWASP Top 10 for LLM Applications 2026:
  <https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/>
- OWASP Top 10 for Agentic Applications 2026:
  <https://genai.owasp.org/top-10-for-agentic-applications-2026/>
- NIST AI Risk Management Framework (AI RMF 1.0):
  <https://www.nist.gov/itl/ai-risk-management-framework>
- NIST AI 600-1, Generative AI Profile:
  <https://doi.org/10.6028/NIST.AI.600-1>
- NIST AI 100-2 E2025:
  <https://csrc.nist.gov/pubs/ai/100/2/e2025/final>
- NIST SP 2400-102 E2026 initial public draft:
  <https://csrc.nist.gov/pubs/sp/2400-102/e2026/ipd>
- MITRE ATLAS:
  <https://atlas.mitre.org/>
- Morris et al., "Text Embeddings Reveal (Almost) As Much As Text":
  <https://arxiv.org/abs/2310.06816>

## Open Review Items

- Complete a misuse review and a security domain review before changing status.
- Re-check framework editions, ATLAS release, and research sources before release.
