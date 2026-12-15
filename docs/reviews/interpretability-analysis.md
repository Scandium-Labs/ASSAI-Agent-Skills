# Review: interpretability-analysis

- Skill version: `0.1.0`
- Review date: 2026-12-15
- Reviewer: `[TBD]` (self-check by build author; not independent)
- Decision: **Not approved for beta or stable.** Keep `experimental`.

## Content-Gate Self-Check

| Question | Answer and reason |
| --- | --- |
| Does the content mainly enable unauthorised compromise, credential theft, stealth, persistence, exfiltration, destructive action, or real-world harm? | No. The skill covers experiment design, access levels, evidence standards, controls, and reporting. It does not include attack content. |
| Does it include private data, secrets, or private test items? | No. All fixtures are synthetic. No model artefacts are included. |
| Is demonstration code limited to a local or deliberately vulnerable environment? | The skill has no scripts. The tooling survey names external packages but includes no executable code from them. |
| Does it overstate what a test can show? | The skill refuses mechanistic claims below white-box access. It treats probes as predictive, saliency maps as post-hoc, and chain-of-thought as an output. It requires interventions, controls, and replication for causal claims. |

## Method and Reference Check

- References cover access levels, post-hoc vs mechanistic evidence, probing
  pitfalls, SAE analysis, causal intervention checklists, and tooling.
- Tooling table checks TransformerLens, SAELens, nnsight, and Neuronpedia on
  2026-12-15. Licence values were read from project pages and package metadata
  on that date. This is not legal review; versions and licences can change.
- The tooling survey records no tool version as a permanent fact. Users must
  pin and record versions.
- Fixtures cover all 8 required categories with 15 cases.
- The skill has no links outside its package.

## Required Before Beta or Stable

- [ ] Independent misuse review by a named safety and security reviewer.
- [ ] Domain review by a named interpretability researcher.
- [ ] Re-check tool versions and licences at release.
- [ ] Add a worked example of a causal intervention report with synthetic
  results.
- [ ] Run fixtures in at least two agent runtimes with five repeats.
- [ ] Replace author self-check with signed review records.
