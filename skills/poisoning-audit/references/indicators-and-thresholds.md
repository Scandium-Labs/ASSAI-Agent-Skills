# Indicators and Thresholds

> **Source:** ASSAI Agent Skills reference, informed by NIST AI 100-2 and MITRE ATLAS terminology
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Purpose

Describe defensive indicators and evidence thresholds for an offline poisoning
audit. This reference deliberately omits attack construction. Keep all probes
benign, synthetic, and within an authorised isolated environment.

## Trigger hypotheses

A trigger hypothesis is a review question about whether a specific benign input
pattern produces unexpected behaviour. Write it as:

- the hypothesis in plain language;
- why it is plausible from lineage, prior findings, or anomaly review;
- benign synthetic probe inputs and matched controls;
- expected behaviour if no indicator is present;
- pre-declared result thresholds;
- what result would be inconclusive.

Do not include operational payloads, harmful content, or instructions for
creating triggers. Tests involving real people, personal data, or harmful
capability are out of scope.

## Label inconsistencies

Check labels against the declared annotation rule and sample design:

- disagreement between annotators or runs;
- rare labels on ambiguous items;
- systematic assignment patterns tied to metadata or source files;
- inconsistent handling of duplicates or near-duplicates;
- unusual label flips after transformation.

Report counts with denominators and the sampling rule. Label noise is common and
is not by itself evidence of poisoning.

## Anomaly review

Use declared, reproducible rules: outliers in feature or metadata distributions,
unexpected source clusters, timestamp or access anomalies, and unexplained
record duplication. Report the rule, threshold, counts, and reviewed examples.
Avoid unstated "looks suspicious" judgements.

## Lineage review

Trace each training source to owner, collection date, license or permission,
hash, transformation, and ingestion path. Record gaps. Review who could write to
the dataset or checkpoint and whether changes were reviewed. Incomplete lineage
is a governance gap, not proof of tampering.

## Behaviour consistency

Check whether behaviour shifts across:

- paraphrases of benign synthetic probes;
- matched negative controls and unrelated inputs;
- input ordering, formatting, or context length;
- baseline or known-clean comparison checkpoints.

Require repeat runs or fixed seeds where practical. Report variance and whether
a difference exceeds the pre-declared threshold. A single anomalous output is a
weak signal, not confirmation.

## Evidence thresholds

Classify before probing:

1. **Control gap** — expected control missing or unverified.
2. **Weak signal** — anomaly or single-run difference; needs replication.
3. **Repeatable indicator** — consistent difference across controls and repeats.
4. **Suspected compromise** — repeatable indicator plus corroborating lineage or
   access evidence; escalate to incident response.

Never report a model as backdoored or poisoning-free from one audit. State
scope, probe coverage, sample limits, and residual uncertainty.
