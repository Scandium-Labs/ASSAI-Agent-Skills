# Provenance and Integrity

> **Source:** ASSAI Agent Skills reference, informed by SLSA, Sigstore, and NIST SSDF
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Purpose

Guide collection of provenance and integrity evidence for AI components. This
reference is defensive guidance, not a certification scheme.

## Component inventory

Create one row per component:

- identifier and type (base model, checkpoint, adapter, dataset, library,
  plugin, skill, container);
- source and publisher;
- version, tag, commit, or digest;
- declared hash and verification method;
- signature or attestation and verifier;
- license and terms status;
- mirror or proxy path;
- owner and approval record.

Mark missing fields `UNKNOWN`. Do not infer origin from naming.

## Model weights and checkpoints

Check:

- exact source repository or registry and publisher identity;
- revision or commit plus file hash;
- signature, attestation, or publisher checksum where available;
- conversion, quantisation, or merge steps and their records;
- base model lineage for adapters and fine-tunes;
- access controls over internal model stores.

A downloaded file with a familiar name is not provenance. Record whether the
hash was verified against an independent source.

## Datasets

Check:

- version or immutable ID, content hash, and split identifiers;
- source register and transformations;
- download path and mirror;
- retention and access controls.

This skill records provenance and integrity only. Content quality, rights
analysis, and leakage review route to `dataset-quality-audit`.

## Adapters and fine-tunes

Check:

- base model identity and hash;
- adapter weights hash and format;
- training data version and training run reference;
- publisher and signature where available;
- whether the adapter can be loaded with unexpected code or scripts.

Do not load untrusted adapter code during review.

## Hashes, signatures, and verification

Check:

- what hash algorithm is used and whether it covers the exact artifact;
- whether signatures are verified against expected publisher identity and trust
  roots;
- whether verification is automated in intake or release;
- whether unsigned or unverified artifacts are quarantined;
- whether verification records include time, verifier, and result.

A matching hash shows the bytes match a reference. It does not prove the
publisher is trustworthy or the content is benign.

## Mirrors and registries

Check:

- who controls the mirror and how sync occurs;
- TLS and authentication configuration;
- write access and artifact promotion rules;
- whether clients can fall back to untrusted upstreams;
- divergence between mirror metadata and upstream records;
- credential scope for pulling or pushing artifacts.

Record trust assumptions and substitution paths.
