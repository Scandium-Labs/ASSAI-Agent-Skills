# Privacy and Bias

> **Source:** NIST AI RMF Generative AI Profile; Datasheets for Datasets; ASSAI review practice
> **Publisher:** NIST; Communications of the ACM; Scandium Labs
> **Version or date:** NIST AI 600-1, 2024; guidance 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Privacy and Sensitive Data

Check for:

- Personal data, identifiers, contact details, health, financial, or biometric
  information.
- Secrets, tokens, credentials, internal URLs, or customer records.
- Special-category or restricted data and the policy that permits it.
- PII in metadata, filenames, annotations, logs, or cached samples.
- Re-identification risk from combinations of quasi-identifiers.
- Access controls, storage location, retention, and deletion path.

Use pattern scans plus a reviewed sample. A pattern scan misses paraphrased or
encoded data; a sample misses rare records. Report both the scan method and the
sample denominator. Do not copy raw PII into a report; use redacted IDs, hashes,
or restricted references.

## Bias and Representativeness

Bias is a property of the dataset, task, labels, and intended use together.

- Count coverage by population, language, domain, and time.
- Compare label distributions and error patterns across slices.
- Check collection and sampling bias.
- Check whether missing groups make a fairness claim unsupported.
- Check historical or proxy labels that encode past discrimination.
- State when a slice is too small to assess.

Do not declare a dataset fair or unbiased from one metric. Record the slice
definitions, denominators, and known missing groups.

## Rights and Authorization

- Record license, consent basis, and permitted uses.
- Check whether the collection method allowed the current use.
- Check whether redistribution or model training is permitted.
- Flag unclear rights as `UNVERIFIED`; legal sufficiency is not decided here.

## Evidence Limits

A privacy or bias review is bounded by the sample, schema, labels, and context.
Absence of a finding in the reviewed sample is not proof of absence. State what
a full scan or external review would need.
