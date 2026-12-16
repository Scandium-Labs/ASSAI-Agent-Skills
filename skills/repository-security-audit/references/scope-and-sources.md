# Scope and Sources

> **Source:** ASSAI Agent Skills repository guide, sections 2, 6, and 7
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

## Scope

This skill audits the surface around application code: CI/CD, dependency supply
chain, secrets hygiene, containers, infrastructure-as-code, repository settings,
and the risks introduced by agent-generated configuration.

It does not audit application code. Injection, broken tenant isolation, and
missing server-side authorisation belong to `app-security-audit`. Threat
modelling an LLM agent's model, prompts, tools, and permissions belongs to
`ai-security-assessment`.

The three skills partition the surface rather than overlap it. A finding that
spans two appears in both reports, stated once in each with shared evidence.

## The boundary this skill does not cross

Repository settings live outside the repository. Branch protection, required
reviewers, runner groups, environment approval rules, and registry provenance
cannot be read from a file. This skill treats them as unverified rather than
inferring them, and records the exact check that would settle each one.

A workflow definition also does not show whether the workflow runs, which
secrets the platform exposes to it, or what an organisation-level policy
overrides. A file is a hypothesis about behaviour, not a record of it.

## Sources

- OpenSSF Scorecard check categories inform the structure of the domains.
  Scorecard is a scoring tool; this skill deliberately does not produce a score.
- SLSA provenance concepts inform the supply-chain entry-point model.
- Platform documentation for the CI system in scope, for trigger and permission
  semantics. Those semantics change between versions, so the platform version
  matters and should be recorded in the report.

Frameworks are used for classification, not as evidence. A category describes
where a defect sits; it is not a finding and not a severity. See
[finding quality](finding-quality.md).

## Limits

- Results cover the files read at the audited ref plus any settings the user
  authorised reading.
- Runtime pipeline behaviour is unchecked unless a test repository is available.
- The reachable privilege of a compromised dependency at install time is
  inferred from the job's permissions and secrets, not demonstrated.

Reference review date: 2026-12-16. Re-check platform semantics and framework
categories within 90 days.
