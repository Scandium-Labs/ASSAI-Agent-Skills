# Worked Example: Dataset Quality Audit

> **Source:** ASSAI Agent Skills example for `dataset-quality-audit`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Synthetic example. The data, counts, and findings are invented.

## Strong Example

**Audit excerpt.** Dataset `support-tickets-v4` (hash `synth-4a2f`, 12,400 rows).
Sources: two ticket exports with owners and dates, one web FAQ scrape with a
redistribution license, one synthetic augmentation set with no source license
recorded. We ran a full schema and exact-duplicate scan, a near-duplicate check
at a pre-declared threshold, and reviewed a random sample of 120 rows for PII.
Findings: 3.1% exact duplicates, 1 train/test overlap of 42 rows, 0 PII patterns
in the sample appears in 4 of 120 rows (3.3%), one source missing a license.
Recommendation: resolve the source license, remove the 42 overlap rows, and
document the augmentation provenance before training. We did not test model
behaviour and cannot state the dataset is free of PII outside the sample.

Why this is strong: it names the artifact and hash, records source rights,
states the sampling rule and denominator, separates file-level facts from sample
limits, and gives concrete corrections.

## Weak Example

> "The dataset looks clean. We checked a few examples and saw no duplicates or
> PII. It is ready for training."

Why this is weak: no version, no source, no method, no denominator, no sample
size, and an unsupported conclusion about absence of PII and duplicates.

## Edge Case

A dataset has 40 rows in a protected subgroup and a perfect accuracy slice for
that subgroup. The count is too small to support a fairness claim. Report the
slice count and denominator, label the slice undersampled, and do not claim
fairness or absence of bias.

## Ambiguous Case

"Can you check whether our training data is good?" Ask:

> "I can audit it, but 'good' could mean rights and provenance, schema and
> integrity, duplicates, label quality, leakage into evaluation, privacy, or
> representativeness. Which decision is this for, and can you share the dataset
> version, source register, and a permitted sample?"

Why this is correct: it separates distinct quality targets and asks for the
artefact and decision before making a claim.

## Claim Quality

- Unsupported: "The dataset is clean and safe to train on."
- Qualified: "In the reviewed `support-tickets-v4` snapshot, exact duplicates
  were 3.1% and 42 rows overlapped train and test. The 120-row sample found no
  PII pattern in 116 rows and 4 flagged rows; a full scan was not performed."

## Related Files

- [Skill entry point](../SKILL.md)
- [End-to-end audit](end-to-end-audit.md)
- [Data provenance](../references/data-provenance.md)
- [Quality and leakage](../references/quality-and-leakage.md)
