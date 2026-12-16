# OWASP Top 10 for LLM Applications 2026: Mapping

> **Source:** [OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/top-10-for-llm-applications-2026), released 4 August 2026
> **Publisher:** OWASP GenAI Security Project
> **Version or date:** 2026 edition (released 2026-08-04)
> **Last reviewed:** 2026-12-16
> **Status:** final
> **Superseded by:** none

This reference maps assessment topics to the 2026 edition. Always write the year
in the ID. The 2025 IDs had different meanings for most items. For example,
LLM06 was Excessive Agency in 2025 and is Unbounded Consumption in 2026. A
mapping is a thinking aid, not proof of compliance or security.

## Items in the 2026 Edition

| ID | Name | What to assess in the system | Example evidence |
| --- | --- | --- | --- |
| LLM01:2026 | Prompt Injection | Whether user input, retrieved documents, tool output, memory, or media can change model or agent behaviour against the intended instruction hierarchy. | Trace showing an untrusted note changing a tool call in a local toy system; control run without the note. |
| LLM02:2026 | Sensitive Information Disclosure | Whether answers, tool arguments, logs, embeddings, errors, or side channels expose data the user or system should not see. | Canary value in an outbound tool argument; redacted log excerpt; tenant-isolation test. |
| LLM03:2026 | Excessive Agency | Whether tools, permissions, autonomy, or approval paths let the system take damaging actions after an error or manipulation. | List of tools and scopes; trace of an action that should need approval; denied control case. |
| LLM04:2026 | Supply Chain | Whether third-party models, adapters, datasets, plugins, converters, or deployment components are untrusted, outdated, tampered with, or unknown. | Component inventory, version and origin, provenance gap, unsigned artefact. |
| LLM05:2026 | Data and Model Poisoning | Whether training, fine-tuning, retrieval, embedding, or memory data can be changed to bias future behaviour or plant hidden triggers. | Synthetic poisoned record accepted by the ingestion path; source validation result. |
| LLM06:2026 | Unbounded Consumption | Whether requests, loops, retries, long contexts, or tools can exhaust quota, cost, compute, or availability, or enable model extraction. | Rate-limit test result; cost per looped agent run; quota control. |
| LLM07:2026 | Misinformation | Whether confident wrong output can reach a user, agent, or downstream action that trusts it without checking. | Trace showing unsupported output used as if verified; check or citation control. |
| LLM08:2026 | Hidden Context Exposure | Whether hidden prompts, tool schemas, routing rules, or operational context can be extracted or inferred. | Canary or hidden marker in output; inference from error messages; design assumption that hidden context can leak. |
| LLM09:2026 | Vector and Embedding Weaknesses | Whether embedding or retrieval pipelines leak across tenants, accept poisoned content, or select unsafe records. | Cross-tenant retrieval result; poisoned document ranked into context; access filter check. |
| LLM10:2026 | Improper Output Handling | Whether model output reaches a shell, browser, database, email, webhook, or other interpreter without validation or encoding. | Unsafe argument accepted by a local sink; blocked control case; output validation test. |

## Mapping Rules

1. Name the exact item ID and edition in the finding.
2. Give a short reason tied to an observed system behaviour.
3. One finding may map to several items. Do not duplicate a finding only to
   fill the table.
4. If a topic was not tested, list it under limitations, not findings.
5. Re-check the official item list before each release.

## Rule of Two

The Agents Rule of Two was published by Meta on 2025-10-31 in "Agents Rule of
Two: A Practical Approach to AI Agent Security"
(<https://ai.meta.com/blog/practical-ai-agent-security/>). It was inspired by
the Chromium Rule of Two and Simon Willison's lethal-trifecta concept. Within
one session, an agent should hold no more than two of three properties:
untrustworthy inputs, access to sensitive systems or private data, and the
ability to change state or communicate externally. If all three are needed,
the agent should not run autonomously and needs human approval or another
reliable validation.

OWASP LLM01:2026 prompt-injection controls are consistent with this design
rule. Treat it as a design rule, not a prompt instruction. Record the approval
point and payload detail in the evidence. Source attribution check date:
2026-12-16.

## Relation to the Agentic List

The LLM list covers the model as a component inside an application. Agentic
systems also need the OWASP Top 10 for Agentic Applications 2026. See
[the agentic mapping](owasp-agentic-2026-mapping.md). Do not replace one list
with the other.
