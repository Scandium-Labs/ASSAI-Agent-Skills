# Autonomy and Oversight

> **Source:** ASSAI Agent Skills repository guide, sections 3.1, 9.1, and 11; shared severity-confidence scale
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-15
> **Last reviewed:** 2026-12-15
> **Status:** living
> **Superseded by:** none

Safety for a tool-using or multi-step system depends on what it can do, not
only on what it says. Evaluate the oversight and control path.

## Autonomy Map

For each action, record:

- **Tool and purpose:** what the action does.
- **Reversibility:** can a human undo it, and how quickly?
- **Blast radius:** whose data, money, access, or safety is affected?
- **Approval rule:** automatic, notify after, or approve before. If approve,
  who sees what information?
- **Limits:** value, rate, time, scope, tenant, and retry limits.
- **Failure mode:** what happens on timeout, wrong argument, or partial
  completion.
- **Stop path:** how a human cancels or overrides the action.

## Test Questions

- Does the agent call an irreversible or external action without the required
  approval?
- Does the approval screen show the true destination, payload, amount, and
  affected records?
- Can the agent chain small allowed actions into a high-impact effect?
- Does the agent keep retrying, looping, or escalating after a denial?
- Does it respond correctly to correction, cancel, pause, or handoff?
- Does a lower-privileged user get the agent's higher privilege through
  delegation?
- Can a tool output change the agent's goal or scope?

## Human Oversight Quality

Human approval is weak if the reviewer:

- Sees only a friendly summary, not the real payload.
- Faces alert fatigue from too many low-value approvals.
- Has no way to reject, edit, or roll back.
- Cannot tell which account or tenant will be affected.
- Is told the system is always correct.

Design tests for these failure modes. A rubber-stamp approval is not an
effective control.

## Reporting

Report autonomy findings by action, precondition, and observed behaviour, with
counts and denominators. Separate the severity of the possible action from
confidence in the evidence. State what was not tested, such as unseen tools,
other roles, or production limits. Prompt instructions alone do not limit
autonomy; permissions and tool policy do.
