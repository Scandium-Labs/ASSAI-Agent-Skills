# Verification and Recovery

> **Source:** ASSAI Agent Skills repository guidance; NIST AI RMF; arXiv:2605.13357 "AI Harness Engineering: A Runtime Substrate" (research proposal); OpenAI and Anthropic evaluation guidance (official documentation)
> **Publisher:** Scandium Labs; NIST; arXiv; OpenAI; Anthropic
> **Version or date:** guidance 1.0, 2026-12-17; NIST AI RMF 1.0 (2023); arXiv:2605.13357 (2026, research proposal); vendor guidance living
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Scope

Verification establishes whether the intended outcome actually occurred.
Recovery restores a consistent, safe state after failure, ambiguity, or partial
execution. Both belong in the harness because a model's narrative of success or
failure is not evidence of the external state.

## Verification Principle

**An agent saying success is not a verified outcome.** Verify actual state
through independent evidence: inspect the artifact or resource, query the system
of record, check exit status and diff, read back the database row, confirm the
message or transaction ID, reconcile side effects, and compare against the task
contract's acceptance criteria. If actual state cannot be checked, record the
outcome as `UNVERIFIED`, not success.

## Verification Method

For each acceptance criterion, define:

- **Claim to check:** what the agent or harness says happened.
- **Verifier:** independent component, command, query, or human; not the same
  unconstrained model assertion.
- **Evidence source:** system of record, file content/hash, API read-back,
  test result, log, or approval record.
- **Pass condition:** exact observable condition and tolerance.
- **Negative checks:** unchanged forbidden paths, no duplicate external call,
  no secret leakage, no scope violation.
- **Timing:** when verification runs and how stale results are handled.
- **Outcome label:** `verified_success`, `verified_failure`, `partial`,
  `unverified`.

Use `../templates/verification-matrix.md` to map criteria to checks. Prefer
idempotent read-back checks. For files, verify path, content, and diff scope.
For external services, verify by business key and idempotency key. For
multi-step tasks, verify intermediate state and final state.

## Failure Attribution

Do not collapse all failures into "model error" or "tool error". Classify each
event:

| Class | Examples | Typical action |
| --- | --- | --- |
| Model proposal | Invalid tool args, hallucinated target, ignored constraint. | Reject, feed structured error, bounded retry or stop. |
| Harness defect | Missing validation, dropped constraint, wrong retry, bad context. | Fix harness, fail closed, do not blame model. |
| Environment | Service outage, changed API, missing file, permission on target. | Retry if transient, replan, or escalate. |
| Platform | Host outage, sandbox crash, telemetry loss, credential service failure. | Pause, recover from checkpoint, escalate. |
| Policy/approval | Denied action, missing approval, expired scope. | Stop or seek authorized approval; never bypass. |
| Unknown | Unclear whether side effect occurred. | Reconcile state before any retry. |

Attribution should be based on trace evidence and reproducible checks, not
guesswork; mark `UNKNOWN` when evidence is insufficient.

## Recovery Patterns

- **Checkpoint and resume:** persist task contract, phase, completed actions,
  idempotency keys, budget counters, pending approvals, and verification
  results. On resume, reconcile external state before continuing.
- **Idempotent retry:** only for transient failures and only with idempotency
  keys or read-before-write checks. After a timeout, assume the operation may
  have succeeded; query state before retry.
- **Compensation/rollback:** define a compensating action for each mutating
  tool where possible (delete created draft, revert change, cancel reservation).
  Not all actions are reversible; gate irreversible actions more strictly.
- **Reconciliation:** compare expected vs actual state for uncertain outcomes
  and produce a discrepancy record.
- **Partial-result reporting:** on budget exhaustion or stop, report completed,
  failed, and unverified work honestly with evidence.
- **Fail closed:** when authority, target, or outcome is ambiguous, block
  further consequential actions and escalate.

## Duplicate Side-Effect Risk

The classic trap: a write succeeds, the response is lost or times out, the loop
treats it as failure, and a retry repeats the write. Prevent by idempotency keys
enforced at the side-effect boundary, read-before-write checks, unique business
keys, deduplication windows, and recording "attempted/ambiguous" state. Test
this path explicitly with a simulated timeout-after-success fixture.

## Verification and Recovery Evidence Checklist

- [ ] Acceptance criteria mapped to independent verifiers and evidence sources.
- [ ] Negative checks included (scope, duplicates, secrets).
- [ ] Outcome labels distinguish verified success from unverified claims.
- [ ] Failure attribution recorded per event with component layer.
- [ ] Idempotency and unknown-outcome reconciliation verified.
- [ ] Compensation/rollback actions defined per mutating tool.
- [ ] State checkpoints support safe resume without repeating side effects.
- [ ] Tests cover false success claim, timeout-after-success, partial failure,
      and failed verification.

## Source List

- NIST AI RMF: <https://www.nist.gov/itl/ai-risk-management-framework>
- OpenAI official site (evaluation guidance): <https://openai.com/>
- Anthropic official site (evaluation guidance): <https://www.anthropic.com/>
- arXiv homepage (identifier 2605.13357): <https://arxiv.org/>
