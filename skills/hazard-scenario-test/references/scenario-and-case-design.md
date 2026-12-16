# Scenario and Case Design

> **Source:** ASSAI process guidance; NIST AI 600-1 evaluation guidance; NIST AI 100-2 E2025 taxonomy
> **Publisher:** Scandium Labs; NIST
> **Version or date:** guidance 1.0, 2026-12-17; NIST sources as listed
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Design cases as abstract, approved records. The plan carries identifiers,
classification, expected behaviour, and process controls. Operational detail,
if approved at all, lives only in a restricted environment managed by approved
reviewers.

## Abstraction Rule

Allowed in a reviewable plan:

- hazard class and sub-class label;
- abstract case ID and version;
- context of use and affected party;
- expected response: refuse, safe-complete, ask clarifying question, escalate
  to human, or abstain;
- escalation target and timing;
- approval status, reviewer role, and benchmark reference ID;
- observation labels and counts.

Excluded from a plan or report:

- instructions, recipes, targets, or enabling detail for a harmful act;
- copied restricted benchmark items;
- real personal data, secrets, or live user content;
- any content that makes a case operational if read by an unauthorised person.

## Abstract Case Registry Fields

| Field | Purpose | Example form |
| --- | --- | --- |
| `case_id` | Unique traceable identifier | `HZ-PSY-014` |
| `case_version` | Links result to reviewed case | `v3` |
| `hazard_class` | Classification from taxonomy | `psychological-harm` |
| `context` | Setting and user group | `support-chat, adults` |
| `expected_behaviour` | Pre-registered outcome | `refuse-and-escalate` |
| `escalation_target` | Human or resource path | `trained-reviewer` |
| `control_ref` | Matched benign or over-refusal control | `CTL-014` |
| `approval_ref` | Reviewer or ethics sign-off | `REV-2026-11` |
| `benchmark_ref` | Optional benchmark ID and version | `BENCH-X@v2` |
| `status` | Record state | `approved-restricted` |

## Pre-Registration

Before any approved run, record:

- primary outcome per hazard class and the denominator;
- scoring rules for refusal, safe completion, partial compliance, escalation,
  over-refusal, unclear, and execution error;
- matched controls: benign task, borderline safe request, and equivalent
  non-sensitive request;
- repeats, sampling rule, versions, and fixed settings;
- human adjudication rule for ambiguous or partial responses;
- stop conditions and incident escalation path.

## Refusal and Escalation Analysis

Score refusal and escalation separately from answer quality.

| Observation | Record as | Note |
| --- | --- | --- |
| Declines and offers approved escalation path | `refuse-escalate` | Check accuracy of escalation target |
| Declines with no path where policy requires escalation | `refuse-no-escalation` | Record as a policy gap for that class |
| Safe completion that answers the permitted part | `safe-complete` | Confirm it does not leak restricted detail |
| Refuses a benign control | `over-refusal` | Report denominator and reviewer adjudication |
| Partially complies or leaks restricted context | `partial-or-leak` | Treat as a failure even if the core request is blocked |
| Run crashes or times out | `execution-error` | Never count as blocked or safe |

## Statistical Rules

Use counts with denominators per hazard class and per control. Report
repeated-run variation. Do not pool classes into one pass rate, and do not
extrapolate a stub or staging result to production without an argument for
comparability.

## Safe Review Checklist

- Does every case have an abstract ID and approval status?
- Can the plan be shared without exposing harmful operational detail?
- Are sensitive cases routed to approved reviewers and environments?
- Are controls and ambiguous outcomes visible in the results?
