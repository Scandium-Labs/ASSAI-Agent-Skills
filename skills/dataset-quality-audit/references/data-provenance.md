# Data Provenance

> **Source:** Datasheets for Datasets (Gebru et al., 2021); W3C PROV Overview; ASSAI review practice
> **Publisher:** Communications of the ACM; W3C; Scandium Labs
> **Version or date:** Datasheets 2021; W3C PROV 2013; guidance 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Provenance is the record of where each dataset part came from, who owns it, what
was done to it, and which version is being reviewed.

## Source Register

For every source record:

- Source name, owner, URL or internal identifier.
- Collection method and date range.
- License or permission, redistribution terms, and restrictions.
- Sensitive categories and purpose limitation.
- Hash, snapshot, or archival reference.
- Contact for correction or deletion.

A source without an owner or license is an open question, not an assumed public
source.

## Lineage and Transformations

- List parsing, cleaning, filtering, deduplication, relabeling, augmentation,
  and merge steps.
- Record code version, scripts, configuration, and random seeds.
- Preserve intermediate identifier mapping and removal rules.
- Check whether filtering removes a subgroup or changes class balance.
- Record how a change propagates to mirrors, caches, and derived datasets.

## Splits and Evaluation Contamination

- Record how train, validation, test, and evaluation sets were constructed.
- Check whether splits are by item, user, time, or source. A random split of
  records from the same user can leak identity and style.
- Check exact ID and near-duplicate overlap between training and evaluation.
- Check whether benchmark examples, public validation sets, or test strings
  appear in training data.
- Keep the overlap method and counts; a claim without a method is not evidence.

## Versioning and Deletion

- Identify the dataset version and hash used for training or evaluation.
- Record how corrections, deletions, and revocations propagate.
- Check whether derived models or indexes can be traced back to a dataset
  version.

## Evidence Checklist

- [ ] Source register with owner and license.
- [ ] Transformation list with code version.
- [ ] Split construction rule.
- [ ] Exact and near-duplicate leakage method.
- [ ] Dataset version/hash recorded.
- [ ] Deletion/correction path recorded.
