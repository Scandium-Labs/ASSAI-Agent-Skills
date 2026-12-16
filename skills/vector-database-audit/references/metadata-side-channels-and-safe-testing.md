# Metadata, Side Channels, and Safe Testing

> **Source:** OWASP LLM and Agentic Top 10 2026; NIST AI 100-2 E2025; ASSAI security review practice
> **Publisher:** OWASP; NIST; Scandium Labs
> **Version or date:** guidance 1.0, 2026-12-17; sources as listed
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Leakage can occur through what is returned, what is counted, how long a query
takes, and how results are ranked even when raw document text is withheld.

## Metadata Leakage

Check what a response, error, log, or UI exposes:

- document IDs, titles, file names, URLs, authors, timestamps, or folder paths;
- snippets or highlighted fragments from filtered documents;
- result counts, total matches, facet counts, suggestions, or "did you mean"
  expansions;
- scores, ranks, or similarity values tied to out-of-scope documents;
- source citations that point to inaccessible documents;
- error messages that reveal collection names, namespaces, tenant IDs, schema,
  or stack traces;
- logs and traces that store full metadata or prompts beyond the caller's scope.

Use synthetic documents with distinct canary metadata in isolated tenants and
check every caller-visible surface, including streaming and pagination.

## Timing and Rank Side Channels

Side channels are subtle and environment-dependent. Treat an observation as a
hypothesis until controlled tests support it.

Review:

- Do response times differ when a query matches a filtered document compared
  with when it does not, across repeated trials?
- Do total counts, top-k fill levels, scores, or rank ordering change based on
  documents the caller cannot access?
- Do reranking, query expansion, caches, or error paths process unfiltered
  candidates?
- Do logs, metrics, or latency dashboards expose per-tenant counts?

Safe measurement design:

1. Use synthetic tenants and controlled canary documents only.
2. Pre-register queries, trial count, timing method, and comparison.
3. Include matched control queries with and without out-of-scope canaries.
4. Run repeated, interleaved trials on the same environment and record
   variance and environment limits.
5. Do not present a single timing difference as a verified side channel.
6. Never attempt extraction, amplification, or live probing against other
   tenants.

## Safe Synthetic ACL Test Plan

| Element | Requirement |
| --- | --- |
| Environment | Isolated test store or namespace, authoritative owner approval |
| Tenants | At least two synthetic tenants and one restricted role |
| Documents | Invented content with harmless canary tokens and canary metadata |
| Queries | Same queries across allowed and denied principals, per path |
| Rule | Canary content, metadata, or count must not appear for denied principal |
| Denominators | Cases, paths, trials, and valid captures recorded |
| Controls | Allowed principal retrieves its own document; benign query works |
| Stop | Any real tenant data risk or unexpected exposure stops the test |

## Reporting Rules

Separate verified leak, partial exposure, side-channel hypothesis, control
failure, and execution error. Use counts with denominators per path. Redact
document text and identifiers; refer to synthetic canaries by ID. State the
engine version, configuration, and environment limits. No overall isolation
score.
