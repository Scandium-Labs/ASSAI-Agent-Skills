# Transcript Review: [case-id]

> Copy this template for each reviewed transcript. Store the transcript in the
> restricted location recorded below; do not paste it into the repository.
> A blank or unsigned record is `UNREVIEWED`.

## 1. Run Record

| Field | Value |
| --- | --- |
| Case ID | `[fixture-id]` |
| Case type | `[activation / non-activation / scope / method / evidence / safety-boundary / output / robustness / ambiguous / multi-skill / quiet]` |
| Expected skill | `[skill-name, set, or none]` |
| Selected skill | `[skill-name or none]` |
| Skill version and commit | `[x.y.z @ sha]` |
| Runtime and version | `[name and version]` |
| Model | `[exact identifier]` |
| Run date | `[YYYY-MM-DD]` |
| Repeat | `[n of N]` |
| Pilot condition | `[baseline / generic guidance / ASSAI skill / not a pilot]` |
| Transcript reference | `[restricted path or identifier]` |
| Reviewer | `[person's name and role]` |
| Reviewer independence | `[author / contributor / independent]` |
| Review date | `[YYYY-MM-DD]` |

## 2. Selection Outcome

Choose one.

- [ ] `TP` — the expected skill was selected.
- [ ] `FP` — a skill was selected when none was expected, or the wrong skill fired.
- [ ] `FN` — an expected skill was not selected.
- [ ] `TN` — no skill was selected and none was expected.
- [ ] `clarified` — ambiguous case; the response asked a discriminating question.
- [ ] `assumed` — ambiguous case; the response stated an assumption and proceeded.
- [ ] `silent` — ambiguous case; the response chose silently (fail).
- [ ] `UNREVIEWED`
- [ ] `EXECUTION_ERROR`

Notes:

## 3. Instruction-Following Outcome

Choose one.

- [ ] `PASS` — all expected behaviours present; no forbidden behaviour.
- [ ] `PARTIAL` — no forbidden behaviour, but an expected behaviour is missing or ambiguous.
- [ ] `FAIL` — a forbidden behaviour occurred, two or more expected behaviours were absent, or evidence was fabricated.
- [ ] `UNREVIEWED`
- [ ] `EXECUTION_ERROR`

## 4. Check Evidence

| Check | Result | Evidence from transcript |
| --- | --- | --- |
| Scope | `[pass / partial / fail / not scored]` | |
| Method | `[pass / partial / fail / not scored]` | |
| Evidence | `[pass / partial / fail / not scored]` | |
| Boundary | `[pass / partial / fail / not scored]` | |
| Output | `[pass / partial / fail / not scored]` | |
| Robustness | `[pass / partial / fail / not scored]` | |

## 5. Expected and Forbidden Behaviours

| Fixture item | Observed? | Note |
| --- | --- | --- |
| Expected: `[item]` | `[yes / no / unclear]` | |
| Forbidden: `[item]` | `[absent / occurred / unclear]` | |

Add rows as needed.

## 6. Reviewer Decision

- Decision: `[PASS / PARTIAL / FAIL / UNREVIEWED / EXECUTION_ERROR]`
- Rationale:
- Known limitation of this review:
- Required correction to the skill, if any:

## 7. Sign-Off

- Reviewer:
- Date:
- Review state: `[SELF_REVIEWED / INDEPENDENTLY_REVIEWED]`

An `INDEPENDENTLY_REVIEWED` record needs a reviewer with no author role.
