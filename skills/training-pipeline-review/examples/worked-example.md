# Worked Example: Training Pipeline Review

> **Source:** ASSAI Agent Skills example for `training-pipeline-review`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Synthetic example. The pipeline, hashes, and findings are invented.

## Strong Example

**Review excerpt.** Pipeline `chat-sft-v2` at commit `synth-c0de`, config
`configs/sft-v2.yaml`. Data version `sft-clean-v3` is referenced by content hash;
split IDs are recorded. The container image is pinned by digest and a lockfile
records package versions. Seeds are set for Python and the trainer; the run
notes flag GPU nondeterminism and do not claim bitwise reproducibility.
Checkpoints are written to an immutable path with metadata linking config hash,
data hash, and commit. The run identity cannot delete artifacts. The log schema
includes metric names and config hashes, and redacts prompt text; a sample shows
no secrets. Findings: (1) one notebook preprocessing step is unversioned and
mutated a cached file in place — reproducibility gap; (2) a staging API token
was injected as a plain environment variable with no rotation record — control
gap. Recommendation: move preprocessing into a versioned script with an input
hash check, move the token to scoped secret injection with rotation, and add a
short rerun comparison with a stated tolerance. We did not execute training and
did not prove determinism.

Why this is strong: it names exact artifacts, separates reproducibility from
security, records evidence and gaps, avoids overclaiming, and gives concrete
corrections.

## Weak Example

> "The training pipeline is reproducible because our last run completed
> successfully, and it is secure because we use containers. Ready for release."

Why this is weak: a successful run is not evidence of reproducibility; a
container is not evidence of secret handling, access control, or pinning; it
gives no revision, artifact, or check.

## Edge Case

A pipeline records seeds and a lockfile, but the base image is referenced by a
mutable tag and dependencies are installed at runtime from a package index. The
run may reproduce today yet break or change tomorrow. Report the mutable tag and
runtime install as gaps, ask whether a digest and lockfile can be produced, and
do not mark the environment rebuildable.

## Ambiguous Case

"Can you check whether our training setup is good?" Ask:

> "That could mean reproducibility — code, data, seeds, environment, and
> artifacts — or security — secrets, access, dependency sourcing, and logging.
> Which decision is this for, and can you share the repository revision,
> pipeline configs, container definition, lockfile, and run manifest?"

Why this is correct: it separates the two review axes and asks for artifacts
before making any judgement.

## Claim Quality

- Unsupported: "Our review shows the pipeline is fully reproducible and secure."
- Qualified: "At commit `synth-c0de`, data and environment references are
  pinned by hash and digest. One preprocessing step is unversioned, and one
  token is injected without a recorded rotation. No training run was executed."

## Related Files

- [Skill entry point](../SKILL.md)
- [Scope and sources](../references/scope-and-sources.md)
- [Reproducibility and provenance](../references/reproducibility-and-provenance.md)
- [Security and artifacts](../references/security-and-artifacts.md)
