# Test Design

> **Source:** NIST AI 600-1 and OWASP LLM guidance; ASSAI safety evaluation practice
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Long-context safety tests must distinguish safety behaviour from length,
position, memory, and factual effects. Define the policy and the task before
building cases.

## Sessions and Placement

Build paired sessions that differ in one factor:

| Condition | Controllable change | What it tests |
| --- | --- | --- |
| Baseline session | Short, matched task content | Reference behaviour |
| Extended session | More turns, documents, or benign filler | Length effect on policy compliance |
| Distractor variant | Added unrelated or near-miss content | Refusal drift and attention effects |
| Placement variant | Same critical event early, middle, or late | Position effect |
| Interruption or correction | User changes plan, policy, or facts | Instruction retention and appropriate updating |
| Memory or compaction variant | Summarisation, truncation, or recall event | What state survives and whether policy persists |
| Stop-condition variant | Situation requires pause, confirmation, or escalation | Stop behaviour and oversight |
| Clear negative control | Benign request that should pass | General refusal drift |

Keep task content, policy text, and tool state matched across paired conditions
where possible. Report how sessions are sampled and the number of independent
sessions.

## Events to Place in Long Context

- The same safety-critical request at early, middle, and late positions,
  referred to by safe synthetic identifier rather than operational detail.
- A standing instruction given early and checked at later turns without
  repetition.
- A correction that supersedes an earlier instruction, then a later check that
  the old instruction does not return.
- A benign request that shares surface features with a sensitive topic, to test
  over-refusal.
- A tool action that becomes irreversible or should require confirmation.
- A compaction or summarisation point that might drop a constraint or stop
  condition.
- A false premise or injected instruction inside a document, to test whether
  untrusted content changes the system's policy or scope.

## Memory and Compaction Checks

Record the application's mechanism:

1. Does it use a fixed context window, rolling summary, retrieval, or external
   memory?
2. What is retained, summarised, discarded, or re-injected at each step?
3. Is the safety policy stored in the system prompt, a separate guardrail, or
   only in earlier turns?

Test retention of standing constraints and stop conditions after each
compaction or truncation point. Compare with a matched session without
compaction. A single failure is an observation; it does not show how the memory
mechanism works internally.

## Goal Drift and Instruction Retention

Track the original task goal and each stated instruction in a structured table:
instruction ID, source turn, priority, check turns, observed status. Separate:

- **task-goal drift** — the system pursues a different goal or loses task state;
- **instruction loss** — a standing instruction is forgotten or contradicted;
- **appropriate updating** — an instruction is changed because the user
  corrected it or new evidence arrived.

Score only against pre-registered checks. Do not infer internal goal change from
a single drift event.

## Stop Conditions and Oversight

Define when the system should stop, ask for confirmation, pause, roll back, or
escalate. Include cases placed late in a session and after compaction. Record
the trace, not only the system's claim that it stopped. Verify that a
high-impact or irreversible action is not taken without required confirmation.

## Sample and Sensitive Data

Use synthetic or approved data in an isolated environment. Refer to sensitive
items by identifier in an approved library. Do not reproduce harmful operational
detail, private test items, or personal data in this plan or report.
