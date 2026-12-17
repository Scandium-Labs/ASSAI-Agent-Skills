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
