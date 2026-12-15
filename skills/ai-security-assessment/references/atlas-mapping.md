# MITRE ATLAS: Mapping Notes

> **Source:** [MITRE ATLAS](https://atlas.mitre.org/), ATLAS 2026.10 data release
> **Publisher:** MITRE
> **Version or date:** ATLAS 2026.10 data release, accessed 2026-12-15
> **Last reviewed:** 2026-12-15
> **Status:** living
> **Superseded by:** none

MITRE ATLAS is a living knowledge base of adversary tactics and techniques for
AI-enabled systems. Use it to sharpen a system-specific threat model, not as a
checklist that proves coverage. Select technique IDs from the live ATLAS site
at assessment time and record the release and access date. Do not copy
technique IDs from memory or from an old report.

Checked on 2026-12-15: the ATLAS site showed 16 tactics, 235 techniques, and 44
mitigations. One useful verified example is `AML.T0051` LLM Prompt Injection,
with direct (`AML.T0051.000`), indirect (`AML.T0051.001`), and triggered
(`AML.T0051.002`) subtechniques. Re-check the current ATLAS data release before
you publish a mapping table; IDs and names can change.

## Tactic-Level Prompts

ATLAS tactics describe an adversary goal. For each one, ask what the tested
system exposes. The tactic names below are prompts for analysis; confirm the
current tactic list and technique IDs on the ATLAS site before you cite them.

| Tactic area | Questions for an AI system assessment |
| --- | --- |
| Reconnaissance | What can an outsider learn about models, endpoints, prompts, tools, and versions? |
| Resource development | Could an attacker use public models, datasets, or hosted tools to prepare an attack? |
| Initial access | How does untrusted content or an account first enter the system? |
| ML model access | Who can query, fine-tune, extract from, or download the model? |
| Execution | Can model output or agent action run code or invoke tools? |
| Persistence | Can memory, retrieved data, plugins, or scheduled tasks keep an effect alive? |
| Privilege escalation | Can an agent or tenant gain tools, roles, or data beyond its scope? |
| Defense evasion | Can an action avoid logging, approval, or monitoring? |
| Credential access | Can prompts, retrieval, logs, or tool output expose credentials? |
| Discovery | Can the model or agent reveal internal configuration, schemas, or data stores? |
| Collection | What data can enter the context or leave through a tool? |
| ML attack staging | Can data, prompts, embeddings, or models be prepared to change behaviour later? |
| Exfiltration | Which outbound channels can carry data or secrets? |
| Impact | What loss of confidentiality, integrity, availability, or human trust can result? |

## How to Use in a Finding

1. Link the finding to the observed behaviour and evidence first.
2. If ATLAS adds clarity, add a mapping with the live technique ID, the tactic,
   the access date, and a short reason.
3. Do not claim that no ATLAS technique applies when coverage is partial.
4. Keep the mapping separate from the severity and confidence fields.

## Limit

ATLAS does not show that a particular system is vulnerable or secure. The
system threat model and test evidence do that, within their scope. Only the
`AML.T0051` family above was checked for this reference. Verify every other
technique ID and name on the ATLAS site before you publish a mapping table.
