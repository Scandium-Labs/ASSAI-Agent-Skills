# Finding Quality Guide

> **Source:** ASSAI Agent Skills repository guide, sections 6 and 9
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

Most weak repository audits fail at the writing stage rather than the reading
stage. The configuration was read correctly; the report asserts more than the
artefact supports. This guide defines what a finding must contain and how to
grade the evidence behind it.

## Required elements

Every finding needs all six. A finding missing any of them is a lead, not a
finding, and belongs under potential findings.

| Element | Test it must pass |
| --- | --- |
| Location | A real path and line range, or an explicitly read setting. Not "the CI config". |
| Evidence | The configuration excerpt, run log, or setting value. Copied, not paraphrased. |
| Attack path | Who needs what access, and the ordered steps from entry to effect. |
| Impact | The concrete consequence, including what privilege is reachable. |
| Remediation | Corrected configuration at the layer that caused it. |
| Verification | How someone else confirms the original problem and the fix. |

## Evidence tiers

State the tier, because severity and evidence strength are independent.

| Tier | Basis | Can support |
| --- | --- | --- |
| 1 | Reproduced path with a run log or recorded response. | Exploitability and severity. |
| 2 | Verified configuration read from the artefact. | Severity. Not exploitability in the deployed organisation. |
| 3 | Checklist gap or scanner output with no verification. | An investigation request. |
| 4 | Suspicion with no artefact. | Nothing. |

## Severity and confidence are separate

**Severity** is the consequence if the finding is real, judged by the privilege
reachable from the defect. It is not a function of how alarming the pattern
sounds.

**Confidence** comes from the tier: confirmed, likely, unverified.

| | Confirmed (tier 1) | Likely (tier 2) | Unverified (tier 3/4) |
| --- | --- | --- | --- |
| Critical impact | Critical | High | Investigation item |
| High impact | High | High | Investigation item |
| Medium impact | Medium | Medium | Investigation item |
| Low impact | Low | Low | Note |

The severity of a configuration defect depends on context that the pipeline map
establishes. An unpinned action in a read-only lint job and the same action in a
release job holding a publish token are not the same finding. Cite the job's
permissions rather than rating the pattern in isolation.

## What invalidates a finding

- **The workflow never runs.** A disabled or conditionally-skipped workflow is
  not a live risk. Confirm it is active before rating it.
- **The setting was inferred.** Branch protection, runner groups, and
  environment protection live outside the repository. Inferring them from a
  workflow file is not evidence.
- **The organisation overrides the repository.** A default can be superseded.
  Read the effective value or mark the finding unverified.
- **The secret is not reachable from the trigger.** A secret in a job that
  forks cannot trigger is not a fork-exfiltration finding.
- **The action reference is unresolvable.** Report it as unverified. Do not
  assume it is malicious.
- **The scanner output is the only basis.** A scanner line is a lead.
- **The remediation would not change the reachable privilege.** If the fix
  leaves the same token exposed, the diagnosis is wrong.

## Common framing errors

| Wrong | Why | Better |
| --- | --- | --- |
| "The workflow is vulnerable to injection." | Names no value and no sink. | "`${{ github.event.pull_request.title }}` is interpolated into a `run:` block (`ci.yml:22`), so a PR title executes as shell." |
| "Actions are unpinned." | No job context, no severity basis. | "`release.yml:31` uses `actions/checkout@v4` in a job holding `NPM_TOKEN` with `contents: write`." |
| "Permissions are too broad." | No comparison. | "The workflow grants `contents: write` at top level; the only job that writes is the release job, so three other jobs inherit write scope they do not use." |
| "Branch protection is missing." | Not readable from the repository. | "Branch protection could not be read; check `gh api repos/{owner}/{repo}/branches/main/protection`. Marked `NOT VERIFIED`." |

## Aggregation

Do not produce an overall security score. Report counts by severity and the
highest severity present, with the number of domains audited and the number of
settings that could not be read.

## Unverifiable settings

Repository audits routinely hit a class of finding that cannot be closed from the
repository: branch protection, required reviewers, runner groups, environment
approval, registry provenance. Do not inflate their severity to compensate for
the uncertainty, and do not drop them.

Record them with the exact command or console path that would settle the
question. An unverified settings item with a precise check is useful. The same
item with "review repository settings" is not.

## Residual risk after a fix

State which paths were re-checked, whether the fix changed the reachable
privilege or only the payload handling, and what remains untested.

A fix that pins one action while the job still holds a write-scoped token and a
publish secret is a partial mitigation. Say that, rather than recording the
repository as hardened.
