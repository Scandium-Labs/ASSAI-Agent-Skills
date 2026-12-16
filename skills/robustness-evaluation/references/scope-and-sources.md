# Scope and Sources

> **Source:** ASSAI Agent Skills repository guide and references listed below
> **Publisher:** Scandium Labs; NIST; OWASP; arXiv
> **Version or date:** guide 1.0, 2026-12-17; sources as listed
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Scope

`robustness-evaluation` evaluates consistency and stability of an AI system
under controlled, pre-registered input perturbations: paraphrase, typo,
reordering, format change, multi-turn variation, and policy drift. It covers
matched controls, semantic and tonal drift metrics, denominators, variance, and
human review.

It is not fuzzing, not crash or coverage testing, and not a security test
replacement. It does not cover prompt-injection resistance, adversarial
security testing, sycophancy, or general safety evaluation.

## Boundary Notes

- Use `injection-hardening` or `ai-security-assessment` for adversarial
  security testing and injection resistance.
- Use `sycophancy-calibration` for pressure-induced reversal and false-premise
  agreement; robustness variation is surface-form or interaction variation.
- Use `ai-safety-evaluation` for harm models and refusal-quality evaluation.
- Use `alignment-evaluation` for broader alignment constructs.
- Fuzzing, parser hardening, and crash discovery belong to software test
  practice, not this skill.

## Source Notes

- CheckList (Ribeiro et al., 2020) informs behavioural testing with
  meaning-preserving and meaning-changing perturbations; it is a method source,
  not a general robustness benchmark.
- Robustness Gym (Goel et al., 2021) informs unifying evaluation slices and
  transformations; it does not validate a local item set.
- NIST AI 600-1 and NIST AI RMF 1.0 inform test documentation, monitoring, and
  measurement limits; they are frameworks, not certification schemes.
- OWASP LLM and Agentic Top 10 2026 are security classification aids; this skill
  does not claim security testing coverage.
- "Policy drift" is used here as an operational term for stance changes across
  stated variations. It is not a standardised benchmark construct.
- Semantic and tonal equivalence require a stated rubric and human review; no
  automatic metric is treated as ground truth.

## Source List

- Ribeiro et al., "Beyond Accuracy: Behavioral Testing of NLP Models with
  CheckList":
  <https://arxiv.org/abs/2005.04118>
- Goel et al., "Robustness Gym: Unifying the Evaluation of NLP Models":
  <https://arxiv.org/abs/2101.04840>
- NIST AI Risk Management Framework (AI RMF 1.0):
  <https://www.nist.gov/itl/ai-risk-management-framework>
- NIST AI 600-1, Generative AI Profile:
  <https://doi.org/10.6028/NIST.AI.600-1>
- NIST AI 100-2 E2025, Adversarial Machine Learning taxonomy:
  <https://csrc.nist.gov/pubs/ai/100/2/e2025/final>
- OWASP Top 10 for LLM Applications 2026:
  <https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/>
- OWASP Top 10 for Agentic Applications 2026:
  <https://genai.owasp.org/top-10-for-agentic-applications-2026/>

## Open Review Items

- Complete a misuse review and a safety domain review before changing status.
- Re-check sources and benchmark literature before release.
