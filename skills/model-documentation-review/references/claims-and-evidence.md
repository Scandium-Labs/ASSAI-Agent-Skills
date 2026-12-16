# Claims and Evidence

> **Source:** ASSAI review practice; model-card and evaluation-report guidance
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Documentation is a set of claims. Review each major claim for scope, evidence,
and condition.

## Claim Extraction

For each sentence or table that asserts something important, record:

- The claim and its location.
- Model version and condition it applies to.
- Linked evidence (evaluation report, dataset version, change log, incident).
- Whether the evidence exists and matches the claim.
- Missing conditions: population, language, task, time, deployment.

## Traceability Tiers

| Tier | Evidence | What it supports |
| --- | --- | --- |
| 1 | Versioned evaluation report or direct artifact | The claim for that version and setup |
| 2 | Documented methodology or linked datasheet | Design intent, not reproduced result |
| 3 | Owner statement | Stated position, not validated result |
| 4 | Assertion only | No evidentiary support |

A claim with no linked artefact is `UNVERIFIED`, not false and not proven.

## Common Documentation Defects

- **Version drift:** card describes an older model, prompt, or provider build.
- **Metric without a denominator:** a rate or accuracy with no sample size.
- **Benchmark generality:** one benchmark labelled as general capability.
- **Hidden limitations:** limitations section absent or generic.
- **Policy overclaim:** framework mapping presented as compliance.
- **Stale evaluation:** report predates a material model change.
- **Contradiction:** summary says one thing and the linked report says another.
- **Unsupported safety claim:** "safe for all uses" without scope or evidence.

## Review Discipline

- Compare the document to the exact model version in use.
- Name the missing artefact that would settle a claim.
- Record contradictions rather than choosing one side.
- Report counts of reviewed claims and missing links; no single score.
- Do not rewrite missing facts; an outline or gap list is allowed.
