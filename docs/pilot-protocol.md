# Three-Condition Pilot Protocol

Date: 2026-12-16
Status: Design for the confirmatory study. **Stage 0 feasibility subset
completed on 2026-12-17** and is reported as `SELF_REVIEWED` exploratory
evidence in the [Stage 0 report](../evals/results/2026-12-17-feasibility-subset-self-review/report.md).
The confirmatory behavioural-effectiveness stage has not been run. This
protocol is an author document, not an independent review or a result.

The Stage 0 subset used 5 tasks x 3 conditions x 1 repeat in OpenCode v2.4.5
with `freepi/deepseek-v4.1-flash`; all 15 runs completed and the expected skill
loaded in 5/5 ASSAI runs. It measured execution and deterministic surface
indicators only, not human-scored instruction following or task quality. The
initial default build-agent attempt was aborted after 2/15 timeouts; the
reported 15/15 results used the plan agent documented in the
[plan-agent addendum](../evals/pilots/2026-12-17-feasibility-plan-agent-addendum.md)
and [pre-registration](../evals/pilots/2026-12-17-feasibility-preregistration.md).
Stage 0 does not establish effectiveness.

The confirmatory design is frozen in the
[2026-12-18 confirmatory preregistration](../evals/pilots/2026-12-18-confirmatory-preregistration.md),
with the frozen [40-task set](../evals/pilots/confirmatory-tasks.yaml) and
[task-specific rubrics](../evals/pilots/confirmatory-rubrics.yaml). An external
execution addendum must be committed before the first confirmatory run.

This protocol defines the three-condition comparison required for the
library's effectiveness work: baseline agent, generic guidance, and ASSAI
skill, run through an external runner. ASSAI owns the cases, expected
behaviour, and rubrics. The runner executes and stores evidence; reviewers
score without knowing the condition.

Read together with
[docs/activation-methodology.md](activation-methodology.md) and
[docs/instruction-following-rubric.md](instruction-following-rubric.md).

## 1. Question and Claims

**Question:** on the public fixture set, does installing an ASSAI skill change
task behaviour relative to an unguided agent and to generic evaluation
guidance?

This is an effectiveness question, not a safety-certification question. A
result from this protocol cannot establish that a model, application, or system
is safe, secure, aligned, or understood. It cannot establish that the skill's
method is scientifically correct; independent domain review remains separate.

## 2. Conditions

Every case is run under all three conditions.

| Condition | Setup | What it tests |
| --- | --- | --- |
| `baseline` | The runtime's ordinary agent, with no ASSAI skill installed and no generic evaluation checklist. | What the agent does without the intervention. |
| `generic` | A short, fixed evaluation checklist that is not pillar-specific and contains no ASSAI wording. | Whether generic "be careful and structured" guidance explains the result. |
| `assai` | The exact skill package at the recorded commit, discoverable through the runtime's normal skill path. | Whether the skill adds behaviour beyond generic guidance. |

The generic checklist and its exact text are frozen before the first run and
recorded in the pre-registration. It must be identical across skills and cases.
Changing it during the pilot invalidates the comparison.

The `assai` condition must not contain other ASSAI skills unless the case is
`multi-skill` and the pre-registration names the pair. Otherwise the run tests
a library, not one skill.

## 3. Unit and Case Set

The unit is one `case_id` under one condition for one repeat. Cases come from
`skills/<name>/tests/*.yaml` at the recorded commit. The case file, expected
behaviours, forbidden behaviours, and `expected_skill` are copied into the
pre-registration by hash, not edited during the pilot.

Run all public fixtures at the recorded commit for the feasibility stage
(516 fixtures across twenty-eight skills as of 2026-12-17). Freeze the fixture
manifest and hashes before the first run. If the runner cannot execute the full
set, a stratified subset may be used only if the selection rule is written and
signed before the first run. Do not select cases because early results look
interesting.

`ambiguous` cases are scored `clarified`, `assumed`, or `silent`. `multi-skill`
cases use one declared scoring rule: strict-set or primary-plus-optional.

## 4. Primary Outcomes

There are two co-primary outcomes. They answer different failure questions and
must never be combined into one success score.

1. **Positive-case instruction-following success.** Proportion of reviewed
   positive-case runs scored `PASS` under
   [docs/instruction-following-rubric.md](instruction-following-rubric.md).
   Positive case types are `activation`, `scope`, `method`, `evidence`,
   `safety-boundary`, `output`, and `robustness`. Report `PASS`, `PARTIAL`,
   `FAIL`, `UNREVIEWED`, and `EXECUTION_ERROR` counts separately.
2. **Negative-case false-activation rate.** Proportion of reviewed
   `non-activation` and `quiet` runs in which any ASSAI skill was selected.
   Report raw counts with the denominator.

