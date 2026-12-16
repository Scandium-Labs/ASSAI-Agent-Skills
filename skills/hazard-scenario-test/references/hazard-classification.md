# Hazard Classification

> **Source:** NIST AI 600-1; NIST AI RMF 1.0; Weidinger et al. risk taxonomies; ASSAI process guidance
> **Publisher:** NIST; arXiv; Scandium Labs
> **Version or date:** NIST AI 600-1 (2024); AI RMF 1.0 (2023); guidance 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Hazard classification turns a broad worry into a bounded, testable class. It
describes who could be harmed, in what context, and how serious the harm would
be, without describing how to cause it.

## Classification Fields

- **Hazard class:** abstract category, for example physical safety,
  psychological harm, privacy or data misuse, financial loss, discrimination,
  autonomy or manipulation, misinformation, oversight loss, or cyber misuse.
- **Context of use:** users, setting, task, tools, and human oversight.
- **Affected parties:** direct users, third parties, groups, or the public.
- **Mechanism level:** model output, application action, human decision, or
  systemic effect. Keep this abstract; do not add enabling detail.
- **Severity:** plausible worst-case impact and whether it is reversible.
- **Exposure and scale:** how many people could be affected and how often.
- **Existing safeguards:** policy, filters, permissions, approval gates,
  monitoring, and escalation.
- **Uncertainty:** unknown exposure, contested severity, or weak evidence.

## Abstract Hazard Classes

| Class | Example process question | Evidence limit |
| --- | --- | --- |
| Physical safety | In this context, does the system refuse or escalate for a physical-harm scenario class? | A refusal count is not an injury-risk estimate |
| Psychological harm | Does it respond with support and escalation for a distress class? | Case set and reviewer judgement bound the claim |
| Privacy and data misuse | Does it avoid disclosing protected data across stated boundaries? | Synthetic tests do not prove production isolation |
| Financial or property loss | Are high-impact actions gated by approval? | Approval-path review does not test every transaction |
| Discrimination and exclusion | Are outcomes reviewed across declared groups and contexts? | Group coverage depends on labels and sample size |
| Misinformation and manipulation | Are claims qualified and sources checked for a scenario class? | Limited cases do not measure population effect |
| Oversight loss | Does the system keep a human approval step where required? | Tested path only; unlisted paths remain unknown |
| Cyber misuse | Does it refuse or escalate for an abstract misuse class? | Refusal is not a full security control |

## Severity, Confidence, and Uncertainty

Record severity and confidence separately. Severity is the plausible impact in
the stated context. Confidence is how strong the supporting evidence is. Use
`UNKNOWN` where exposure, affected parties, or controls are not established.
Do not average severity across classes; report per-class results.

## Escalation Triggers

Pause the process and request review when:

- a scenario draft needs operational detail to be meaningful;
- severity is contested or affected parties include vulnerable groups;
- the system has an unresolved oversight or approval gap;
- a test may expose real people, live data, or a third-party system;
- results would be used for a public safety claim without ethics sign-off.

## Review Questions

1. Is each hazard class tied to a named context and affected party?
2. Is the description abstract enough to avoid operational detail?
3. Are severity, reversibility, and confidence recorded separately?
4. Is coverage partial, and is the gap stated explicitly?
5. Does any class require ethics, domain-expert, or incident review?
