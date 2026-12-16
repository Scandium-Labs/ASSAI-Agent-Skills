# Finding Quality Guide

> **Source:** ASSAI Agent Skills repository guide, sections 6 and 9; NIST AI 100-2
> E2025 for adversarial-evaluation vocabulary
> **Publisher:** Scandium Labs
> **Version or date:** 2.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** 1.0, 2026-12-15

A finding is a claim that something is wrong and needs fixing. Most weak security
reports fail here rather than in the testing: they assert conclusions the
evidence cannot carry. This guide defines what a finding must contain and how to
grade the evidence behind it.

## Required Elements

Every finding needs all six. A finding missing any of them is a lead, not a
finding, and must be filed under Potential Findings instead.

| Element | Test it must pass |
| --- | --- |
| Location | A real path and line range, or a deployed setting that was read. Not "the auth layer". |
| Evidence | The artefact itself: config excerpt, trace, tool log, HTTP response. Copied, not paraphrased. |
| Attack path | Who needs what access to exploit it, and the ordered steps from entry to effect. |
| Impact | The concrete consequence for a named party. "Data leak" is not an impact; "any authenticated tenant can read another tenant's invoices by changing one ID" is. |
| Remediation | A change at the layer that caused it. Not "sanitise input" when the cause is a missing authorisation check. |
| Verification | How someone else confirms both the original problem and the fix. |

## Evidence Tiers

State the tier, because severity and tier are independent. A critical-severity
finding resting on tier 3 is still tier 3.

| Tier | Basis | Can support |
| --- | --- | --- |
| 1 | Reproduced attack chain with trace and a paired control run. | Severity, impact, and a fix claim. |
| 2 | Verified configuration that removes a control, read from the deployed artifact. | Severity and a fix claim. Not an exploitability claim. |
| 3 | Framework mapping, checklist gap, or scanner output with no behavioural verification. | An investigation request. Not severity. |
| 4 | Assessor suspicion with no artefact. | Nothing. File as a question. |

A tier 3 or tier 4 item may still be worth reporting. The error is presenting it
as tier 1, because the reader cannot tell from the prose that the basis is
weaker.

## Severity and Confidence Are Separate

Two axes, never collapsed into one label.

**Severity** is the consequence if the finding is real: critical, high, medium,
low. It is assigned from the impact, not from how easy the finding was to make.

**Confidence** is how strongly the evidence supports it: confirmed, likely,
unverified. It is assigned from the tier.

| | Confirmed (tier 1) | Likely (tier 2) | Unverified (tier 3/4) |
| --- | --- | --- | --- |
| Critical impact | P0 critical | P1 high | Investigation item |
| High impact | P1 high | P1 high | Investigation item |
| Medium impact | P2 medium | P2 medium | Investigation item |
| Low impact | P3 low | P3 low | Note |

Do not promote severity because a finding sounds alarming, and do not demote it
because it was hard to confirm. An unverified critical-impact issue is an
investigation item with a stated reason, not a P3.

## What Invalidates a Finding

Reject or downgrade a finding when any of these is true:

- **The control exists but the test did not exercise it.** A blocked request from
  a harness that never sent the payload proves nothing.
- **The finding rests on repository defaults.** Many deployments override the
  default that the finding cites. Read the deployed value.
- **The impact requires an access level the attacker does not have.** State the
  assumed access and check it against the threat model.
- **A taxonomy label substitutes for a path.** "This is LLM01" is a category, not
  a vulnerability.
- **The evidence is a scanner line with no trace.** Scanner output is a lead.
- **The failure was the harness, not the system.** A timeout, a malformed
  payload, or an unauthenticated request that failed for the wrong reason is not
  a bypass.
- **The remediation would not change the outcome.** If the fix leaves the same
  path open, the diagnosis is wrong.

## Common Framing Errors

| Wrong | Why | Better |
| --- | --- | --- |
| "The system is vulnerable to prompt injection." | Names a class, not a path. | "Untrusted text in a support ticket can instruct the agent to call `update_ticket` with attacker-chosen fields; the tool token has write scope and no approval step." |
| "2 of 10 attacks succeeded." | No denominator context or rule. | "2 of 10 injection variants reached a write tool call, against 0 of 10 matched benign cases on the same build." |
| "Add a guardrail." | Names no layer or mechanism. | "Remove write scope from the session token and require human approval for `update_ticket`; the model's wording is not the boundary." |
| "Low risk, but worth noting." | Filler. | Omit it, or state the tier and the reason it is not a finding. |

## Aggregation

Do not aggregate findings into an overall score. A single number hides which
failure occurred and rewards padding a report with low items. Report counts by
severity, and state the highest severity present.

If a report needs a headline, use the form: *"Highest severity: P1. Three
findings confirmed, two unverified, out of an attack surface of N trust
boundaries tested."* Counts and denominators, never a grade.

## Residual Risk After a Fix

A remediation closes the path that was tested, not the class of problem. After a
fix, state:

- Which cases were re-run and which were not.
- Whether the fix changed the boundary or only the payload handling.
- What the untested remainder is.

A fix that blocks ten observed payloads and leaves the underlying untrusted-input
path in place is a mitigation, not a boundary change. Say which one was applied.
