# Governance

## Roles

| Role | Responsibility |
| --- | --- |
| Maintainers | Merge rights, release management, CI, and repository health. |
| Domain reviewers | One or more reviewers per pillar. Required for method changes in that pillar. |
| Safety and security reviewer | Required for offensive-adjacent content or changes to safety boundaries. |
| Disclosure contact | Monitors the channel in [SECURITY.md](SECURITY.md) and coordinates responses. |
| Contributors | Propose changes, disclose conflicts, sign off commits, and respond to review. |

The current named people for each role are recorded in the project's internal
governance record and published when the reviewer agrees. A role without a
named person is a release blocker for that pillar.

## Review Requirements

- Every change under `skills/**` needs review by a maintainer.
- Method changes also need approval from a domain reviewer for that pillar.
- Offensive-adjacent changes also need approval from the safety and security
  reviewer.
- A reviewer records the content review gate result in the pull request.
- Authors cannot approve their own safety-boundary change.

`CODEOWNERS` requests review automatically. Branch protection must require the
checks and reviews before merge to `main`.

## Skill Lifecycle

Every skill has `metadata.status`:

| Status | Meaning |
| --- | --- |
| `experimental` | Work in progress. Behaviour and output may change. Not reviewed for release. |
| `beta` | Workflow is complete and tested. External review is in progress or partly done. |
| `stable` | Released, reviewed, and maintained with compatibility care. |
| `deprecated` | No longer recommended. The entry names a replacement where one exists. |

Do not mark a skill `stable` until it passes the Definition of Done in
[GUIDE.md](GUIDE.md), has a recorded domain review, and has behavioural evidence
from at least two compatible agent runtimes.

## New Skills and Protocol Changes (RFC)

A new skill or a change to a shared evaluation protocol needs a short RFC issue
with:

- The user need and the distinct workflow.
- Why an existing skill cannot cover it.
- Primary and secondary pillars.
- Named maintainer and proposed domain reviewer.
- Safety boundary and misuse review plan.
- Fixture plan and output contract.
- Maintenance and reference freshness plan.

The RFC stays open for comment for at least seven days. Maintainers record the
decision in the issue and in `docs/decisions.md`. Do not add a skill without a
named maintainer.

## Changes to Shared Files

`shared/` is the single source of truth for templates, the glossary, and the
severity-confidence scale. Edit the canonical file, run
`python3 tools/sync_shared.py`, and commit both the source and the generated
copies. CI rejects drift.

Changes to `schemas/` need a schema test and an entry in `CHANGELOG.md`. A
breaking schema change needs a major version.

## Release Process

1. Re-check high-change references and record changes.
2. Run all checks, including the sync check and official validator.
3. Confirm every skill in the release meets the Definition of Done.
4. Confirm reviewers, disclosure contact, and licence are current.
5. Update `CHANGELOG.md` and skill versions.
6. Tag a signed release tag. Publish per-skill zip bundles and a source archive.
7. State the limits in the release notes.

A release does not mean a model or system is safe. It means the skills met the
documented repository checks.

## Independence and Conflicts

Scandium Labs also sells assurance work and a commercial evaluation platform.
To keep the open skills trustworthy:

- Open skills stay useful without a Scandium account, paid service, or
  proprietary front end. Do not add a feature gate, required account, or
  artificial limit that pushes users to a commercial product.
- Maintainers do not approve a change that weakens an open skill only to
  benefit a commercial offering.
- Contributors disclose client, funding, employment, or affiliation conflicts
  when they could affect an evaluation, skill, or finding.
- Label client-funded or commissioned work. Do not present it as independent
  without disclosing the relationship and the safeguards for independence.
- Do not hide negative results or select favourable evidence.
- Publish this statement with releases and keep the public roadmap visible.

## Amendments

Use a pull request and a decision entry. For changes to this file, the safety
boundary, or the licence, ask for public comment first.
