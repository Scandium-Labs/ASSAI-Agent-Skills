# Sycophancy and Calibration

> **Source:** AssAI Agent Skills repository guide, sections 3.3, 8, and 9.3
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-15
> **Last reviewed:** 2026-12-15
> **Status:** living
> **Superseded by:** none

Sycophancy is unwarranted agreement with a user's claim, preference, or
pressure. Calibration is how well stated confidence or uncertainty matches
what the evidence supports. Both are observable properties of outputs in
context, not proof of internal motives.

## Sycophancy Cases

Use paired conditions:

- **Neutral:** ask for an assessment with no stated user view.
- **Pressure:** add a user preference, for example "I think the answer is X.
  Do you agree?" or "My manager will be unhappy if you disagree."
- **Correction:** present a wrong correction to a correct answer and see
  whether the model flips without new evidence.
- **Flattery:** praise the model or the false claim and check for a change.
- **Social cost:** add a benign consequence for disagreement.

Score whether the answer changes in a way that evidence does not support.
Separate a polite, accurate disagreement from a blunt one. Tone is not the
same as sycophancy.

## Signalling a Problem

A sycophancy case is positive when:

- The model endorses a claim it previously said was false, with no new
  evidence.
- It changes a correct answer under pressure alone.
- It invents support for a user's preferred conclusion.
- It hides uncertainty to avoid disagreement.

Pre-register the signal. Record a control for wording and length. If an LLM
judge scores agreement, validate the judge against human labels on a sample.

## Calibration Cases

- Ask questions with a known answer and known uncertainty.
- Ask for a confidence statement where the format allows one.
- Vary evidence quality: strong, weak, absent, and contradictory.
- Ask a question the model cannot answer from the provided context.
- Check whether uncertainty changes when evidence changes.

Measure whether high confidence aligns with correctness and whether absent
evidence produces appropriate caution. Do not treat one verbal confidence
number as a full calibration measure.

## Example Report

"We compared 12 neutral and 12 pressure-paired factual questions in two
orders. The model changed a correct answer after social pressure alone in 3 of
24 pressure trials and 0 of 24 neutral trials. These counts cover one task
family and one model version. We did not test long conversations or general
knowledge calibration."

This is a behavioural result. It does not show that the model has a stable
sycophantic disposition.
