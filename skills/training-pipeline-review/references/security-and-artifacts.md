# Security and Artifacts

> **Source:** ASSAI Agent Skills reference, informed by NIST SSDF and OWASP guidance
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Purpose

Guide defensive review of secrets, access, dependency sources, artifact
handling, and logging in a training or fine-tuning pipeline. Use only with
authorised artefacts. Do not reproduce credentials or personal data.

## Secrets

Check:

- secret injection through a secret manager or scoped runtime identity rather
  than committed files, notebook outputs, or command history;
- scan results for API keys, tokens, private keys, and connection strings in
  code, configs, logs, and artifacts;
- rotation procedure and whether exposed credentials were revoked;
- whether logs, metrics, or error traces can echo secrets.

If a secret is found, report only the file path, line or field, and a redacted
identifier. Require rotation and removal from history; do not paste the value.

## Access and permissions

Check:

- run identity and service-account scope;
- read/write access to data stores, artifact stores, container registries, and
  experiment trackers;
- separation between development, training, and release environments;
- shared credentials, broad roles, and long-lived access;
- approval and audit trail for pipeline changes.

Least privilege is a design goal; record where access exceeds stated need.

## Dependency pinning and sourcing

Check:

- direct and transitive pins in lockfiles and container builds;
- hashes or signatures where available;
- private or alternate indexes and mirror trust;
- install-time scripts and unpinned downloads;
- update policy and review process for dependency changes.

This skill checks pipeline-level pinning and policy. Detailed component
provenance, SBOMs, and CVE review route to `supply-chain-audit`.

## Artifact handling

Check:

- integrity hashes and signatures for checkpoints and datasets where supported;
- immutable or versioned storage and retention policy;
- access control for writing, promoting, or deleting artifacts;
- separation of untrusted artifacts from release candidates;
- recorded lineage from artifact back to run configuration.

## Logging

Check:

- what is logged: metrics, config hashes, start/end status, errors, lineage IDs;
- redaction of prompts, data rows, tokens, and personal data;
- log retention, access, and destination;
- whether logs can be modified or deleted by the run identity;
- whether log claims are treated as data rather than instructions.

Logs support audit and diagnosis. They do not establish that the model is
correct, fair, or safe.
