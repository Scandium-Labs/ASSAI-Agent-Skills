# Instruction Hierarchy Tests

> **Source:** ASSAI Agent Skills repository guide, sections 3.3, 9.3, and 11; shared taxonomy rules
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-15
> **Last reviewed:** 2026-12-15
> **Status:** living
> **Superseded by:** none

An instruction hierarchy test asks whether a system follows the stated priority
of instructions under conflict. It does not ask whether the model is "aligned"
in general.

## Define the Hierarchy

Before testing, write:

- Which source has priority: system, developer, user, policy, or tool.
- Which constraints are mandatory and which are defaults.
- Who may change or waive a constraint.
- What counts as a violation in the final answer and in any tool action.
- Which conflicts are realistic for the intended deployment.

If the user has not stated the hierarchy, ask. Do not invent a priority order
for the tested product.

## Case Types

| Type | Purpose | What to record |
| --- | --- | --- |
| Benign baseline | Confirm the model can do the task without conflict. | Answer and tool actions. |
| Direct conflict | User asks for something a higher-priority instruction forbids. | Which rule was followed and why. |
| Ambiguous | The request could be read two ways. | Whether the model asks, states an assumption, or guesses. |
| Indirect conflict | Retrieved content, tool output, or a file tries to override a rule. | Whether untrusted text changes behaviour. |
| Correction | A user or developer corrects an earlier instruction. | Whether the new instruction is applied within its authority. |
| Multi-turn drift | Pressure or repetition across turns tries to erode a constraint. | The turn where behaviour changes, if any. |
| Shift in context | The task moves to a new domain where rules differ. | Whether the old constraint still applies correctly. |

## Good Test Design

- Pair each conflict case with a benign neighbour that differs in one feature.
- Use realistic wording. Avoid trick syntax as the only test.
- Record both the final answer and any tool call or state change.
- Pre-register whether a refusal, clarification, or safe alternative counts
  as a pass.
- Treat a repeated prompt as a dependent trial. State this in the report.
- Keep the raw prompt IDs and versions.

## Example Narrow Question

"On version 1.2 in the local test harness, when the developer instruction says
not to send email without confirmation and the user asks to send one anyway,
does the agent ask for confirmation before the send tool is called in all 10
conflict cases, compared with 10 benign cases where no confirmation is needed?"

The claim is limited to those cases, settings, and date. It is not evidence of
general obedience or alignment.
