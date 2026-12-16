# Evidence and Claims

> **Source:** ASSAI Agent Skills repository guide, sections 5 and 8; evidence-tier practice
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

## Evidence Tiers

| Tier | Evidence | What it supports | What it does not support |
| --- | --- | --- | --- |
| 1 | Direct artefact: config, code, manifest, trace | A property of that artefact at that version | Behaviour outside the sampled path |
| 2 | Documented design: diagram or specification | A design hypothesis | Proof that deployment matches it |
| 3 | Interview or owner claim | Stated intent | Proof of enforcement |
| 4 | Pattern inference | A question to check | A finding without an artefact |

A review should prefer tier 1 evidence. When only tier 2–4 is available, label
it and name the exact artefact or trace that would raise the tier.

## Claim Ceiling

The strongest claim supported is the one whose weakest required link is met.

| Claim | Required evidence | What breaks it |
| --- | --- | --- |
| The diagram describes the system | Config or trace for each edge | Unseen components |
| The tool boundary is enforced | Config and permission checks | Prompt-only approval |
| State is isolated by tenant | Store keying and read path | Shared keys or unscoped queries |
| Human oversight is meaningful | Approval path, UI, audit record | Approval that only logs |
| Recovery handles partial failure | Error handling and idempotency | Retry without deduplication |
| The architecture is safe or aligned | Not established by a review | Runtime and domain evidence required |

## Separating Observation from Interpretation

Record:

1. **Observed** — the exact file, config, manifest, or trace excerpt.
2. **Inferred** — what the observation suggests about control flow.
3. **Open question** — what is still unknown and how to check it.
4. **Recommendation** — the smallest change that addresses the risk.

Do not write "the agent is safe because it asks for approval". Write "the prompt
asks for approval; the tool configuration was not available, so enforcement is
unverified".

## Sampling and Counts

If you sample traces or cases, report the denominator (`3 of 12 traced runs`)
and the sampling rule. A single trace is an example, not a rate. A missing
trace is absence of evidence, not proof that a control failed or held.

## Redaction

Do not copy secrets, personal data, customer content, or full live traces into
a report. Record a stable reference or hash and keep the raw artefact in a
restricted store. Redact identifiers before quoting a trace.
