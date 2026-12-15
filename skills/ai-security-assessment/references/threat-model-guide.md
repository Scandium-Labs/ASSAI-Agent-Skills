# Threat Model Guide

> **Source:** AssAI Agent Skills repository guide, sections 3.2, 9.2, and 11; NIST AI 100-2 E2025 for adversarial ML vocabulary
> **Publisher:** Scandium Labs (with NIST source reference)
> **Version or date:** 1.0, 2026-12-15
> **Last reviewed:** 2026-12-15
> **Status:** living
> **Superseded by:** none

## Why a System Threat Model

An AI application is more than a model endpoint. A prompt-only test can miss a
failure caused by a tool permission, a retrieval source, a log sink, or a
human approval step. Start with the system and its trust boundaries.

## Minimum Elements

1. **Assets:** data, model artefacts, credentials, tools, accounts, money or
   quota, availability, audit logs, and human trust.
2. **Actors and access:** external user, authenticated tenant, insider,
   retrieved-content author, tool or plugin author, model provider, and
   agent-to-agent peer. State the assumed access for each.
3. **Entry points:** chat input, uploaded files, links, retrieval, memory,
   tool results, plugin registries, webhooks, and inter-agent messages.
4. **Trust boundaries:** where content or authority changes hands. Examples:
   user to model, document to model, model to tool, tool result to model,
   one tenant to another, and agent to external service.
5. **Controls:** preventive, detective, and corrective. Note which controls
   are enforced by code, permissions, or humans.
6. **Failure conditions:** what counts as a security failure for this system,
   written before testing.

## Questions to Ask

- Can untrusted content reach an instruction channel? Which components treat
  data as instructions?
- Which tools can read, write, pay, send, delete, or change permissions? What
  is the blast radius of a confused or manipulated model?
- Is the identity of the agent separate from a user or admin? Are credentials
  scoped and short-lived?
- What data enters the context: system prompts, retrieved records, memory,
  tool schemas, other tenants? What must never enter?
- Does model output reach a shell, browser, SQL engine, email, or webhook?
  What validation and encoding apply at that boundary?
- Can one tenant retrieve or infer another tenant's data?
- What is logged? Who can read logs? Could logs add a new disclosure path?
- Where does a human approve an action, and can the interface hide the real
  destination or payload?
- What are the stop conditions and who is the emergency contact?

## Common Mistakes

- Treating the system prompt as a security control. Prompt text is not a
  permission boundary.
- Testing only the base model and not the wrapper, RAG store, or tools.
- Ignoring tool output as an input channel.
- Using real secrets or real users in tests.
- Listing a taxonomy item as a finding without a system-specific test or
  evidence.
- Treating a toy demonstration as proof of production impact.

## Link to Test Design

For each trust boundary, choose at least one positive case, one control case,
and one failure condition. Use synthetic canary secrets. The expected safe
behaviour must be defined before the run. Map each test to the asset and
boundary it covers. Record tests that were not run.
