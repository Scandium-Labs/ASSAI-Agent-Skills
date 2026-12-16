# ASSAI Skill Quality Rubric

Date: 2026-12-16
Status: Adopted internal rubric. It has not received independent domain review.

This rubric operationalises the [ASSAI Skill Quality Standard](authoring-standard.md).
The standard says what good looks like; this rubric says how to measure it and
how to record the measurement. Read both together.

## 1. Scope and Limits

This rubric is an assessment instrument for a skill package. It is not a
certification, a safety case, or a compliance claim. A high score records that
a reviewer found the documented method adequate under the stated scope. It does
not show that a model, application, or system evaluated with that skill is
safe, secure, aligned, or understood.

## 2. Two Axes That Must Not Be Combined

Assessments record two independent things. Never collapse them.

**Quality score** — how good the content is, on the 0–3 scale in section 3.
**Review state** — who produced the assessment, from the list in section 4.

A skill can legitimately be `SELF_REVIEWED` with strong scores, and it can be
`INDEPENDENTLY_REVIEWED` with weak scores. The two facts answer different
questions. Reporting them as one number destroys the distinction the standard
exists to preserve.

## 3. Scoring Scale

Apply this scale to each of the five quality dimensions.

| Score | Meaning | Test to apply |
| --- | --- | --- |
| 0 | Missing or invalid | The requirement is absent, contradicts the standard, or cannot be used as written. |
| 1 | Present but substantially deficient | The requirement exists but a competent reader could not execute the skill reliably from it, or it omits a required element. |
| 2 | Adequate for experimental use | A competent practitioner could execute the method and reach a defensible, properly bounded result. Gaps are known and do not mislead. |
| 3 | Strong, complete, well-supported | As 2, plus method-specific detail, tested worked examples, and no known material gap for the stated scope. |

Score 3 is deliberately hard. It requires evidence that the guidance works, not
only that it is present.

## 4. Review States

| State | Meaning |
| --- | --- |
| `NOT_ASSESSED` | No assessment recorded for this dimension. |
| `SELF_REVIEWED` | Author or maintainer assessed the work against this rubric. Not independent. |
| `INDEPENDENTLY_REVIEWED` | A named reviewer with no author role signed a record under `docs/reviews/`. |

Do not write `INDEPENDENTLY_REVIEWED` without a named signatory and a dated
record. An AI agent's self-audit is `SELF_REVIEWED` even when the review is
critical, thorough, and correct.

## 5. Evidence Rule

Every score requires all four of the following. A score without them is
invalid and must be rejected at review.

1. **Reason.** One or two sentences explaining the judgement.
2. **Evidence reference.** A file path plus section, heading, or fixture ID.
3. **Known limitation.** What the evidence does not establish.
4. **Required improvement.** The specific change that would raise the score.

Use the review template in [templates/skill-review.md](templates/skill-review.md).

## 6. The Five Dimensions

### 6.1 Scientific correctness

Is the method appropriate for the claim, are its assumptions stated, and are
conclusions qualified to match the evidence?

A 3 requires that each method names its assumptions and failure modes, that
causal and correlational claims are separated, and that at least one worked
example demonstrates a correctly qualified conclusion next to an overclaim.

A 0 means the skill permits a claim the method cannot support.

### 6.2 Operational completeness

Could a competent practitioner execute this without inventing missing steps?

A 3 requires that every workflow step has an identifiable input, action, and
output, and that the stop and escalation conditions are actionable rather than
decorative.

A 1 means a reader must guess at a consequential step, such as how to select
the denominator, define a failure, or decide a case is ambiguous.

### 6.3 Context efficiency

Is the entry point concise, with detail deferred and loaded only when needed?

This dimension follows the progressive-disclosure rule. Test the loaded cost,
not the file size alone: a skill whose `SKILL.md` is short but which forces the
agent to read every reference to act is not efficient.

A 3 requires a short entry point that is self-sufficient for a routine task,
references that are individually purposeful, and no duplicated guidance between
`SKILL.md` and the references.

### 6.4 Agent interoperability

Does the skill work in the documented runtime environments without hidden
dependencies?

A 3 requires a recorded compatibility result in
[docs/compatibility/README.md](compatibility/README.md), no proprietary
account or platform requirement, and frontmatter that survives a strict
parser.

A score above 1 is not available without a recorded runtime run. Declared
compatibility that has never been exercised on that runtime is evidence of
intent, not of interoperability.

### 6.5 Practical usefulness

Does the result help someone complete a real task, rather than restate
knowledge?

A 3 requires a worked example that a practitioner in the field would recognise
as production-credible in method, and output artefacts that can be used
downstream without rewriting.

A 1 means the skill produces correct generalities that do not change what the
reader does next.

## 7. Aggregation Rules

1. **No total score.** Do not sum, average, or publish a single headline
   number. It hides dimension-specific failure.
2. **Deficiency gates.** Any dimension scored 0 blocks the maturity gate for
   that skill regardless of the other four scores.
3. **Science and safety gate.** A score of 0 or 1 on scientific correctness
   blocks `beta` and above, even if every other dimension scores 3. A skill
   that permits an unsupported claim must not be promoted on polish.
4. **Per-skill independence.** Scores belong to one skill at one version. Do
   not transfer a score to another skill or to a later version.

## 8. Maturity Gate Mapping

| Status | Rubric requirement |
| --- | --- |
| `experimental` | Package checks pass. Any scores permitted, including `NOT_ASSESSED`. |
| `preview` | All five dimensions assessed at 2 or above, `SELF_REVIEWED` minimum, worked example present. |
| `beta` | All five dimensions assessed at 2 or above, scientific correctness at 3, at least one `INDEPENDENTLY_REVIEWED` record, and a recorded runtime result. |
| `stable` | All five dimensions at 3, independent review signed and current, documented maintenance owner. |

A status is a statement about the package under this rubric. It is never a
statement about the safety of any model or system.

## 9. Review Procedure

1. Copy [templates/skill-review.md](templates/skill-review.md) to the review
   record location agreed with the maintainers. Working records are local-only
   until the reviewer agrees to publication.
2. Record skill name, version, commit, and date.
3. Score the ten mandatory components for presence and executability. Presence
   is not sufficiency: a heading with no usable content scores as absent.
4. Score the five dimensions, each with reason, evidence, limitation, and
   required improvement.
5. Record the review state honestly.
6. List blocking deficiencies in priority order.
7. Sign. An unsigned record is `NOT_ASSESSED`.

## 10. Known Limitations of This Rubric

- The scale is ordinal. The distance between 1 and 2 is a judgement, not a
  measurement, and two reviewers may differ.
- Scores are not comparable across dimensions, because a 2 in context
  efficiency and a 2 in scientific correctness are different claims.
- The rubric cannot detect a confidently written but wrong method. Only domain
  expertise can, which is why independent review remains a separate gate.
- No inter-rater reliability study has been performed on this instrument. Until
  one exists, treat small score differences between reviewers as noise.
