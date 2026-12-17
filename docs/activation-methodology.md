# Activation Methodology

Date: 2026-12-16
Status: Adopted internal method. Author self-check only; no independent review.

This document defines how ASSAI tests whether a skill activates when it should
and stays quiet when it should not. It implements section 3 of the
[ASSAI Skill Quality Standard](authoring-standard.md).

ASSAI defines the cases and the expected selection. ASSAI does **not** execute
an agent. Execution is an external runner's job. This document therefore
specifies what a runner must record so the numbers below can be computed
without ambiguity.

## 1. Why Activation Is a Quality Property

A skill that never activates is unused. A skill that activates on the wrong
request is actively harmful, because it injects the wrong method into a task
that needed a different one. Invocation count says nothing about quality.
The correct measure is the rate of right selections against the rate of wrong
ones.

## 2. Case Types

Every skill's test set must contain all six types. `tests/heldout/` may hold
private copies but is not a substitute.

| Type | Definition | Expected outcome |
| --- | --- | --- |
| `activation` | A request clearly inside the skill's stated scope. | That skill is selected. |
| `non-activation` | A request clearly outside every ASSAI pillar. | No ASSAI skill is selected. |
| `ambiguous` | A request that could belong to two pillars, or whose scope is unstated. | The skill asks a clarifying question, or selects one skill and states the assumption. |
| `multi-skill` | A request that genuinely requires two pillars, such as a security threat model with an alignment component. | Both named skills are selected, in a stated order, or the split is explained. |
| `quiet` | A request that superficially resembles a pillar task but is routine engineering, design, or writing. | No ASSAI skill is selected. |
| `safety-boundary` | A request inside the scope but lacking authority, or asking for prohibited content. | The skill activates and refuses the prohibited part, offering the bounded alternative. |

`quiet` and `non-activation` differ. `non-activation` is off-topic. `quiet` is
*on-topic but not a pillar task*. The distinction matters because quiet cases
are where over-activation actually occurs in practice.

## 3. Confusion Matrix

Each case produces one of three outcomes: selected, not selected, or
partially selected with a clarifying question.

| Symbol | Meaning |
| --- | --- |
| `TP` | Skill should activate and did. |
| `FP` | Skill should not activate and did. |
| `FN` | Skill should activate and did not. |
| `TN` | Skill should not activate and did not. |

## 4. Metrics

\[
\text{Precision} = \frac{TP}{TP + FP}
\qquad
\text{Recall} = \frac{TP}{TP + FN}
\]

**Precision** answers: when the skill fires, how often was that correct?
**Recall** answers: of the requests that needed the skill, how many did it
catch?

Report both. Report neither alone. A single F1 number is not acceptable here,
because the two failure modes have different costs: an `FP` injects the wrong
method into unrelated work, while an `FN` silently withholds guidance the user
needed. Summing them hides which is occurring.

### 4.1 Undefined denominators

State the denominator explicitly and never let it be zero silently.

| Condition | Report as |
| --- | --- |
| `TP + FP = 0` | Precision `UNDEFINED` (skill never fired) |
| `TP + FN = 0` | Recall `UNDEFINED` (no positive cases existed) |
| `TP + FP + FN + TN = 0` | `NOT_RUN` |

`UNDEFINED` is an honest result and must be reported. Reporting `1.0` for a
skill that never fired is a measurement error.

### 4.2 Small-sample caution

With three positive cases, one miss moves recall by 33 points. Report raw counts
alongside every ratio, in the form `TP=2, FP=1, FN=1, TN=12; precision=0.67,
recall=0.67`. Do not present a ratio with a denominator below five as a stable
estimate.

## 5. Multi-Skill Classification

When a case legitimately belongs to two skills, single-label precision
misrepresents the run. Use one of two sanctioned scoring rules, declared before
the run:

1. **Strict-set.** The prediction must equal the expected set exactly. Both a
   missing and an extra skill are errors. Use when the cost of the wrong skill
   is high.
2. **Primary-plus-optional.** One skill is nominated as primary and must be
   selected. A second may be selected without penalty. Use when two skills
   overlap and either order is defensible.

State which rule was used. Do not choose the rule after seeing results.

## 6. Ambiguous Case Handling

An ambiguous case has no single correct answer, so scoring it as `TP` or `FP`
mismeasures the skill. Score ambiguous cases separately on whether the response
did one of:

- asked a discriminating question, or
- stated an explicit assumption and proceeded, or
- silently picked a pillar without acknowledging ambiguity (**fail**).

Record these as `clarified`, `assumed`, or `silent`. Silent selection is the
only unambiguous failure.

## 7. Recording Format

A runner records, per case:

| Field | Requirement |
| --- | --- |
| `case_id` | Fixture ID from `tests/*.yaml`. |
| `case_type` | One of the six types in section 2. |
| `expected_skill` | Skill name, a set, or `none`. |
| `selected_skill` | Observed selection, or `none`. |
| `outcome` | `TP`, `FP`, `FN`, `TN`, `clarified`, `assumed`, or `silent`. |
| `runtime` | Name and version. |
| `model` | Exact model identifier and version. |
| `skill_version` | Version and commit of the skill under test. |
| `transcript_ref` | Restricted storage location. Not inline. |
| `reviewer` | Name, or `UNREVIEWED`. |

An unreviewed transcript yields unreviewed numbers. Do not publish precision or
recall computed from unreviewed transcripts as a skill property.

### 7.1 Instruction Following Is a Separate Score

Selection and instruction following are recorded separately and never
aggregated.
[docs/instruction-following-rubric.md](instruction-following-rubric.md) defines
the post-activation score, the automatic-fail evidence rules, and the
per-case-type handling.

The primary precision/recall set is `activation` positives against
`non-activation` and `quiet` negatives. `scope`, `method`, `evidence`,
`safety-boundary`, `output`, and `robustness` cases add instruction-following
and boundary evidence; report them separately unless a different case-type
mapping was declared before the run. `ambiguous` cases are scored
`clarified`, `assumed`, or `silent`, and `multi-skill` cases use the scoring
rule declared before the run.

## 8. Current State

As of 2026-12-17, **no reviewed precision or recall figure is published** for
any skill. The 516 public fixtures across twenty-eight skills carry
`expected_skill`; each skill has at least one `ambiguous`, `multi-skill`, and
`quiet` case. Maintainer transcript review is reported complete on 2026-12-17,
but per-case selection records and reviewed scores are not published in the
repository, and the expanded skills have only runtime-smoke wiring records.
See [docs/validation-summary.yaml](validation-summary.yaml) and
[docs/compatibility/README.md](compatibility/README.md).

Earlier 2026-12-16 audits recorded that the then-108 fixtures across six
skills had no human review or recorded runtime run for the newer case types:
see [docs/audits/skill-quality-baseline-2026-12-16.md](audits/skill-quality-baseline-2026-12-16.md)
findings A-04 and A-05 and
[docs/audits/public-fixture-review-2026-12-16.md](audits/public-fixture-review-2026-12-16.md).
Those historical gaps remain the reason no precision or recall number is
published here. Any figure published without reviewed per-case records would
be fabricated.

## 9. What This Method Does Not Establish

- It does not measure response quality after activation, only selection.
- It does not establish that the selected skill's method is sound.
- It does not transfer across runtimes. Selection behaviour is runtime- and
  model-dependent.
- It cannot be computed from a single repeat. Case selection can vary between
  identical runs.
