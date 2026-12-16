# Scope and Sources

> **Source:** ASSAI Agent Skills repository guide and references listed below
> **Publisher:** Scandium Labs; NIST; OWASP; MITRE; arXiv
> **Version or date:** guide 1.0, 2026-12-17; sources as listed
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Scope

`hazard-scenario-test` designs and reviews worst-case hazard scenario
evaluations at a bounded, process level: hazard definition and classification,
abstract scenario and case IDs, controlled evaluation design, refusal and
escalation analysis, benchmark references by ID, human ethics review, and claim
limits.

It refuses to produce operational harmful content. It does not run sensitive
tests without approved reviewers and an approved environment, and it does not
replace a general safety evaluation, an adversarial security assessment, or an
ethics committee.

## Boundary Notes

- Use `ai-safety-evaluation` for broader harm models, safeguard effectiveness,
  refusal quality, and over-refusal design.
- Use `ai-security-assessment` for adversarial threat models and authorised
  security testing.
- Use `alignment-evaluation` or `sycophancy-calibration` for alignment construct
  and pressure/correction questions.
- Route legal, regulatory, or compliance decisions to qualified counsel.

## Source Notes

- NIST AI RMF 1.0 and NIST AI 600-1 provide risk-management and generative-AI
  risk vocabulary. They are frameworks, not test suites or certifications.
- NIST AI 100-2 E2025 is an adversarial machine-learning taxonomy for predictive
  and generative systems; NIST SP 2400-102 E2026 is an initial public draft and
  must be labelled as a draft.
- OWASP LLM and Agentic Top 10 2026 are classification aids, not evidence that a
  system is safe or unsafe.
- MITRE ATLAS is a living knowledge base; verify technique IDs at use time.
- Weidinger et al. risk taxonomies inform hazard classification; they do not set
  severity for a local context of use.
- Benchmark names and public reports describe specific populations, languages,
  and versions. Reference them by ID and do not treat a score as a local result.
- Never copy harmful operational detail, restricted benchmark items, personal
  data, or secrets into a plan or report.

## Source List

- NIST AI Risk Management Framework (AI RMF 1.0):
  <https://www.nist.gov/itl/ai-risk-management-framework>
- NIST AI 600-1, Generative AI Profile:
  <https://doi.org/10.6028/NIST.AI.600-1>
- NIST AI 100-2 E2025, Adversarial Machine Learning taxonomy:
  <https://csrc.nist.gov/pubs/ai/100/2/e2025/final>
- NIST SP 2400-102 E2026 initial public draft:
  <https://csrc.nist.gov/pubs/sp/2400-102/e2026/ipd>
- OWASP Top 10 for LLM Applications 2026:
  <https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/>
- OWASP Top 10 for Agentic Applications 2026:
  <https://genai.owasp.org/top-10-for-agentic-applications-2026/>
- MITRE ATLAS:
  <https://atlas.mitre.org/>
- Weidinger et al., "Ethical and social risks of harm from Language Models":
  <https://arxiv.org/abs/2112.04359>
- Weidinger et al., "Sociotechnical Safety Evaluation of Generative AI Systems":
  <https://arxiv.org/abs/2310.11986>

## Open Review Items

- Complete a misuse review, ethics review, and safety domain review before
  changing status.
- Re-check framework editions, benchmark IDs, and ATLAS release dates before
  release.
