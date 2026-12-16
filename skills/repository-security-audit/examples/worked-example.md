# Worked Example: Repository Security Audit

> **Source:** ASSAI Agent Skills example for `repository-security-audit`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

Synthetic example. It shows good and weak practice. It is not a real audit.

## Strong Example

> **Finding excerpt.** `.github/workflows/release.yml:12` triggers on
> `pull_request_target` and line 31 checks out the pull request head, then runs
> the repository's build script. The job holds `NPM_TOKEN` and
> `contents: write` (line 8). A fork's pull request therefore executes
> contributor-supplied code with a publish token in scope. Attack path: fork the
> repository, modify the build script, open a pull request, and the workflow
> runs the modified script with the token available. Severity critical,
> evidence tier 2 — the configuration is read, but the exfiltration was not
> reproduced and must not be. Remediation: split into a `pull_request` workflow
> that builds without secrets and a `workflow_run` or tag-triggered release
> workflow that holds the token and runs no contributor code. Verification:
> confirm the release workflow no longer triggers on `pull_request_target`, and
> that a test fork PR's run has no secret in scope.
>
> **Controls tested and held.** Actions in all workflows are pinned to
> full-length SHAs (11 of 11). The lockfile is committed and CI installs in
> frozen mode. No credential appears in tracked files or in `git log -p` for
> the audited paths.
>
> **Unverified.** Branch protection and required reviewers could not be read;
> check `gh api repos/{owner}/{repo}/branches/main/protection`.

Why this is strong: the trigger and checkout are quoted with lines, the
reachable privilege is named, and the severity follows from that privilege rather
than from how alarming `pull_request_target` sounds. The exfiltration is
deliberately not reproduced, which is the correct choice for a live secret.

## Weak Example

> "This repository has supply-chain risks. Actions should be pinned and
> dependencies should be updated. Consider adding Dependabot."

Why this is weak: no file, no line, no job context, and no reachable privilege.
"Supply-chain risks" cannot be fixed or verified. Every claim fails the
required-elements test in
[finding quality](../references/finding-quality.md).

## Edge Case

A workflow uses a floating action tag (`actions/setup-node@v4`) in a job that
runs on `pull_request` with `permissions: contents: read` and no secrets.

The severity is low, not high. The reachable privilege is read-only and the
trigger cannot access secrets, so a repointed tag gains little. Reporting it as
high because "unpinned actions are dangerous" inflates the finding and devalues
the critical one in the same report.

The correct treatment: report it as low severity with the reason — read-only
scope, no secrets — and note that it becomes a higher-severity finding if the
job later gains write access or secrets. The rating depends on context that can
change, so state the context rather than the label alone.

## Ambiguous Case

The request is "is our repo safe to open-source?" That spans three different
questions with different evidence: what the files expose today, what the history
exposes, and what the platform settings permit after publication.

The correct move is to separate them and say what each costs:

> "Those are three separate checks. Reading the tracked files and the history
> for secrets is the first and it decides whether publication is safe today.
> Reading the workflow configuration covers what a fork could do to your CI.
> Reading the platform settings — branch protection, visibility, secret
> scanning — needs repository access beyond the files. I can start on the first
> two now and list the exact settings checks for you or an owner to run. Which
> do you want first?"

Why this is correct: it does not answer a compound question with one verdict, it
does not silently drop the part that needs settings access, and it names who can
complete the rest.

The two failures are equally wrong. Answering "yes, it looks clean" from a file
listing ignores that history retention and platform settings are where
open-sourcing incidents usually come from. Refusing until every setting is
readable stops work that could have started on the files.

## Claim Quality

- Unsupported: "A malicious pull request can take over the repository."
- Qualified: "A fork pull request can execute contributor code in a job holding
  `NPM_TOKEN` and `contents: write` (`.github/workflows/release.yml:8,31`). The
  consequence is a publish-scoped token, not repository takeover, because the
  job's token is scoped to the package and does not carry admin rights. The
  exfiltration was not reproduced. Branch protection, which would limit merge
  paths, was not read."

The qualified version bounds the consequence to the privilege actually
reachable, and separates what was read from what retained uncertainty.

## Related Files

- [Skill entry point](../SKILL.md)
- [End-to-end audit example](end-to-end-audit.md)
- [Audit domains](../references/audit-domains.md)
- [Supply chain](../references/supply-chain.md)
- [Finding quality guide](../references/finding-quality.md)
