# Supply Chain

> **Source:** ASSAI Agent Skills repository guide, sections 3.2 and 9.2;
> SLSA provenance concepts and OpenSSF Scorecard check categories for framing
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

Supply-chain risk is the exposure created by code you did not write but do
execute. It enters at four points: install time, build time, publish time, and
pull time. Each has a different control, and a control at one point does not
cover another.

## The four entry points

| Point | What executes | Primary control |
| --- | --- | --- |
| Install | Dependency install scripts, postinstall hooks | Lockfile plus review of hooks; sandboxed install in CI |
| Build | Build tooling, base image, build-time scripts | Pinned toolchain and image digest; no secrets in build |
| Publish | The artifact you publish, and its token | Scoped publish token; provenance attestation |
| Pull | What a consumer resolves when they install you | Published ranges, and a signed or attested release |

Most repository audits cover the first two and stop. The last two matter when the
repository publishes a package or image that others depend on.

## Dependency resolution

A lockfile is the difference between a reproducible build and a resolution that
can change without a commit. Check:

- A lockfile exists for every ecosystem present.
- It is committed, not generated only in CI.
- The lockfile is not ignored by `.gitignore`.
- CI installs from the lockfile (frozen or ci mode), not by re-resolving.

Without a committed lockfile, a version range in the manifest is a statement of
intent, not a pin. Say so plainly rather than reporting "unpinned dependencies"
as though pinning were possible without one.

## Install-time execution

Dependency installs run code. On npm this is postinstall; on Python it is
setup hooks; on other ecosystems it varies. This matters because a compromised
transitive dependency executes in your CI job with whatever permissions and
secrets that job holds.

Check:

- Which direct dependencies have install hooks.
- Whether CI installs with scripts enabled where it does not need them.
- Whether the install step runs in the same job that holds a publish token or
  write-scoped token. This is the combination that turns a dependency compromise
  into a supply-chain attack on your consumers.

## Pinning and verification

| Control | What it buys | Its limit |
| --- | --- | --- |
| Full-length SHA pin on a third-party action | The referenced commit cannot be repointed | Does not show the commit is safe, only that it is fixed |
| Digest-pinned container image | The image cannot be swapped under a tag | Does not show the image is clean |
| Manifest range plus lockfile | Reproducible resolution for this project | Does not constrain consumers |
| Provenance attestation (SLSA-style) | Evidence of how the artifact was built | Only meaningful if verified at pull time |
| Signed release | Artifact integrity | Does not attest builder identity unless paired with provenance |

Pinning is a boundary, not a guarantee. A pinned hostile commit is still hostile.
The value is that the content cannot change after you reviewed it.

## Hallucinated and typosquatted packages

Generated code occasionally references a package that does not exist, with a
plausible name. Attackers monitor for such names and register them. When a
dependency is unfamiliar:

- Confirm it exists and is the intended project.
- Check it is maintained and has a plausible history.
- Confirm the resolved version matches what the manifest intends.

If a reference cannot be resolved, report it as unverified rather than as
malicious. A nonexistent reference is a defect; a registered impostor is an
incident, and the two need different responses.

## Publish-time controls

For repositories that publish:

- The publish token is scoped to the single package or scope, not the account.
- The token is stored as a secret and available only to the release job.
- Publishing runs from CI on a tagged commit, not from a maintainer's machine.
- The publish step runs in a job that does not execute dependency install hooks
  with the publish token present, where the platform allows the split.

## What cannot be verified from the repository

- Whether the registry enforces provenance at pull time.
- Whether a consumer's resolution matches your tested version.
- Whether an upstream maintainer's account is secure.
- Whether a platform default elsewhere in the organisation overrides the
  repository's configuration.

Mark these unverified and name the check. Do not infer them from a file.

## Reporting supply-chain findings

A supply-chain finding needs the entry point it affects, because the remediation
differs by point. "Dependencies are risky" is not actionable. "Postinstall
scripts run in the release job, which holds the npm publish token
(`.github/workflows/release.yml:31`)" names the entry point, the path, and the
fix: split the publish step into a job without install hooks, or scope the token
to a separate workflow.
