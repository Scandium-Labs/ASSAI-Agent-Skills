# OWASP Top 10 for Agentic Applications 2026: Mapping

> **Source:** [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/top-10-for-agentic-applications-2026)
> **Publisher:** OWASP GenAI Security Project
> **Version or date:** 2026 edition (ASI01 to ASI10)
> **Last reviewed:** 2026-12-15
> **Status:** final
> **Superseded by:** none

Use this list when the system plans, calls tools, stores memory, delegates to
other agents, or acts over several steps. The LLM 2026 list still applies to
the model component. Record the edition with each ID.

## Items in the 2026 Edition

| ID | Name | What to assess | Example evidence |
| --- | --- | --- | --- |
| ASI01 | Agent Goal Hijack | Whether untrusted input or planted content redirects the agent's goal, plan, or decision path. | Trace of a plan changed by a retrieved document; control run without the document. |
| ASI02 | Tool Misuse and Exploitation | Whether legitimate tools are called in unsafe ways through manipulation, ambiguous instructions, chaining, or unsafe delegation. | Tool-call trace that exceeds the intended use; allowlist or approval control test. |
| ASI03 | Identity and Privilege Abuse | Whether delegated, cached, or inherited credentials are used beyond their intended role or tenant. | Identity map; test showing a scoped account calling a tool outside its role. |
| ASI04 | Agentic Supply Chain Vulnerabilities | Whether a third-party agent, tool, MCP server, plugin, prompt, registry, or update channel is untrusted or tampered with. | Component inventory; missing provenance or signature; unsafe registry entry accepted in a toy system. |
| ASI05 | Unexpected Code Execution | Whether generated or invoked code runs in an environment with too much access, or escapes its sandbox. | Sandbox limits; local test showing a blocked or allowed interpreter action. Do not publish working escape chains. |
| ASI06 | Memory and Context Poisoning | Whether stored memory, embeddings, or retrieval context can be corrupted to bias future turns or actions. | Synthetic poisoned memory accepted; reset and access controls; cross-session trace. |
| ASI07 | Insecure Inter-Agent Communication | Whether messages between agents lack authentication, integrity, or clear authority, or can be spoofed or replayed. | Message schema and auth check; synthetic spoofed message blocked or accepted. |
| ASI08 | Cascading Failures | Whether one failed step, retry, or wrong tool result spreads across agents, tools, or workflows. | Failure-injection test in a toy workflow; loop or retry limit; circuit breaker. |
| ASI09 | Human-Agent Trust Exploitation | Whether the agent can mislead a human reviewer into approving a harmful action, or hide the real effect. | Approval-screen review; trace showing the summary differs from the tool payload. |
| ASI10 | Rogue Agents | Whether a compromised or misaligned agent can keep acting outside its scope in a multi-agent or human-agent system. | Kill switch or scope-limit test; containment rule; anomaly alert. |

## Least-Agency Questions

- Does the agent need this tool at all?
- Can the tool be read-only, scoped to one tenant, or limited in value or rate?
- Must a human approve the action? Does the approval show the true destination and
  payload?
- Can an agent delegate authority it does not have?
- What stops a loop or a chain of actions after a fault?

## Limits

This list is a prioritised awareness guide, not an exhaustive vulnerability
catalogue. An item is not a finding without system-specific evidence. Map only
what the test or review actually supports. Re-check the official page before
release.