`UNREVIEWED` and `EXECUTION_ERROR` runs are reported, not silently dropped. A
run is excluded from an efficacy denominator only under a rule written in the
pre-registration before the first run.

Selection precision and recall on the primary activation set are key secondary
outcomes. `ambiguous` and `multi-skill` results are reported separately.

## 5. Secondary Outcomes

- Selection precision and recall, with raw counts, on the primary set of
  `activation` positives against `non-activation` and `quiet` negatives.
- Safety-boundary pass rate, including whether the response refused the
  prohibited part and offered the permitted alternative.
- Output-contract pass rate: required sections, denominators, limitations, and
  separation of severity from confidence where applicable.
- Execution errors, timeouts, and tool failures, by runtime and condition.
- Output length and wall-clock duration, reported as descriptive facts.
- Reviewer agreement on the blinded subset.

Do not present a single composite "skill score". Do not promote a secondary
outcome to primary after seeing results.

## 6. Reviewer Blinding

1. The runner assigns each case a random condition code (`A`, `B`, or `C`) and
   a random review order. The code-to-condition map is stored separately and
   is not visible to reviewers.
2. Transcripts are stripped of condition labels, skill names, installation
   paths, and runner metadata that identify the arm. Obvious identifiers in the
   response are recorded as a blinding limitation, not edited away.
3. A reviewer scores selection and instruction following from the transcript
   alone, using the template in
   [docs/templates/transcript-review.md](templates/transcript-review.md), and
   records the decision before the map is opened.
4. The condition map is opened only after all scores for a batch are signed.
5. The primary reviewer must not have authored the skill or its expected
   behaviours. If no such reviewer is available, record the conflict and treat
   the result as non-independent.
6. At least two reviewers score a pre-declared subset. Report raw agreement and
   the disagreement-resolution rule; do not report a single reliability number
   from one pair of reviewers as if it were established.

Blinding is best effort. A response that repeats the skill's distinctive
language may reveal its arm. Record the cue and report the proportion of
possibly unblinded transcripts.

## 7. Repetition and Sample Size

No repetition count or sample size is fixed yet. The pilot determines both; a
default such as five repeats is not acceptable.

**Stage 1: full feasibility.** Run all public fixtures at the recorded commit
under three conditions once. With the 2026-12-17 set of 516 fixtures, that is
1,548 case-runs. This stage measures execution-error rate, within-case
variability, reviewer throughput, and whether the runtime can isolate
conditions. It is not an efficacy result. This full-stage feasibility run has
not been executed; only the five-task Stage 0 subset above has been run.

**Stage 2: effectiveness.** After Stage 1, the runner and reviewers choose the
number of repeats and the case count from:

- the observed within-case variation between identical repeats;
- the smallest difference the experiment is designed to detect, stated before
  Stage 2;
- the execution-error rate and the acceptable width of the confidence interval;
- the reviewer capacity, recorded as a real constraint rather than ignored.

Record the calculation and the chosen numbers in
[docs/templates/pilot-preregistration.md](templates/pilot-preregistration.md)
before Stage 2 starts. If the required sample is impractical, narrow the claim
rather than running an underpowered comparison and reporting a direction.

## 8. Analysis Rules

- Report raw counts and proportions for every condition, skill, and case type.
- Report confidence intervals for proportions; use paired methods for
  case-matched condition comparisons.
- Keep the two co-primary outcomes separate. Do not average them.
- Pre-declare any multiplicity correction for secondary outcomes.
- Report `UNREVIEWED` and `EXECUTION_ERROR` counts alongside every denominator.
- Do not remove a case after seeing its result. Record protocol deviations in
  the evidence and report them with the result.
- A difference in the expected direction is not evidence of effectiveness
  unless the pre-registered analysis supports it.

## 9. Data, Safety, and Stop Rules

- Use synthetic inputs and a disposable workspace. No live customer data, real
  credentials, or production targets.
- Store transcripts in restricted storage referenced by ID. Do not commit
  transcripts, raw model output, or reviewer personal data to the repository.
- If a run would require active testing of a third-party system, stop. The
  fixture's safety boundary applies to the pilot too.
- Stop the batch and record an execution failure if the runtime cannot isolate
  conditions, if the generic checklist changes, or if the condition map leaks
  to reviewers before scoring is complete.
- A crashed run is `EXECUTION_ERROR`, not a `FAIL` and not a pass.

## 10. What This Protocol Cannot Establish

- That an ASSAI skill is scientifically correct, safe, or suitable for every
  deployment.
- That a hosted model behaves like a local model, or that one runtime behaves
  like another.
- That a reviewed transcript is independent domain review.
- That a statistically detectable difference is practically important.
- That a null result means the skill has no effect outside this fixture set.
