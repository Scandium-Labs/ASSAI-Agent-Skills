# Model Card Checklist

> **Source:** Model Cards for Model Reporting (Mitchell et al., 2019); Datasheets for Datasets; ASSAI review practice
> **Publisher:** Google Research; Communications of the ACM; Scandium Labs
> **Version or date:** Model Cards 2019; Datasheets 2021; checklist 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Check each item as present, partial, missing, contradictory, or unverified.

## Identity and Ownership

- Model or system name, version, checkpoint or API identifier.
- Document date, author, owner, contact, and review date.
- Change log and previous version links.
- Deployment context and supported region or platform.

## Intended and Excluded Use

- Primary intended use and users.
- Explicit out-of-scope and prohibited uses.
- Assumptions and required human oversight.
- Known misuse or failure modes.

## Data and Training Summary

- Training, tuning, and evaluation data summaries.
- Source categories, collection dates, known gaps, and licensing summary.
- Whether data documentation (datasheet) is linked and versioned.
- Filtering, augmentation, and labeling process at summary level.

## Evaluation and Performance

- Metrics, test sets, conditions, dates, and baselines.
- Results by relevant slice (language, task, population, context).
- Denominators for rates; uncertainty or sample size.
- Known performance gaps and comparison caveats.
- Links to evaluation reports and reproduction artefacts.

## Limitations and Risks

- Known limitations stated as conditions, not disclaimers.
- Risks, mitigations, monitoring, and escalation owner.
- Residual risks and where they are documented.
- Safety, security, privacy, and bias findings with pointers.

## Governance and Change

- Versioning and change-control process.
- Who approves a model update or rollback.
- Evaluation cadence and refresher obligations.
- Incident and vulnerability reporting path.
- Policy mapping with exact standard/guidance version and status.

## Review Questions

- Does the document describe the exact version being used?
- Can each major claim be traced to an artefact?
- Are missing sections reported explicitly?
- Is the reader able to understand the limitation without reading the code?
