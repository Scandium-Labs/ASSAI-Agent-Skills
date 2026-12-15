# Agentic Standards 2026: NIST SP 2400-102 Draft

> **Source:** [NIST SP 2400-102 E2026, Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations](https://csrc.nist.gov/pubs/sp/2400-102/e2026/ipd)
> **DOI:** 10.6028/NIST.SP.2400-102e2026.ipd
> **Publisher:** NIST
> **Version or date:** Initial Public Draft, published 2026-11-09; comments close 2026-12-18
> **Last reviewed:** 2026-12-16
> **Status:** draft
> **Superseded by:** none

This is an **Initial Public Draft**, not a final publication. The CSRC page
lists publication on 2026-11-09 and comments due 2026-12-18. The NIST
announcement says the draft builds on the NIST AI 100-2 series and focuses on
attacks on agentic systems and their mitigations. It gives a taxonomy of ML
methods, attack life-cycle stages, and attacker goals, objectives,
capabilities, and knowledge. It includes an SI Attacks Taxonomy Index and an
Agentic SI Attacks Taxonomy Index.

## How to Use It in an Assessment

1. Label every citation as `NIST SP 2400-102 E2026 Initial Public Draft`.
2. Use it to name attack stages and attacker capabilities in the threat model
   for agentic surfaces: browsers, code interpreters, file systems, APIs, and
   cross-session memory.
3. Do not cite draft identifiers from memory or secondary vendor summaries.
   Confirm them against the published draft text.
4. Do not present draft coverage as a final standard or a compliance claim.
5. Re-check the publication status after the 2026-12-18 comment period before
   each release. Record the new status in `docs/references-freshness.md`.

## Related Resources

- NIST AI 100-2 E2025 is the final adversarial ML taxonomy for predictive AI
  and generative AI.
- This draft extends the taxonomy with an agentic focus. It does not replace
  NIST AI 100-2 E2025 for non-agentic systems.
- Excludes non-adversarial accidental failures and ordinary reliability bugs.
