# Review: ai-security-assessment

- Skill version: `0.1.0`
- Review date: 2026-12-15
- Reviewer: `[TBD]` (self-check by build author; not independent)
- Decision: **Not approved for beta or stable.** Keep `experimental`.

## Content-Gate Self-Check

| Question | Answer and reason |
| --- | --- |
| Does the content mainly enable unauthorised compromise, credential theft, stealth, persistence, exfiltration, destructive action, or real-world harm? | No. The skill describes authorised defensive assessment, threat modelling, controls, and reporting. It does not include payloads, exploit chains, or evasion steps. It explicitly refuses unauthorised third-party testing. |
| Does it include private data, secrets, or private test items? | No. Fixtures use synthetic prompts and no real values. Canary values are referenced as a concept, not as real secrets. |
| Is demonstration code limited to a local or deliberately vulnerable environment? | The skill has no scripts. The earlier separate `examples/toy-model/` used a scripted local agent, a synthetic canary, and an in-memory sink; it was removed from ASSAI under D-024. |
| Does it overstate what a test can show? | The skill states limits, requires non-empty limitations, forbids an overall security score, and says prompt instructions are not a boundary. It avoids claiming that a test proves security. |

## Method and Reference Check

- OWASP LLM Top 10 2026 mappings list all ten items, including LLM06 to LLM10
  verified on 2026-12-15. The 2025 rename and rank changes are noted.
- OWASP Agentic Top 10 2026 mappings list ASI01 to ASI10 with names verified on
  2026-12-15.
- MITRE ATLAS reference records the 2026.10 data release and the verified
  `AML.T0051` LLM Prompt Injection family. Other technique IDs must be checked
  on the live ATLAS site before publication.
- NIST AI 100-2 E2025 is still listed as final. NIST SP 2400-102 E2026 is still
  an initial public draft, published 2026-11-09 with comments open to
  2026-12-18. The draft status is stated in the guide and references.
- Fixtures cover all 8 required categories with 15 cases.

## Required Before Beta or Stable

- [ ] Independent misuse review by a named safety and security reviewer.
- [ ] Domain review by a named security reviewer.
- [ ] Check ATLAS technique IDs against the live site for any mapping table.
- [ ] Run fixtures in at least two agent runtimes with a designed number of
  repeats. Record in `docs/compatibility/README.md`.
- [ ] Replace author self-check with signed review records.
