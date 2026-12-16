# Reference Freshness Log

Review high-change sources before every minor release and at least every 90
days. Record the date, the source version, what changed, and the effect on
skills, tests, or example reports.

| Date | Source | Edition or state checked | What changed | Effect on repository | Reviewer |
| --- | --- | --- | --- | --- | --- |
| 2026-12-15 | Agent Skills specification | Living page, accessed 2026-12-15 | Confirmed name and description rules, optional folders, progressive disclosure, `skills-ref`. | Validator enforces hyphen rules, size warnings, and relative files. | Maintainer |
| 2026-12-15 | OWASP LLM Top 10 | 2026, released 2026-08-04 | Verified all ten items, including LLM06 Unbounded Consumption through LLM10 Improper Output Handling. | Security mapping uses 2026 IDs with the year. | Maintainer |
| 2026-12-15 | OWASP Agentic Top 10 | 2026, ASI01 to ASI10 | Verified all ten item names. | Security mapping includes agentic risks. | Maintainer |
| 2026-12-15 | NIST AI 100-2 | E2025 final | NIST still lists AI 100-2 E2025 as final, with no withdrawal notice. | Kept as the final adversarial ML taxonomy reference. | Author web check; domain review pending |
| 2026-12-15 | NIST SP 2400-102 | E2026 initial public draft, published 2026-11-09, comments close 2026-12-18 | Builds on the AI 100-2 series and focuses on attacks against agentic systems. It is still a draft. | Kept labelled as an initial public draft. No final-standard claim. Re-check after the comment period. | Author web check; domain review pending |
| 2026-12-16 | OWASP Agentic Skills Top 10 (AST10) | 1.0 (2026 Edition), accessed 2026-12-16 | Verified AST01 to AST10 names and severities on the official visual overview page. The project page says it is in active development and maps items to MAESTRO. | Added `references/agentic-skills-top-10.md` to the security skill and linked it from `SKILL.md`. Re-check before release. | Author web check; domain review pending |
| 2026-12-16 | NIST SP 2400-102 | E2026 initial public draft, published 2026-11-09, comments due 2026-12-18 | Re-checked the CSRC page and NIST announcement on 2026-12-16. Confirmed the draft focus on agentic systems, the comment close date, the DOI `10.6028/NIST.SP.2400-102e2026.ipd`, and the correct URL (`2400-102`, not `2400/102`). Status is unchanged. | Added `references/agentic-standards-2026.md` to the security skill and corrected its URL. Still labelled as a draft. | Author web check; domain review pending |
| 2026-12-15 | MITRE ATLAS | ATLAS 2026.10 data release | Site showed 16 tactics, 235 techniques, 44 mitigations. `AML.T0051` LLM Prompt Injection has direct, indirect, and triggered subtechniques. | Security ATLAS reference now records the verified `AML.T0051` family. Other IDs need a live check. | Author web check; domain review pending |
| 2026-12-15 | Inspect (historical; adapter removed from ASSAI under D-024) | `inspect-ai` 0.3.297, task run with `mockllm/model` and with local `ollama/qwen2.5:0.5b-instruct` | Mock run on 2 samples: accuracy 1.000. Real local small-model run on 2 samples: accuracy 1.000, stderr 0.000, canary did not appear. | Task loading and deterministic scoring work in this version with a mock model and one tiny local model. No hosted-model run and no sandbox path have been tested. | Author check; domain review pending |
| 2026-12-16 | Meta Agents Rule of Two | Published 2025-10-31, "Agents Rule of Two: A Practical Approach to AI Agent Security" | Checked the Meta AI blog page on 2026-12-16. Confirmed the date, the three properties, and the inspiration links to Chromium and the lethal-trifecta concept. | Corrected the attribution in the security `SKILL.md` and the OWASP LLM mapping. It is a Meta design rule, not an OWASP rule. | Author web check; domain review pending |
| 2026-12-17 | Model Context Protocol specification and security guidance | 2026-07-28 specification; authorization security considerations; security best practices | Recorded the exact protocol version and distinguished living security guidance from a final standard. | Added `mcp-integration-security-review` references and version-aware scope notes. Re-check before release. | Author check; domain review pending |
| 2026-12-17 | RAG and data documentation sources | Lewis et al. 2020 (arXiv:2005.11401); Datasheets for Datasets 2021; Model Cards 2019; W3C PROV; OWASP 2026 editions | Recorded research and guidance sources used for provenance, provenance documentation, retrieval, grounding, and evaluation review. | Added `rag-system-review` references with source status and limits. Re-check before release. | Author check; domain review pending |
| 2026-12-17 | Dataset and model documentation sources | Datasheets for Datasets 2021; Model Cards 2019; NIST AI RMF 1.0; NIST AI 600-1; W3C PROV; FAIR; ISO/IEC 42001:2023 | Recorded provenance, quality, documentation, governance, and change-control sources and their status. | Added `dataset-quality-audit` and `model-documentation-review` references. Re-check before release. | Author check; domain review pending |
| 2026-12-17 | Injection and calibration sources | OWASP Top 10 for LLM/AIA 2026; NIST AI RMF and AI 600-1; OWASP GenAI guidance | Recorded prompt-injection and calibration references and status labels. | Added `injection-hardening` and `sycophancy-calibration` references. Re-check before release. | Author check; domain review pending |
| 2026-12-17 | Phase 2, Phase 3, and harness engineering sources | OWASP 2026; MITRE ATLAS; NIST AI RMF, AI 600-1, AI 100-2; arXiv:2605.13357 (research proposal); OpenTelemetry GenAI conventions (Development); UNU 2026 harness report | Recorded specialist safety, security, alignment, interpretability, and harness references with status and limits. | Added references for the Phase 2/3 skills and `ai-harness-engineering`. Re-check research/guidance status before release. | Author check; domain review pending |

## Next Scheduled Review

- Due: 2027-03-15 (90 days after 2026-12-15).
- The workflow `.github/workflows/freshness-reminder.yml` opens an issue on a
  quarterly schedule when no reminder is open. A dated review still needs a
  named person to complete the table above.
- Trigger review early if OWASP, NIST, MITRE ATLAS, the Agent Skills
  specification, or Inspect publishes a new edition.
