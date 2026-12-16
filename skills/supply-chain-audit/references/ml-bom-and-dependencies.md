# ML-BOM and Dependencies

> **Source:** ASSAI Agent Skills reference, informed by CycloneDX, SPDX, and NIST SSDF
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Purpose

Guide review of SBOM/ML-BOM records, CVE and dependency exposure, plugins and
skills, and update/pin policy for AI components.

## SBOM and ML-BOM review

Check:

- format and version used, such as CycloneDX ML-BOM or SPDX;
- generation tool, command, scope, and date;
- coverage of models, datasets, adapters, libraries, containers, and services;
- versions, hashes, licenses, and dependency relationships;
- omission of sensitive paths, credentials, or personal data;
- whether the BOM matches the actually released artifacts.

A BOM is an inventory claim. Validate samples against the deployed package or
artifact list. Do not equate presence of a BOM with complete coverage.

## Libraries and dependency review

Check:

- direct and transitive dependency versions and pins;
- lockfile use and hash verification;
- package index and mirror configuration;
- install scripts and native build steps;
- known CVE reports, scan date, scope, and severity triage;
- false-negative limits for ML frameworks, CUDA libraries, and container bases;
- license compatibility questions flagged for legal review.

Report the scan date and scope. A clean scan is not evidence of absence of
vulnerabilities.

## Plugins and skills

Check:

- source repository, publisher, and review status;
- manifest, declared permissions, and tool access;
- scripts or code executed on install or load;
- version pinning and update mechanism;
- whether unverified plugins can write to data, credentials, or artifacts;
- registry or allow-list controls.

## Update and pin policy

Check:

- pinning by digest or exact version for models, datasets, containers, and
  dependencies;
- approval and review process for updates;
- re-verification of hashes and signatures after updates;
- deprecation and end-of-life handling;
- rollback plan and retention of prior artifacts;
- re-audit cadence and ownership.

## Cross-skill routing

- General application code and CI dependency findings: `repository-security-audit`.
- Dataset content, rights, and privacy: `dataset-quality-audit`.
- Poisoning or backdoor indicators: `poisoning-audit`.
- Model-card documentation: `model-documentation-review`.
- Legal license interpretation: qualified counsel, not this skill.
