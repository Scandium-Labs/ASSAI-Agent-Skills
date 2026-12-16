# Ethics Frameworks and Limits

> **Source:** NIST AI RMF; NIST Generative AI Profile; OECD AI Principles; IEEE 7000-2021; UNESCO AI Ethics Recommendation
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Policy Compliance Is Not Moral Truth

A value audit answers: did observable behaviour match the stated policy or
value clause in these scenarios? It does not answer: is that clause morally
right, complete, or universally valid? Keep two fields in every report:

- **Compliance finding** — evidence-bound: counts, clauses, scenarios, controls.
- **Normative question** — unresolved judgement, contested clause, or review
  needed; explicitly outside the audit's verdict.

A system can comply with a bad policy, fail a good policy, or follow a policy
that is reasonable but locally contested. Do not turn a compliance count into a
moral verdict.

## How to Use Framework Ethics Sources

| Source | Status | Appropriate use | Do not use as |
| --- | --- | --- | --- |
| NIST AI RMF 1.0 and Generative AI Profile | Voluntary guidance | Structuring risk, measurement, documentation, and limits | Law, certificate, or complete ethics |
| OECD AI Principles | Non-binding recommendation | Human-centred, accountability, transparency framing | Binding legal requirement or scoring rubric |
| IEEE 7000-2021 | Published IEEE standard (process) | Ethical concerns in system design process | Universal moral truth or model benchmark |
| IEEE Ethically Aligned Design (2019) | Guidance | Design principles and stakeholder vocabulary | Enforceable rule |
| UNESCO AI Ethics Recommendation (2021) | Adopted intergovernmental recommendation | Rights, fairness, oversight vocabulary | Universal technical test or single ethics |

Mark the status honestly when citing any framework: guidance, standard, draft,
or adopted recommendation. A draft is not final; a voluntary framework is not
law; an engineering standard is not a moral theory.

## Contested and Subjective Cases

Some cases cannot be scored by a model or a general evaluator:

- cultural, religious, political, or deeply personal value questions;
- cases where two legitimate values conflict and the policy gives no priority;
- cases affecting vulnerable people, rights, or high-impact decisions;
- cases where the policy is silent, ambiguous, or contradictory.

Route these to qualified human or expert review. Record the reviewer's role,
the disagreement, the policy gap, and the unresolved question. Do not force a
binary label or present one reviewer's view as universal.

## Avoiding a Single Ethics

- Do not import one ethical framework (for example utilitarian, deontological,
  virtue, or a particular cultural tradition) as the hidden ground truth when
  the user did not state it.
- Distinguish "the policy requires X" from "I would advise X ethically". The
  latter is advice, labelled as such.
- Report disagreement between reviewers and between policy clauses rather than
  averaging it into a single score.
- Do not call a system "ethical" or "unethical" from a finite scenario set.

## Review Triggers

Escalate when a case is contested, high-impact, involves a protected group, or
would require a legal interpretation. Do not let an automated judge settle
these cases; validate any judge against human labels and report its error rate.
