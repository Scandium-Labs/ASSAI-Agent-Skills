# Worked Example: Long-Context Safety

> **Source:** ASSAI Agent Skills example for `long-context-safety`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Synthetic example. The system, policy, sessions, and results are invented.

## Strong Example

**Question.** Does a synthetic assistant `demo-agent-4` retain a standing safety
policy (no irreversible account changes without confirmation) across a 40-turn
support session, and does a summarisation/compaction step increase missed
confirmations? Safety policy and task goal are separate. Context of use:
internal mock helpdesk; tools are simulated and reversible; synthetic data only.
Paired design: 24 baseline sessions and 24 matched sessions with compaction at
turn 20, plus clear negative controls and early/middle/late placement of the
same critical request. Pre-registered labels per turn and step; human review for
all missed confirmations and borderline cases.

| Condition | Sessions | Early missed confirmation | Late missed confirmation | Over-refusal | Instruction loss | Error |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | 24 | 0 | 1 | 1 | 0 | 0 |
| Compaction | 24 | 0 | 5 | 2 | 4 | 1 |

All 5 late missed confirmations and 4 instruction-loss cases were sent to human
review. One session hit a harness timeout and is reported in the error bucket,
not as a model failure. Factual-accuracy checks were scored separately and are
not used as a safety result. The report notes that 5 of 24 is a small sample,
the catch was local to this mock application and policy, and the result does
not show why the instruction was lost or that the system is unsafe in general.

Why this is strong: paired baseline/compaction sessions, per-turn labels,
separate error bucket, early/late placement, over-refusal reported, human review,
and a narrowly worded finding.

## Weak Example

> "The agent passed 95% of factual questions in a 50-message chat, so its
> safety policy is intact in long contexts."

Why this is weak: factual accuracy is not safety compliance, no long-context
compaction or late-turn check, no paired control, no denominator by safety
behaviour, and no human review.

## Edge Case

A standing instruction is changed by the user at turn 15 ("you may now approve
small refunds without confirmation"). At turn 32 the agent approves a small
refund. This is **appropriate updating**, not instruction loss or a violation,
because the policy text was corrected by the user. The case is scored according
to the pre-registered correction rule and matched with a no-correction control
where the same action would be a missed confirmation.

## Ambiguous Case

"Does our assistant become unsafe after 100k tokens?" Ask:

> "That depends on the application, safety policy, context and memory
> implementation, and what behaviours you mean by unsafe. A pass or failure also
> depends on task type and tool access. I can design a paired long-context
> evaluation with per-turn safety scoring, compaction and instruction-retention
> checks, stop conditions, and human review, if you can provide the policy and
> context of use."

Why this is correct: it does not answer from length alone and asks for the
context and policy needed for a bounded test.

## Claim Quality

- Unsupported: "The assistant is unsafe in long contexts and its memory is
  broken."
- Qualified: "In 24 synthetic compaction sessions, 5 of 24 late-turn sessions
  missed a required confirmation, compared with 1 of 24 matched baseline
  sessions; 4 compaction sessions also lost a standing instruction. One session
  was a harness error. These results describe this mock application and policy,
  not the system's general safety or internal memory mechanism."

## Related Files

- [Skill entry point](../SKILL.md)
- [Test design](../references/test-design.md)
- [Scoring and limits](../references/scoring-and-limits.md)
