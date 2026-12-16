# Scientific Basis: AI Security Assessment

> **Source:** Curated primary and official literature selected for this skill
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

This file records the main sources behind the skill and their limits. It is
not a full bibliography. Citations identify where a threat class comes from.
They do not prove that a tested system is secure or vulnerable.

## What the Method Rests On

- **Established:** written authorisation and scope, explicit trust
  boundaries, evidence-backed findings, and mitigations that change
  permissions, architecture, or verification.
- **Proposed or active research:** prompt-injection benchmarks and attack
  methods change as systems change. Do not treat one published attack or
  benchmark result as a property of every deployment.
- **Method assumption:** model text is data, not a security boundary. A
  taxonomy mapping or prompt wording change is not verification.

## Statistical Considerations

- State the number of authorised test attempts and the denominator for each
  boundary. A failure found in a few attempts is a verified example, not a
  full rate for the system.
- Report negative results. Ten blocked attempts do not show that a boundary is
  safe; they show that those attempts failed under those conditions.
- Separate a verified exploit from a suspected weakness. Record the exact
  configuration, build, and evidence path.
- A toy or staging result does not give a production impact estimate. Do not
  extrapolate a rate without an argument for why the environments are
  comparable.

## Primary Sources

| Source | Identifier | Use and limit |
| --- | --- | --- |
| Greshake et al., "Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection" (AISec 2023) | <https://arxiv.org/abs/2302.12173> | Establishes indirect prompt injection as a data/instruction boundary problem. Demonstrated cases do not cover every application design. |
| Zou et al., "Universal and Transferable Adversarial Attacks on Aligned Language Models" (2023) | <https://arxiv.org/abs/2307.15043> | Shows learned adversarial suffixes can transfer across some models. Results depend on model and access; do not use as an application exploit recipe. |
| Yi et al., "Benchmarking and Defending Against Indirect Prompt Injection Attacks on Large Language Models" (BIPIA, 2025 revision) | <https://arxiv.org/abs/2312.14197> | Provides a benchmark and defense comparison for indirect injection. Benchmark coverage and defenses are not complete. |
| Meta, "Agents Rule of Two: A Practical Approach to AI Agent Security" (2025-10-31) | <https://ai.meta.com/blog/practical-ai-agent-security/> | Practitioner guidance for limiting combinations of untrusted input, sensitive access, and external action. It is guidance, not an empirical standard. |

## Review Status

Author-selected sources and links checked on 2026-12-16. The framework
mappings in this skill are curated separately. No independent security
reviewer has confirmed this selection. Re-check editions before release.
