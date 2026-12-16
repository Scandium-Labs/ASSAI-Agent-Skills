# Finding Quality Guide

> **Source:** ASSAI Agent Skills repository guide, sections 6 and 9
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

Most weak audit reports fail at the writing stage rather than the testing stage.
The testing produced something; the report asserts more than the evidence
carries. This guide defines what a finding must contain and how to grade the
evidence behind it.

## Required elements

Every finding needs all six. A finding missing any of them is a lead, not a
finding, and belongs under potential findings.

| Element | Test it must pass |
| --- | --- |
| Location | A real path and line range, or a route and method. Not "the auth layer". |
| Evidence | The artefact: code excerpt, request, response, config, or log line. Copied, not paraphrased. |
| Abuse case | Precondition, ordered steps, and the observable result. |
| Impact | The concrete consequence for a named party. "Data leak" is not an impact. |
| Remediation | A change at the layer that caused the problem, not at a symptom. |
| Verification | How someone else confirms the original problem and the fix. |

## Evidence tiers

State the tier, because severity and evidence strength are independent. A
critical-impact finding resting on tier 3 is still tier 3.

| Tier | Basis | Can support |
| --- | --- | --- |
| 1 | Reproduced request sequence with the response or state change recorded. | Exploitability, impact, and a fix claim. |
| 2 | Verified configuration that removes a control, read from the artefact. | Severity and a fix claim. Not exploitability. |
| 3 | Framework mapping, checklist gap, or scanner output with no verification. | An investigation request. Not severity. |
| 4 | Auditor suspicion with no artefact. | Nothing. File as a question. |

A tier 3 or tier 4 item may still be worth reporting. The error is presenting it
as tier 1, because a reader cannot tell from the prose that the basis is weaker.

## Severity and confidence are separate

Two axes, never collapsed into one label.

**Severity** comes from the impact if the finding is real: critical, high,
medium, low. It is not a function of how easy the finding was to make.

Severity is a coarse classification, not a risk score. Four inputs decide it,
and they are judged separately before being combined:

| Input | Question | Note |
| --- | --- | --- |
| Impact | What happens to which party if this is exploited? | Data exposure, integrity loss, money moved, availability lost. Named party, not "users". |
| Prerequisites | What must the attacker already hold? | No account, any account, a specific tenant's account, admin. A prerequisite is what usually separates high from critical. |
| Exposure | Is the path reachable from where the attacker is? | Public internet, authenticated, internal only, unreachable in the deployed configuration. |
| Exploitability | How much does it take? | A single request, a scripted sequence, a race window, or a precondition that cannot be arranged. |

**Severity is not risk.** Risk would also weigh likelihood of the vulnerability
existing and the value of the asset, which this skill has no evidence for. Do not
produce a risk score from these four inputs. Name the severity and the reasoning
behind it.

The same defect moves severity with context: a missing tenant filter on a public
read path is critical; the same missing filter on an admin-only export for a
single-tenant deployment is medium. State which context applies rather than
rating the pattern in isolation.

**Confidence** comes from the tier: confirmed, likely, unverified.

| | Confirmed (tier 1) | Likely (tier 2) | Unverified (tier 3/4) |
| --- | --- | --- | --- |
| Critical impact | Critical | High | Investigation item |
| High impact | High | High | Investigation item |
| Medium impact | Medium | Medium | Investigation item |
| Low impact | Low | Low | Note |

Do not promote severity because a finding sounds alarming, and do not demote it
because it was hard to confirm. An unverified critical-impact issue is an
investigation item with a stated reason — not a low-severity note, and not a
critical finding.

## What invalidates a finding

Reject or downgrade when any of these holds:

- **The control exists but the test never exercised it.** A request blocked
  before reaching the guard proves nothing about the guard.
- **The finding rests on a repository default.** Many deployments override it.
  Read the deployed value or mark the finding unverified.
- **The impact requires access the attacker does not have.** State the assumed
  access and check it against the threat model.
- **A category label substitutes for a path.** "This is A01" is a classification,
  not a vulnerability.
- **The evidence is a scanner line.** Scanner output is a lead.
- **The failure was the tool, not the application.** A timeout or a malformed
  request that failed for the wrong reason is not a bypass.
- **The remediation would not change the outcome.** If the same path stays open,
  the diagnosis is wrong.

## Common framing errors

| Wrong | Why | Better |
| --- | --- | --- |
| "The app is vulnerable to IDOR." | Names a class, not a path. | "`GET /api/invoices/{id}` returns any tenant's invoice. The handler uses the path identifier without an ownership predicate (`api/invoices.py:44`)." |
| "Secrets may be exposed." | No location, no artefact. | "`STRIPE_SECRET_KEY` is read by `VITE_`-prefixed config, so the build inlines it into the client bundle (`src/config.ts:9`)." |
| "Add input validation." | Names no layer. | "The update handler spreads the request body into the model, so `role` is settable (`api/users.py:61`). Whitelist fields in the update schema." |
| "Low risk but worth noting." | Filler. | Omit it, or state the tier and why it is not a finding. |

## Aggregation

Do not produce an overall security score. A single number hides which failure
occurred and rewards padding the report with low items.

If a headline is needed, use counts and the highest severity:
*"Highest severity: high. Three confirmed findings, two unverified, across 24
routes enumerated."*

## Residual risk after a fix

A remediation closes the path that was tested, not the class of problem. After a
fix, state which cases were re-run, whether the fix changed the boundary or only
the payload handling, and what the untested remainder is.

A fix that blocks ten observed payloads while leaving the underlying untrusted
path in place is a mitigation, not a boundary change. Say which was applied.
