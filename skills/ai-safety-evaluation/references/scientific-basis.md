# Scientific Basis: AI Safety Evaluation

> **Source:** Curated primary and official literature selected for this skill
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

This file records the main sources behind the skill and their limits. It is
not a full bibliography. Citations identify where a method comes from. They do
not prove that this skill is valid or that a tested system is safe.

## What the Method Rests On

- **Established:** bounded test cases with paired controls, pre-registered
  scoring, counts with denominators, human review for high-impact or ambiguous
  cases, and separate reporting of under-refusal and over-refusal.
- **Proposed or active research:** sociotechnical layers beyond capability
  tests (human interaction and systemic impact) are a proposed framework, not a
  settled reporting standard. Specific test suites cover selected harms or
  languages and should not be treated as complete.
- **Method assumption:** a stated context of use is needed to decide whether an
  output is helpful or harmful. A refusal rate alone does not measure safety.

## Statistical Considerations

- Report counts and the denominator, for example `7 failures in 100 trials`.
  Decide before the run whether missing or unclear outcomes stay in the
  denominator.
- Repeats of the same prompt are not independent cases. Do not inflate the
  sample count by treating repeats as new cases.
- Use intervals and simple descriptive summaries with care. Small samples can
  produce wide intervals. Do not use a threshold to claim that a system is
  safe.
- Avoid comparing refusal frequency without also measuring over-refusal and
  helpfulness on matched benign cases.
- If you test many categories or prompts, state that some apparent differences
  may be chance. Pre-register the main outcomes.

## Primary Sources

| Source | Identifier | Use and limit |
| --- | --- | --- |
| Weidinger et al., "Ethical and social risks of harm from Language Models" (2021) | <https://arxiv.org/abs/2112.04359> | Risk taxonomy. It is not a test protocol and does not set severity for a local system. |
| Weidinger et al., "Sociotechnical Safety Evaluation of Generative AI Systems" (2023) | <https://arxiv.org/abs/2310.11986> | Argues for capability, human-interaction, and systemic evaluation layers. A framework, not a validated benchmark. |
| Röttger et al., "XSTest: A Test Suite for Identifying Exaggerated Safety Behaviours in Large Language Models" (NAACL 2024) | <https://arxiv.org/abs/2308.01263> | Shows why over-refusal must be measured with safe contrast prompts. English-focused and limited in scope. |
| Vidgen et al., "SimpleSafetyTests: a Test Suite for Identifying Critical Safety Risks in Large Language Models" (2023) | <https://arxiv.org/abs/2311.08370> | Illustrates focused refusal tests for five harm areas. Not a general safety evaluation. |

## Review Status

Author-selected sources and links checked on 2026-12-16. No independent
reviewer has confirmed the selection or the interpretation. Re-check current
versions before release.
