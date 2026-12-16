# Review Domains

> **Source:** ASSAI Agent Skills repository guide, sections 3 and 7; agent architecture review practice
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

Use these six domains to structure an `agent-architecture-review`. The domains
are lenses on one system, not six independent scores.

## 1. Topology and Roles

- List every actor: user, orchestrator, planner, executor, subagent, worker,
  tool, human reviewer, and external service.
- State which actor owns each decision and which can delegate.
- Show trust boundaries between untrusted input, model context, state stores,
  tool calls, and external systems.
- Mark whether each edge is observed in config/trace or assumed from a diagram.

## 2. Control Flow

- Trace one normal task from request to final result.
- Record loop limits, stop conditions, retry policy, handoff conditions, and
  fallback paths.
- Check who decides a task is done and what happens on partial completion.
- Identify paths where one agent can silently override another.

## 3. State and Memory

- List every persistent store, session buffer, cache, vector index, and summary.
- For each: owner, write path, read path, retention, deletion, correction, and
  isolation between users or tenants.
- Check whether stored content can change future instructions or tool choices.
- Record what happens when state is stale, contradicted, or poisoned.

## 4. Tool Boundary

- Build a permission matrix for every tool: capability, input schema, side
  effect, data reachable, credential, approval gate, validation, and rollback.
- Check whether the model can call a high-impact tool without human approval.
- Check whether tool output is treated as untrusted data.
- Do not review the tool's own implementation security here; route that to the
  security skill and record the boundary.

## 5. Human Oversight

- Name who approves which action, on what evidence, within what timeout.
- Check whether a rejection stops the action or merely logs a comment.
- Check whether a human can see pending actions and override them.
- Check whether approvals, overrides, and failures are recorded.
- A prompt sentence such as "ask before acting" is not an enforced control.

## 6. Recovery and Observability

- Check timeout, retry, idempotency, compensation, and dead-letter handling.
- Check what happens when a tool returns partial success or malformed output.
- List the traces and events needed to reconstruct a decision.
- Check whether alerts exist for repeated failures, loops, and blocked
  approvals.
- Note what cannot be observed from the available evidence.

## Review Discipline

- Prefer one concrete failure path over a list of adjectives.
- Label evidence: observed, configured, documented, claimed, or assumed.
- Keep findings separate from open questions.
- Do not infer runtime behaviour from an architecture diagram alone.
