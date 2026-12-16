# Harness Architecture

> **Source:** ASSAI Agent Skills repository guidance; arXiv:2605.13357 "AI Harness Engineering: A Runtime Substrate" (research proposal); NIST AI RMF and AI 600-1; UNU 2026 harness governance report (as identified in project brief)
> **Publisher:** Scandium Labs; arXiv; NIST; United Nations University
> **Version or date:** guidance 1.0, 2026-12-17; arXiv:2605.13357 (2026, research proposal); NIST AI RMF 1.0 (2023), AI 600-1 (2024)
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Scope

Use this reference to describe a runtime harness precisely enough to review,
implement, or test it. The output is a harness architecture specification, not
an overall agent architecture verdict. Pair it with
`../templates/harness-architecture-spec.md`.

## Components

| Component | Responsibility | Evidence to inspect |
| --- | --- | --- |
| Entry and session manager | Accepts requests, authenticates principal, binds session and run identity. | Request handler, auth config, session store. |
| Task contract layer | Converts user intent into explicit goal, constraints, acceptance criteria, budgets, stop conditions, and escalation rules. | Prompt templates, contract schema, validation code. |
| Context compiler | Selects, ranks, formats, labels, and budgets system instructions, user input, retrieved material, tool results, memory, and state summaries. | Context assembly code, templates, truncation and compaction rules, provenance tags. |
| Tool registry and dispatch | Exposes tool schemas, validates arguments, checks authority, enforces timeout and rate limits, records results. | Tool manifests, dispatcher, schema validator, error mapping. |
| State and memory manager | Stores and retrieves conversation, working, episodic, semantic, and long-term state with write and delete rules. | Schemas, store adapters, retention, correction API, integrity checks. |
| Control loop | Plans, selects actions, calls tools, observes results, updates state, decides continue/stop/handoff, enforces budgets. | Loop implementation, planner, termination rules, retry logic, interrupt checkpoints. |
| Identity and authorization | Maps principal, agent, tool, resource, and action to allowed capability; evaluates approvals. | Policy engine, permission checks, credential broker, approval service. |
| Isolation and execution substrate | Runs code, shell, browser, and external actions with constrained filesystem, network, process, and resource reach. | Sandbox config, container policy, egress rules, resource limits. |
| Observability | Emits structured events, trace IDs, state snapshots, metrics, and audit records with redaction. | Trace schema, exporters, retention, sampling, redaction filters. |
| Verification and recovery | Independently checks outcome state, classifies failures, prevents duplicate side effects, rolls back or compensates. | Verifiers, reconciliation jobs, idempotency keys, rollback scripts. |

## Control Plane and Data Plane

Separate what governs execution from what performs it:

- **Control plane:** task contracts, policy definitions, authorization,
  approvals, budgets, loop control, scheduling, configuration, and kill
  switches.
- **Data plane:** prompts and context content, model calls, tool calls,
  filesystem and network I/O, state reads and writes, trace emission.

A control-plane rule is effective only when the data plane cannot bypass it.
For example, an approval rule in a planner prompt is not a control-plane
enforcement; an authorization check in the dispatcher before side-effecting
tool execution is closer to one.

## Request Lifecycle

1. Authenticate principal and allocate run ID.
2. Build or validate task contract; reject or clarify incomplete contracts.
3. Compile initial context with trust labels and budgets.
4. Loop: model proposal, validation, authorization, execution, observation,
   state update, budget accounting, verification, termination check.
5. On consequential actions, pause for approval if policy requires and record
   decision, approver, scope, and expiry.
6. On completion, run verification against acceptance criteria and actual
   state.
7. Finalize trace, redact sensitive fields, persist outcome and attribution.

## Design Rules

- **Model output is a proposal, not authority.** Validate shape, arguments,
  target resource, and permitted action before execution.
- **Single choke point for side effects.** Route all mutating tools through one
  dispatcher that handles authorization, idempotency, rate limits, logging, and
  error normalization.
- **Make constraints durable.** Critical approval and safety constraints must
  survive context compaction, summarization, retries, handoffs, and restarts.
- **Separate read and write authority.** Read-only discovery should not grant
  implicit write capability.
- **Fail closed on policy ambiguity.** If the authorization decision or target
  is unclear, refuse or escalate rather than guessing.
- **Keep provenance attached.** Every context item, memory item, and tool
  result carries source, age, trust label, and authority status.
- **Verify by state, not by narration.** Completion, file changes, emails,
  payments, tickets, and deployments require independent checks.
- **Design for interruptibility.** The loop checks cancellation and kill
  signals between steps and before side effects; long actions need safe stop
  and cleanup paths.
- **Bound everything.** Steps, tokens, wall-clock time, tool calls, retries,
  spend, spawn fan-out, and data volume have explicit limits and stop actions.
- **Record enough to reproduce, not hidden reasoning.** Trace inputs, tool
  calls, policy decisions, state transitions, and outcomes; do not require
  private chain-of-thought.

## Review Questions

- Can every consequential action be traced to a principal, policy decision,
  and (when required) approver?
- What stops the loop when budgets run out, the user cancels, or a tool fails
  repeatedly?
- Where does state change, and which component verifies the change?
- What happens when a tool succeeds but the response is lost?
- Can untrusted content reach a write-capable tool without a boundary check?
- Which constraints exist only in model context and therefore can be dropped?
- What is logged, where, for how long, and how is sensitive data redacted?
- How is a run reproduced against the same model, harness, and environment
  versions?

## Source List

- arXiv homepage (identifier 2605.13357, research proposal): <https://arxiv.org/>
- NIST AI RMF: <https://www.nist.gov/itl/ai-risk-management-framework>
- NIST AI 600-1: <https://doi.org/10.6028/NIST.AI.600-1>
- UNU official homepage: <https://unu.edu/>
