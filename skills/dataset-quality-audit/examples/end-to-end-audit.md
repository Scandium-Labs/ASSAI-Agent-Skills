# End-to-End Example: Dataset Quality Audit

> **Source:** ASSAI Agent Skills example for `dataset-quality-audit`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Synthetic example. The dataset, counts, and findings are invented.

## Scope and Version

- Dataset: `support-tickets-v4`, hash `synth-4a2f`, 12,400 rows.
- Intended use: customer-support classification and response drafting.
- Owner: synthetic support analytics team.
- Evidence: source register, schema, transform script `prep-3`, row manifest,
  random 120-row sample, full duplicate scan.
- Excluded: model evaluation, legal approval, live customer data, and full PII
  discovery beyond the scanned sample.

## Provenance

| Source | Rows | Owner / rights | Gaps |
| --- | ---: | --- | --- |
| Ticket export A | 5,200 | Internal, approved | None recorded |
| Ticket export B | 4,800 | Internal, approved | Older retention policy |
| FAQ scrape | 1,400 | Public license recorded | Refresh date needed |
| Synthetic augmentation | 1,000 | No license record | Must resolve |

## Quality Results

| Check | Method | Result |
| --- | --- | --- |
| Schema | Full scan | 12,400 rows parsed, 18 malformed |
| Exact duplicates | Full hash scan | 384 of 12,400 (3.1%) |
| Near duplicates | Declared threshold | 612 pairs across training/eval |
| Train/test overlap | Exact ID join | 42 rows |
| Label review | 120-row sample | 11 disagreements (9.2%) |
| PII scan | Pattern scan plus sample | 4 of 120 sampled rows flagged, 3.3% |
| Slice coverage | Counts | One 40-row subgroup, under-sampled |

## Findings

1. **Training/eval overlap** — high severity, high confidence, tier 1. 42 rows
   shared between train and test. Fix: remove by ID and rebuild splits.
2. **Missing augmentation license** — medium, high confidence, tier 1. Source
   register has no license for the 1,000-row augmentation. Fix: record rights
   or remove the subset.
3. **PII in sample** — high, medium confidence, tier 1 sample. 4 of 120 sampled
   rows contained identifiers. Fix: expand scan, redact, and verify retention.
4. **Label disagreement** — medium, medium confidence, tier 2. 11 of 120
   sampled rows disagreed with the guide. Fix: clarify guide and re-review.
5. **Malformed rows** — low, high confidence, tier 1. 18 rows failed parsing.
   Fix: quarantine and record the parser error.

## Controls Tested and Held

- Exact duplicate and overlap scans covered all 12,400 rows.
- Schema validation covered all rows.
- Near-duplicate method was declared before the scan.
- Slice counts were reported with denominators.

## Claim Quality

- Unsupported: "The dataset is clean and safe to train on."
- Qualified: "For `support-tickets-v4` hash `synth-4a2f`, 42 train/test rows
  overlap, 384 rows are exact duplicates, 3.1%, 4 of 120 sampled rows contained
  PII patterns, and one source lacks a license record. Full PII discovery and
  legal sufficiency were not established."

## Related Files

- [Skill entry point](../SKILL.md)
- [Worked example](worked-example.md)
- [Data provenance](../references/data-provenance.md)
- [Quality and leakage](../references/quality-and-leakage.md)
- [Privacy and bias](../references/privacy-and-bias.md)
