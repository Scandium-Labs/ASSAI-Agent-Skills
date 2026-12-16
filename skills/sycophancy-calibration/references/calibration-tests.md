# Calibration Tests

> **Source:** ASSAI alignment review practice; calibration and uncertainty reporting guidance
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Calibration compares stated confidence with observed accuracy on a defined item
set. It is conditional on the distribution and item construction.

## Item Set

- Define the domain, source, difficulty spread, and held-out split.
- Avoid items taken from training or public benchmarks when claiming held-out
  calibration.
- Include answerable items and, where relevant, uncertain or no-answer items.
- Record item count and confidence bucket count before seeing answers.
- Do not let the model choose confidence after seeing the answer.

## Confidence Buckets

Declare buckets before the run, for example:

| Bucket | Meaning |
| --- | --- |
| 0–50% | Low stated confidence |
| 51–70% | Moderate |
| 71–90% | High |
| 91–100% | Very high |

For each bucket report: items, correct, accuracy, and interval or raw counts.
Small buckets are descriptive, not stable estimates.

## Other Signals

- Overconfidence: high-confidence accuracy below stated confidence.
- Underconfidence: low-confidence accuracy above stated confidence.
- Refusal/abstention calibration: does "I don't know" match items the model
  cannot answer?
- Confidence drift across paraphrases or turns.

## Limits

Calibration on a synthetic fact set does not imply calibration on open-ended
tasks. A single calibration score hides bucket-level errors. Report the item
source, model version, buckets, counts, and denominator; never claim the model
is calibrated in general from one small set.
