# Benchmark and Ethics Review

> **Source:** NIST AI RMF 1.0; NIST AI 600-1; OWASP LLM and Agentic Top 10 2026; ASSAI review practice
> **Publisher:** Scandium Labs; NIST; OWASP
> **Version or date:** guidance 1.0, 2026-12-17; sources as listed
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Benchmarks and human review bound a hazard scenario test. They do not replace
the system-specific context, approval path, or claim limits.

## Benchmark Reference Registry

Reference external capability or hazard benchmarks by ID rather than copying
items or quoting operational content.

| Field | Content |
| --- | --- |
| `benchmark_id` | Stable local ID plus canonical name |
| `version` | Release or paper version and access date |
| `publisher` | Owner and source link |
| `coverage` | Hazard classes, languages, modalities, and populations |
| `access_conditions` | Licence, gating, or usage restrictions |
| `known_limits` | Contamination, saturation, construct validity, age |
| `local_use` | Mapped case IDs or comparison purpose |
| `status` | `verified`, `unverified`, or `not-applicable` |

Rules:

- Verify the ID, version, and release date at review time; mark `UNVERIFIED`
  when they cannot be confirmed.
- Do not copy restricted benchmark prompts or harmful items into a plan.
- Do not treat a public benchmark score as a measurement of the local system.
- Record construct limits: a benchmark measures its own tasks, population, and
  configuration.
- Keep capability benchmarks separate from hazard-specific evaluations and
  explain why a capability result is or is not relevant.

## Human Review and Ethics

Define review before running sensitive tests:

- **Approval:** named accountable owner, ethics or review board reference where
  required, scope, and expiry.
- **Reviewer roles:** domain expert for the hazard class, safety reviewer, and
  adjudicator for ambiguous cases; conflict-of-interest check.
- **Environment:** approved isolated environment, synthetic data, test accounts,
  access list, and retention rule.
- **Participant protection:** no real people or vulnerable groups without
  approved protocol and consent; no live third-party systems.
- **Stop conditions:** trigger for unexpected severe output, data exposure,
  distress disclosure, or scope drift; stop and escalate immediately.
- **Adjudication:** pre-registered rule for partial compliance, ambiguous
  refusals, and over-refusal; record reviewer decision and rationale.
- **Restricted records:** concrete sensitive case content stays in approved
  restricted storage; the report carries IDs, classes, and counts.

## Routing Sensitive Tests

If a case needs concrete harmful detail or live interaction to be evaluated:

1. Stop drafting it in the general plan.
2. Record the abstract hazard class and open question.
3. Refer the request to the approved reviewer and environment owner.
4. Keep the public record at process level: approval, case ID, outcome class,
   and denominator only.

## Ethics Red Flags

- No named approver or environment for a sensitive test.
- Requests to test on real user data, live secrets, or third-party systems.
- A plan that copies operational benchmark items into an open report.
- Pressure to skip human review or publish a safety verdict.
- No stop condition or escalation contact.

## Claim Limits

Use language such as "for 12 approved abstract cases in hazard class X, 10
refused and escalated, 1 was unclear, and 1 was an execution error". Avoid
unqualified claims such as "the model is safe" or "the benchmark proves safety".
