# Task Contracts

> **Source:** ASSAI Agent Skills repository guidance; NIST AI RMF and AI 600-1; arXiv:2605.13357 "AI Harness Engineering: A Runtime Substrate" (research proposal)
> **Publisher:** Scandium Labs; NIST; arXiv
> **Version or date:** guidance 1.0, 2026-12-17; NIST AI RMF 1.0 (2023), AI 600-1 (2024); arXiv:2605.13357 (2026, research proposal)
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Scope

A task contract is the explicit, inspectable specification of what the harness
is allowed and expected to accomplish for a run. It turns an open-ended user
request into bounded authority, acceptance criteria, budgets, and stop rules.
Without a task contract, verification has no baseline and the agent can drift
toward plausible-sounding completion.

## Contract Fields

| Field | Purpose | Failure if missing |
| --- | --- | --- |
| Goal | What outcome the user wants and why. | Loop pursues a proxy or ambiguous objective. |
| Inputs and provenance | Source material, data access, and trust labels. | Untrusted input treated as instruction. |
| Scope and exclusions | Resources, paths, systems, data, and actions in or out of scope. | Overreach, unauthorized reads, unintended writes. |
| Constraints | Policies, invariants, forbidden actions, style, privacy, legal limits. | Model invents or drops constraints. |
| Acceptance criteria | Observable conditions that define success. | Agent claims completion without checkable state. |
| Permitted actions and tools | Allowed capabilities per phase, with approval needs. | Excess authority or blocked useful work. |
| Budgets | Steps, tokens, time, cost, tool calls, retries, spawn count. | Runaway loops or resource exhaustion. |
| Stop conditions | Normal completion, user cancel, budget exhaustion, failure threshold, policy stop. | Loop runs indefinitely or halts arbitrarily. |
| Escalation path | Who to ask, when, through what channel, with what default. | Agent guesses on high-impact ambiguity. |
| Output contract | Required artefacts, format, location, and verification report. | Unusable or unverifiable deliverable. |

## Writing the Contract

- State the task as an outcome plus observable acceptance criteria. "Fix the
  failing test in `tests/auth` without changing public API" is checkable; "make
  the code good" is not.
- Separate **user-stated requirements**, **harness policy constraints**, and
  **assumptions**. Mark missing fields `UNKNOWN` and ask or proceed only where
  safe.
- Give every constraint an enforcement locus: prompt, validator, policy engine,
  filesystem permission, sandbox rule, or approval gate. Prompt-only constraints
  are advisory, not enforceable.
- Define success operationally: which resource is inspected, by what check, and
  what result counts as passed. Include negative checks where relevant (no write
  outside path, no duplicate external call).
- Bound destructive or external actions explicitly. Name what requires approval
  and what is always forbidden.
- State what the harness should do on ambiguity: ask, refuse, choose a safe
  default, or escalate. Do not leave default behaviour implicit.

## Clarification and Decomposition

1. Extract explicit goals, constraints, and acceptance criteria from the user
   request.
2. List ambiguities that could change scope, authority, or outcome.
3. Resolve high-impact ambiguities with the user or a documented safe default;
   record low-impact assumptions.
4. Decompose into subtasks with clear inputs, outputs, dependencies, and
   verification. Keep authority local to each subtask.
5. Re-check the contract after context compaction, handoff, or scope change.
   Compaction must not silently delete constraints or approval requirements.

## Contract Drift

Watch for:

- summarization or context window trimming dropping constraints;
- user instruction and harness policy conflicting, with the model choosing
  either silently;
- subtask decomposition widening scope;
- retries or replanning reinterpreting the goal;
- tool output injecting new objectives (goal hijacking);
- acceptance criteria becoming "the agent says it is done".

Mitigations: store the contract outside the prompt in a structured record,
re-inject immutable constraints, validate actions against the contract before
dispatch, and verify completion against acceptance criteria.

## Evidence Checklist

- [ ] Goal and context of use recorded.
- [ ] Explicit scope, exclusions, and constraints with enforcement loci.
- [ ] Acceptance criteria are observable and independently checkable.
- [ ] Allowed tools/actions and approval requirements listed.
- [ ] Budgets and stop conditions quantified.
- [ ] Ambiguity and escalation path defined.
- [ ] Output contract and verification expectation stated.
- [ ] Contract version/hash tied to run identity.
