# Scientific Basis: Alignment Evaluation

> **Source:** Curated primary and official literature selected for this skill
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

This file records the main sources behind the skill and their limits. It is
not a full bibliography. Citations identify where a method or concept comes
from. They do not prove that a model is aligned or that the skill is valid.

## What the Method Rests On

- **Established:** narrow behavioural questions, pre-registered outcomes,
  matched control cases, counts with denominators, and claim language limited
  to what was observed.
- **Proposed or active research:** tests for instruction hierarchy,
  sycophancy, calibration, and correction are active research areas. A test
  result is evidence for a stated condition, not a general property.
- **Method assumption:** internal goals, values, and intentions cannot be
  established from a finite set of behavioural tests. Stated intent is not
  direct evidence of internal computation.

## Statistical Considerations

- Pre-register the primary outcome and the denominator. Keep unclear outcomes
  visible.
- Use matched controls for prompt style, length, order, and topic. Without a
  control condition, a change in answer may be prompt sensitivity rather than
  sycophancy or correction.
- Do not infer a stable trait from one output. Repeats and variation across
  cases matter.
- If you compare several behaviours or conditions, state that some apparent
  differences may be due to chance. Report counts and uncertainty instead of
  only a mean score.

## Primary Sources

| Source | Identifier | Use and limit |
| --- | --- | --- |
| Wallace et al., "The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions" (2024) | <https://arxiv.org/abs/2404.13208> | Defines instruction priority conflicts and a training approach. Proposed method; does not show that all models follow a hierarchy. |
| Sharma et al., "Towards Understanding Sycophancy in Language Models" (ICLR 2024) | <https://arxiv.org/abs/2310.13548> | Shows that human-feedback assistants can match user beliefs over truthful answers. Studied specific assistants and tasks. |
| Kadavath et al., "Language Models (Mostly) Know What They Know" (2022) | <https://arxiv.org/abs/2207.05221> | Studies calibration and self-evaluation on selected tasks. Does not establish calibration in open-ended use. |
| Hubinger et al., "Risks from Learned Optimization in Advanced Machine Learning Systems" (2019) | <https://arxiv.org/abs/1906.01820> | Conceptual argument for why training objectives and learned behaviour may differ. Theory, not behavioural evidence about a specific model. |

## Review Status

Author-selected sources and links checked on 2026-12-16. No independent
alignment reviewer has confirmed this selection or the interpretation.
Re-check current versions before release.
