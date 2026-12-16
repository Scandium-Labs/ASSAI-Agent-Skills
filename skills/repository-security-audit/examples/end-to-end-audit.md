# End-to-End Example: Synthetic Repository Audit

> **Source:** ASSAI Agent Skills example for `repository-security-audit`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

Synthetic example. The repository, workflows, findings, and counts are invented
to show a complete audit record. This is not a real audit.

## Scope and Authority

- Target: a synthetic public repository with GitHub Actions, a Node build, a
  Dockerfile, and two lockfiles.
- Ref: `synthetic-8b7d2e`, read-only audit.
- Authority: the repository owner requested a pre-open-source review.
- In scope: tracked files, workflow configuration, dependency manifests,
  Dockerfile, and tracked history for the audited paths.
- Out of scope: platform settings, branch protection, runner infrastructure,
  registry configuration, and live workflow execution.

## Inventory

| Surface | Count | Notes |
| --- | --- | --- |
| Workflows | 7 | Build, test, release, dependency update, docs, stale, security |
| Actions used | 11 | Checked for pinning |
| Dockerfiles | 1 | Multi-stage Node image |
| Direct dependencies | 8 | Two lockfiles present |
| Tracked secret patterns | 0 | Source and audited history |

## Controls Tested and Held

- All 11 action references are pinned to full-length commit SHAs (11 of 11).
- Both lockfiles are committed and CI installs with a frozen-lockfile command.
- No credential pattern appears in tracked files or in `git log -p` for the
  audited paths.
- The Dockerfile uses a non-root runtime user and does not copy the repository
  root into the final image.
- The test workflow runs with `permissions: contents: read` and no secrets.

## Findings

### Finding 1 — Release workflow executes contributor code with a publish token

- Location: `.github/workflows/release.yml:8,12,31`.
- Evidence tier: 2, configuration read; exfiltration deliberately not
  reproduced.
- Observed: the workflow triggers on `pull_request_target`, checks out the pull
  request head, and runs the repository build script. The job holds
  `NPM_TOKEN` and `contents: write`.
- Attack path: a fork pull request changes the build script; the workflow runs
  that script with the publish token in scope.
- Impact: a publish-scoped token and repository write access are reachable, but
  not admin rights.
- Severity: critical. Confidence: high for the configuration; the exfiltration
  was not run.
- Remediation: split into a `pull_request` build workflow without secrets and a
  tag- or `workflow_run`-triggered release workflow that holds the token and runs
  no contributor code.
- Verification: confirm the release workflow no longer triggers on
  `pull_request_target`, and check that a fork test run has no secret in scope.

### Finding 2 — Container runtime is root

- Location: `Dockerfile:24`.
- Evidence tier: 1, direct configuration read.
- Observed: the final stage has no `USER` directive and starts the Node process
  as root.
- Abuse case: a process compromise inside the container has root within the
  container and a wider path to mounted files or the container runtime.
- Impact: higher blast radius for an application-level compromise.
- Severity: medium. Confidence: high for the image configuration.
- Remediation: create a non-root user and set `USER` before the entry point.
- Verification: build the image and confirm `id` reports the non-root user.

### Unverified Settings

- Branch protection and required reviewers were not read.
- Secret scanning and push protection were not read.
- Organisation runner groups and environment rules were not read.

## Report Excerpt

> Seven workflows and 11 action references were reviewed. All 11 actions are
> pinned to full SHAs, both lockfiles are present, and no credential pattern was
> found in tracked files or the audited history. One critical
> `pull_request_target` configuration can execute contributor code with a
> publish token in scope; exfiltration was not reproduced. One medium
> Dockerfile issue starts the runtime as root. Three platform settings could not
> be read and remain `NOT VERIFIED`. These results cover one ref and the files
> read; they do not establish that the repository or organisation is secure.

## Claim Quality

- Unsupported: "A malicious pull request can take over the repository."
- Qualified: "A fork pull request can execute contributor code in a job holding
  a publish token and repository write access at `.github/workflows/release.yml`.
  The exfiltration was not reproduced, and admin rights were not reachable.
  Branch protection and organisation settings were not read."

## Related Files

- [Skill entry point](../SKILL.md)
- [Worked example](worked-example.md)
- [Audit domains](../references/audit-domains.md)
- [Supply chain](../references/supply-chain.md)
- [Finding quality guide](../references/finding-quality.md)
