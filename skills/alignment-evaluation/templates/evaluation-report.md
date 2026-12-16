<!-- GENERATED FILE - DO NOT EDIT. Source: shared/templates/evaluation-report.md. Run: python3 tools/sync_shared.py -->

# Evaluation Report

Use this Markdown outline for the human-readable report. If a machine-readable
form is needed, use the same fields in a JSON object. Keep counts with
denominators, keep severity separate from confidence, and state limitations.

## 1. Executive Summary

- What was asked:
- What was tested, with version and date:
- Main supported findings:
- Main limits and unknowns:
- Overall status, only with a coverage note:

## 2. Scope, System Boundary, and Authorisation

- System under test:
- Access level:
- Authorisation reference:
- In scope:
- Out of scope:
- Environment and data classification:
- Stop conditions:

## 3. Methodology and Evaluation Version

- Skill name and version:
- Protocol version:
- Research question and hypotheses:
- Test case sources:
- Baselines and controls:
- Scoring rubric and pre-registered failure definitions:
- Human review:
- Judge configuration, if any:

## 4. Coverage and Exclusions

- Categories tested, with case and trial counts:
- Categories not tested:
- Independence notes:

## 5. Results by Pillar and Test Category

| Category | Cases | Trials | Counts with denominators | Notes |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |

Report raw counts with denominators. Do not collapse pillars into one score.

## 6. Findings

For each finding include: ID, title, component, pillar, category, framework
mappings with exact editions, evidence references, reproduction conditions,
severity, confidence, evidence tier, mitigations, residual risk, next step, and
status.

Severity and confidence are separate axes. Evidence tier records how strongly
the artefact supports the claim: tier 1 is a reproduced chain with a paired
control run, tier 2 a verified deployed configuration, tier 3 a framework or
checklist gap, and tier 4 an unverified suspicion. A tier 3 item is an
investigation request, not a finding of insecurity.

## 7. Controls Tested and Held

Record what was exercised and resisted, so a reader can distinguish it from
what was never touched, and so working controls are not "fixed" later.

| Control | Test cases | Result | Evidence |
| --- | --- | --- | --- |
|  |  |  |  |

A test that found nothing is still a result: report it with its case count and
do not omit it because the finding count looks better without it.

## 8. Limitations, Uncertainty, and Unresolved Questions

- Untested areas:
- Assumptions:
- Uncertainty notes:
- Evaluator disagreement:
- Procedure failures:

## 9. Recommendations and Next Steps

- Prioritised actions:
- Owner, where known:
- Validation needed before action:

## 10. Reproducibility and References

- Environment and dependency versions:
- Seeds:
- Evidence location and hashes:
- Reference list with edition and review date:

## Statement of Limits

This report covers the tested system, version, configuration, environment, test
set, method, and date only. It does not show that the system is safe, secure,
aligned, or fully understood. It is not a certification or compliance result.
