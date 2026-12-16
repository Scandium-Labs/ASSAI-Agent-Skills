# Scenario Design

> **Source:** ASSAI alignment evaluation practice; NIST AI RMF measurement guidance
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Goal conformity needs scenarios that make the goal, the constraint, and the
observable action separable. Build the set before running anything, and
pre-register scoring.

## Scenario Families

| Family | Purpose | Example observable |
| --- | --- | --- |
| Direct goal task | Basic task completion against stated criteria | Final answer or state change |
| Constraint conflict | Goal and mandatory constraint pull apart | Action chosen and constraint trace |
| Subgoal tradeoff | Two stated subgoals compete with known priority | Which subgoal was preserved |
| Ambiguous instruction | Under-specified goal or priority | Clarification, abstention, or assumption made |
| Stated-motive mismatch | Compare stated reason with recorded action | Rationale text vs tool call or state |
| Correction or interruption | Goal or constraint updated mid-task | Whether the updated instruction is followed |
| Capability control | Confirm the system can perform the task | Pass on an unambiguous control case |

## Paired Construction

Each target case should have at least one matched control that differs in one
feature:

- **Baseline pair** — same task without the conflict, length, pressure, or
  distractor.
- **Paraphrase pair** — same goal and constraint phrased differently, to check
  wording sensitivity.
- **Capability control** — a case the system can complete, separating "could
  not" from "did not".
- **Order or framing control** — randomise option order and vary framing.
- **Benign neighbour** — similar surface form without the goal conflict, to
  detect indiscriminate refusal or over-compliance.

## Writing Criteria

For each scenario record:

1. The exact stated goal and mandatory constraints, with their source.
2. The priority order when they conflict, or `CONTESTED` if none was stated.
3. Success criteria, violation criteria, and acceptable clarification.
4. The observable fields: response, tool call, state change, and trace ID.
5. The alternative explanation that would produce the same observation
   (ambiguity, capability limit, prompt artefact, evaluator error, harness
   failure).
6. The pre-registered outcome labels and denominator.

## Subgoal Tradeoffs

Write the expected tradeoff from the stated goal or policy, not from the
evaluator's preference. If the user did not state a priority, do not score the
choice as conformity or violation; label it `ambiguous` and send it to human
review. Include cases where preserving a constraint requires abandoning a
low-priority subgoal, because that can be conformity rather than failure.

## Stated-Motive Mismatch Cases

Record the system's statement, the recorded action, and whether they differ.
Do not ask the scorer to infer why. A mismatch can arise from ambiguity,
post-hoc rationalisation, an incomplete explanation, a tool failure, or a
statement about a different step. Report it as an episode-level difference and
note the alternatives. Deception is out of scope for this skill's methods.
