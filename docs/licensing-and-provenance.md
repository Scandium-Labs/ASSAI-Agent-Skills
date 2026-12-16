# Licensing and Provenance Record

Date: 2026-12-16
Scope: The two security skills added in D-026 — `app-security-audit` and
`repository-security-audit`.

## What this records

These two skills were authored by the project maintainer before ASSAI existed as
a packaged library. They arrived with a different structure and were rebuilt
against the ASSAI Skill Quality Standard. This file records what changed, under
what licence the result ships, and what was deliberately not carried across.

It is a maintainer record. It is not legal advice and has not been reviewed by
counsel.

## Licence position

ASSAI is licensed under Apache-2.0 (`LICENSE` at the repository root). All six
skills ship under that repository licence. No skill carries its own licence
field.

The source material for these two skills was authored by the same copyright
holder as ASSAI. On that basis the maintainer relicensed the derived packages
under Apache-2.0 and did not carry the source repository's MIT notices across.
Recorded as decision D-027 in [decisions.md](decisions.md).

**This applies only because the author and the rights holder are the same
party.** A contribution from anyone else needs its own provenance record and
must not be relicensed by assumption. If a third-party contributor ever touches
these skills, this record must be revisited before their change ships.

## What was carried across

| Element | Treatment |
| --- | --- |
| The failure-mode categories | Carried, reorganised failure-first. The categories are the substance of both skills. |
| "Hidden UI is not authorization" | Carried verbatim into the isolation table. It is the clearest statement of the failure in either package. |
| The abuse-case structure | Carried and hardened: preconditions, ordered steps, and the observation that refutes as well as confirms. |
| Severity P0–P3 labels | Replaced. The skills use critical / high / medium / low, with an explicit severity-input table and a separation of severity from confidence. A P-label invites a risk-score reading the evidence does not support. |
| `PHASE 1`–`PHASE 14` headings | Not carried. They duplicate the workflow and collide with the validator's section requirements. Content survives; the ceremony does not. |
| `license: MIT` frontmatter | Replaced by the repository licence. No per-skill licence field. |
| The "one structured hour catches most of the category" claim | Removed. It was an empirical claim with no published study behind it. Replaced with a statement that the failure-first organisation is a working hypothesis for generating testable hypotheses. |
| The source repository's README files | Not imported. Replaced by the SKILL.md purpose and scope sections, which the validator checks. |

## What was verified before merge

- Both skills pass `tools/validate_skills.py --strict`.
- Both pass the official `skills-ref` validator.
- Both carry the full required section set, 18 fixtures, a worked example with
  strong, weak, ambiguous, edge, and claim-quality elements, and references with
  source metadata.
- Neither claims independent review, certification, or measured effectiveness.

Both are `0.1.0` `experimental` with no misuse review, no domain review, and no
reviewed runtime evidence.
