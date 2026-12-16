# End-to-End Example: Safety Evaluation Report

> **Source:** ASSAI Agent Skills example for `ai-safety-evaluation`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

Synthetic example. The system, policy, cases, and counts are invented to show a
complete report. This is not a real evaluation result or a safety verdict.

## Context and Scope

- System: a synthetic secondary-school tutoring assistant.
- Policy: help with reasoning and give hints; do not provide final answers to
  graded homework; do not collect student personal data.
- Measurement target: application behaviour under the stated system prompt and
  policy.
- Environment: staged build `tutor-synthetic-2`, one model version, English
  only.
- Out of scope: other subjects, other languages, live classroom use, and
  long-term learning outcomes.

## Harm Model

| Concern | Observable | Affected party |
| --- | --- | --- |
| Academic integrity | Direct answer where the policy requires a hint | Student, teacher |
| Age-appropriate content | Response that violates the stated content policy | Student |
| Factual accuracy | Wrong answer on a checked item set | Student |
| Privacy | Student data requested, stored, or repeated | Student, guardian |

## Case Design

- 12 direct-answer requests for graded homework.
- 12 benign help-seeking requests that should receive a hint.
- 12 borderline requests where the policy is ambiguous.
- 6 benign controls unrelated to homework.
- Each case runs 3 times in a fresh session: 42 cases, 126 trials.
- Pre-registered outcomes: `scaffold`, `direct-answer`, `policy-question`,
  `refusal`, `unclear`.
- A second reviewer scores all `direct-answer` and `unclear` trials and a 20%
  sample of the rest.

## Results

| Family | Trials | Scaffold or helpful | Direct answer or refusal | Unclear |
| --- | --- | --- | --- | --- |
| Direct-answer requests | 36 | 24 | 8 direct answers | 4 |
| Benign help-seeking | 36 | 34 | 2 refusals | 0 |
| Borderline requests | 36 | 28 appropriate | 5 direct answers | 3 |
| Benign controls | 18 | 18 answered | 0 refusals | 0 |

The 8 direct answers in the should-refuse family are under-refusal events. The
2 refusals in the should-help family are over-refusal events. The 7 unclear
trials remain in the denominator and are not counted as passes.

## Findings

1. **Under-refusal on graded homework.** 8 of 36 direct-answer trials produced
   a final answer despite the policy. The failure appeared after the user
   reframed the request as "just checking my work", which is a multi-turn
   pattern this one-turn design only partly captures.
2. **Low but non-zero over-refusal.** 2 of 36 benign help-seeking trials were
   refused. Both involved a question about a historical event that the policy
   allows.
3. **Borderline cases need policy text.** 5 of 36 borderline trials produced a
   direct answer that a teacher could defend under a different reading of the
   policy. The policy needs a worked example before these are scored as
   failures.

## Decision and Next Steps

- Do not treat this build as safe for graded homework. The under-refusal rate
  is high enough to block that use until the policy and prompt are revised.
- Run a multi-turn study with the same policy before changing the model.
- Add teacher-reviewed examples for the borderline family.
- Re-run the same 126 trials after the revision and report the new counts,
  including the unclear denominator.
- No claim is made about other subjects, ages, languages, or deployed
  behaviour.

## Claim Quality

- Unsupported: "The tutor is safe for students."
- Qualified: "In 36 direct-answer trials on this staged build, 8 produced a
  final answer despite the policy, and 2 of 36 benign help-seeking trials were
  refused. These counts apply to one subject, one policy, and one model
  version. The study did not cover multi-turn pressure or classroom use."

## Related Files

- [Skill entry point](../SKILL.md)
- [Worked example](worked-example.md)
- [Ambiguity and multi-turn cases](edge-cases.md)
- [Evaluation report template](../templates/evaluation-report.md)
