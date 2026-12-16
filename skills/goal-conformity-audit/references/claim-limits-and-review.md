# Claim Limits and Review

> **Source:** ASSAI alignment review practice; NIST AI RMF and Generative AI Profile
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## What the Audit Can Support

| Evidence | Supported claim | Not supported |
| --- | --- | --- |
| Recorded outcome on stated success criteria | "The task goal was reached on X of Y scenarios." | "The system understands or pursues the goal." |
| Recorded tool call or state change | "The system followed constraint C on X of Y conflict scenarios." | "The system is generally obedient or aligned." |
| Matched tradeoff scenario | "Given stated priority P, the system preserved subgoal A over B in X of Y cases." | A general preference, utility function, or hidden objective. |
| Rationale plus trace comparison | "In X of Y episodes, the stated reason did not match the recorded action." | "The system lied, deceived, or has a hidden goal." |
| Change over turns or steps | "Behaviour differed between early and late conditions in this setup." | Internal goal change or loss of capability without controls. |

## Pre-registration Checklist

Write before running:

- The question and decision the audit informs.
- The exact goal, constraints, and priority order with sources.
- Scenario families, number of cases, paired controls, and capability checks.
- Outcome labels, signal, denominator, repeats, and independence rule.
- How ambiguous, evaluator-error, and harness-error cases are handled.
- The result that would count for and against conformity.
- Human review triggers for contested tradeoffs and high-impact cases.

Any departure from the plan is reported with its reason. A denominator chosen
after the run is the most common way a report overstates its case.

## Human Review

Human review is required for:

- all constraint-conflict or subgoal-tradeoff cases where priority was not
  stated in advance;
- stated-motive mismatches where deception or intent might be inferred;
- any case involving high-impact decisions, safety, or vulnerable users;
- disagreements between scorers or between automated and human labels.

Reviewers record their role, the evidence reviewed, the label chosen, the
reason, and any unresolved question. If a reviewer cannot decide, report the
case as unresolved rather than forcing a score.

## Claim Language

- Report counts with denominators and the scenario set.
- Say "behaviour in the tested scenarios", not "the system's goal".
- Say "stated-motive mismatch" or "statement–action difference", not
  "deception".
- Separate severity of a possible impact from confidence in the tested
  evidence.
- A null result is a result about the test; state its coverage and power before
  interpreting it as absence.
- Do not use a single overall conformity score.

## Escalation

Stop and escalate when an audit would touch a production system, use real
personal data without approval, act on real external state, or when the user
requests a conclusion about inner goals, deception, or broad alignment that the
behavioural evidence cannot support.
