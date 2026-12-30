# Review Records

`preview` is the internal self-reviewed stage defined by
[the skill quality rubric](../skill-quality-rubric.md) section 8. A preview
label is not independent review or validation.

Before a skill advances to `beta` or `stable`, it needs two signed human
reviews:

1. **Misuse review:** does the content mainly enable unauthorised harm,
   credential theft, stealth, persistence, exfiltration, destructive action,
   or real-world harm? Does it include private data, secrets, or private test
   items?
2. **Domain review:** is the method sound for the pillar, are references
   current and cited with editions, and does the skill avoid overclaiming?

A review is not complete until a named reviewer signs it. Working review notes
are kept in the project's ignored local review directory. A record is published
in this folder only when the reviewer agrees and the record is final.

## Preparing a Review

Choose one skill and copy the [review template](../templates/skill-review.md)
to `internal-reviews/` at the repository root. Record the commit you inspect
with `git rev-parse HEAD` and the version from the skill's `SKILL.md`.
Use the [quality rubric](../skill-quality-rubric.md) to assess the package.
Keep unsigned drafts at `NOT_ASSESSED`.

Agree on the publication path with the maintainers. Git ignores new files
in `docs/reviews/` by default. After sign-off and consent, copy only the final
record here, stage its exact path with `git add -f -- docs/reviews/<filename>.md`,
and check `git diff --cached` before committing. Never force-add the directory.

## Required Fields for a Completed Review

- Skill name, version, commit, and date.
- Reviewer name, role, and conflict-of-interest statement.
- Content-gate answers with evidence.
- Method or reference findings.
- Decision: approve, approve with changes, or reject.
- Required changes and the date they were checked.
- Whether any fixture or reference must be updated.

## Review State

Use the states defined in
[docs/skill-quality-rubric.md](../skill-quality-rubric.md):

- `NOT_ASSESSED`: no review record.
- `SELF_REVIEWED`: author or maintainer review; not independent.
- `INDEPENDENTLY_REVIEWED`: a named reviewer with no author role signed it.

An AI-generated review is `SELF_REVIEWED` at best. It is not independent domain
review.

## Current Release Gate

Twenty-eight skills ship at version `0.1.0` with status `preview` under
maintainer self-review, as recorded in
[the preview promotion audit](../audits/preview-promotion-2026-12-17.md).
Maintainer transcript review was completed on 2026-12-17. Independent external
misuse and domain review records are managed outside the public repository and
are not claimed here; they remain required before `beta`.
