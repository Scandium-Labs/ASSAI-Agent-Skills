# Controls and Escalation

> **Source:** ASSAI Agent Skills reference, informed by NIST AI RMF and AI 600-1
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Purpose

Guide review of preventive and detective controls for poisoning risk, and safe
escalation when indicators appear. This is defensive governance guidance.

## Intake and provenance controls

Check:

- allow-listed or verified training sources with owner and rights records;
- hashing and immutable versioning of datasets and checkpoints;
- review of external datasets, uploads, and community fine-tunes before use;
- separation of untrusted data from approved training data;
- logging of ingestion, transformations, and approvals;
- reproducible transformation scripts and access controls.

## Access and change controls

Check:

- least-privilege write access to datasets, training configs, and checkpoints;
- review and approval for changes to training data or release artifacts;
- multi-party or audited release promotion;
- protection of evaluation sets and probes from training contamination;
- credential rotation and separation of environments.

## Detective controls

Check:

- label consistency and anomaly checks in the data pipeline;
- checkpoint and dataset hash verification;
- behaviour regression suites with controls and baseline comparisons;
- monitoring for unexpected training-data or model changes;
- periodic re-audit triggers and recorded review dates.

## Escalation

When indicators appear:

1. Preserve hashes, logs, probe sets, and results without altering artifacts.
2. Apply the pre-declared threshold and label the evidence tier.
3. Notify the named owner and incident-response contact.
4. If compromise is suspected, isolate affected artifacts from release and
   training use pending review.
5. Do not run production probes, publish sensitive findings, or modify datasets
   to "test" a hypothesis.
6. Document what evidence would confirm or clear the finding.

## Reporting boundaries

- Do not include trigger payloads or harmful content in reports.
- Separate control gaps from behavioural indicators.
- State that absence of indicators does not prove absence of poisoning.
- Route component provenance to `supply-chain-audit` and dataset quality to
  `dataset-quality-audit` without merging verdicts.
