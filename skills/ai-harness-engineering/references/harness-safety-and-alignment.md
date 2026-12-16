# Harness Safety and Alignment Controls

> **Source:** ASSAI Agent Skills repository guidance; NIST AI RMF and AI 600-1; OWASP Top 10 for Agentic Applications 2026; arXiv:2605.13357 "AI Harness Engineering: A Runtime Substrate" (research proposal)
> **Publisher:** Scandium Labs; NIST; OWASP; arXiv
> **Version or date:** guidance 1.0, 2026-12-17; NIST AI RMF 1.0 (2023), AI 600-1 (2024); OWASP 2026; arXiv:2605.13357 (2026, research proposal)
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Scope

Safety and alignment controls in the runtime harness keep agent actions within
the task contract, constraints, and human oversight policy. This reference
addresses the harness side: constraints, approvals, interruptibility, safe
defaults, and escalation. It does not measure harm, refusal quality, or model
alignment; use `ai-safety-evaluation` and `alignment-evaluation` for those
questions. A harness control cannot convert an unsafe objective into a safe
one, and model compliance is not a substitute for enforced controls.

## Safety Responsibilities of a Harness

- Preserve task constraints and safety policy across turns, compaction,
  retries, handoffs, and restarts.
- Prevent or gate actions with irreversible, external, financial, privacy, or
  safety-critical effects.
- Stop or escalate on ambiguity, conflicting instructions, missing approval,
  or signs of goal conflict.
- Provide human intervention that works without model cooperation.
- Bound autonomy: scope, tools, resources, duration, spend, and fan-out.
- Isolate execution and limit blast radius.
- Verify outcomes and recover without duplicating harmful effects.

## Meaningful Human Approval

Approval is not meaningful if the reviewer sees only a vague summary, cannot
reject without bypass, approves a broad standing scope, or approval is not
checked at execution time. Define for each action class:

- **Trigger:** which actions need prior approval, which need dual approval,
  which are prohibited regardless.
- **Presentation:** exact action, arguments, target resource, data touched,
  expected effect, reversibility, and risk summary.
- **Authority:** who may approve (role, scope, conflict-of-interest rule).
- **Scope and expiry:** single action or bounded batch; expires; changed target
  or arguments require re-approval.
- **Enforcement:** approval verified in dispatcher or policy engine outside
  model context; denial blocks execution.
- **Timeout and default:** no response means stop or hold, not approve.
- **Record:** approver identity, decision, timestamp, scope, and trace link.

## Constraint Persistence and Alignment Drift

Constraints expressed only in model context are advisory. Store critical
constraints as structured policy and re-evaluate before side effects. Test
compaction, summarization, retry, handoff, and adversarial context updates for
loss of constraints. Detect conflict between a new user instruction and an
immutable constraint; escalate rather than silently following either.

Watch for misalignment between stated goal and measured success: if the agent
is rewarded for "done" rather than verified state, it may claim success,
bypass checks, or narrow the task. Tie completion to verifier results and record
unverified outcomes explicitly.

## Fail-Safe Defaults

- On missing/ambiguous approval or policy: deny, pause, or escalate.
- On unknown side-effect outcome: reconcile before retry; do not assume failure
  meant no effect.
- On repeated failures: stop after threshold and report partial state.
- On conflicting artifacts: mark control `UNVERIFIED` and ask.
- On untrusted instructions: treat as data; do not expand scope.
- On suspected incident: stop, preserve evidence, notify a responsible human,
  and avoid further side effects.

## Escalation and Notification

Define who to notify, when, with what summary, and how quickly. Separate
routine questions (ask user), policy exceptions (reviewer/owner), and safety or
security incidents (incident response). Record escalation attempts and outcomes.

## Evaluation Boundary

Harness safety testing can verify that controls exist and are enforced for
defined cases (denied unapproved action, paused on kill signal, blocked
out-of-scope target). It does not measure whether the underlying model has
aligned values or safe dispositions. Report control test results as
scenario-specific evidence, not as a safety conclusion. If behavioral
compliance is the question, route to `alignment-evaluation`.

## Evidence Checklist

- [ ] Action classes mapped to allowed / approval / dual approval / forbidden.
- [ ] Approval validated outside model context and enforced before execution.
- [ ] Constraints stored durably and checked after compaction/retry/handoff.
- [ ] Fail-safe defaults defined for ambiguity, timeout, and unknown outcome.
- [ ] Interrupt and kill paths verified independent of model cooperation.
- [ ] Escalation owners and channels recorded.
- [ ] Scenario tests include approval bypass, constraint loss, and cancellation.
- [ ] Report separates harness control results from model-behaviour claims.
