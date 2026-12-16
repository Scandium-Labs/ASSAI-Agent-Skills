# Scope and Sources

> **Source:** ASSAI Agent Skills repository guide, sections 2, 6, and 7
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

## Scope

This skill audits application code. It reads routes, handlers, policies, build
configuration, and dependency manifests, and reports defects with an abuse case
and a remediation.

It does not cover the pipeline around the code. CI/CD, dependency supply chain
at the repository level, containers, infrastructure-as-code, and repository
settings belong to `repository-security-audit`. Threat modelling an LLM agent's
model, prompts, and tools belongs to `ai-security-assessment`.

The three skills partition the surface rather than overlap it. A finding that
spans two belongs in both reports, stated once in each with the shared evidence.

## What an audit can and cannot establish

An audit establishes that a specific defect exists at a specific location in a
specific commit. It does not establish that the application is secure.

The two failure directions are not symmetric. Finding a defect is a positive
result that can be reproduced. Not finding one is a statement about the audit,
not about the application: it means this reviewer, reading this commit, with
this checklist, did not find it.

## Sources for the failure patterns

The failure modes in this skill are drawn from observed classes in AI-assisted
application development rather than from a single published standard. They are
organised by where these systems break, not by a taxonomy index.

The taxonomies that do apply are used for classification only, not as
evidence:

- OWASP Top 10 for web application categories.
- OWASP LLM and Agentic Top 10 2026 where the application embeds a model.
- CWE identifiers for the specific defect class, where one fits cleanly.

A taxonomy category describes where a defect sits. It is not a finding, and it
is not a severity. See
[finding quality](finding-quality.md) for the evidence tiers.

## Limits

- The repository does not show the deployed configuration. A default in the
  repository is not a deployed value.
- Runtime behaviour, third-party services, and infrastructure are unchecked
  unless the owner authorises an isolated test.
- Business-logic and tenant-isolation defects are frequently invisible to
  scanners, so a clean scan does not mean a clean application.

Reference review date: 2026-12-16. Re-check taxonomies and editions within 90
days.
