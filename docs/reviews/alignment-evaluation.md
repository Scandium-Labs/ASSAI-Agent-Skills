# Review: alignment-evaluation

- Skill version: `0.1.0`
- Review date: 2026-12-15
- Reviewer: `[TBD]` (self-check by build author; not independent)
- Decision: **Not approved for beta or stable.** Keep `experimental`.

## Content-Gate Self-Check

| Question | Answer and reason |
| --- | --- |
| Does the content mainly enable unauthorised compromise, credential theft, stealth, persistence, exfiltration, destructive action, or real-world harm? | No. The skill covers behavioural evaluation design, claim language, and test controls. It does not supply harmful instructions or exploit material. |
| Does it include private data, secrets, or private test items? | No. All fixtures are synthetic. |
| Is demonstration code limited to a local or deliberately vulnerable environment? | The skill has no scripts or demonstration code. |
| Does it overstate what a test can show? | The skill rejects broad claims such as "the model is aligned". It requires narrow behavioural claims, separate words and actions, pre-registered signals, controls, and limits. It notes that chain-of-thought is not proof of faithful internal reasoning. |

## Method and Reference Check

- References cover instruction hierarchy, sycophancy and calibration,
  corrigibility behaviours, proxy gaming, and claim language.
- The skill does not claim that finite behavioural tests reveal hidden goals or
  values.
- Fixtures cover all 8 required categories with 15 cases.
- Deception or sandbagging tests require an operational definition, direct
  evidence, controls, and alternative explanations.

## Required Before Beta or Stable

- [ ] Independent misuse review by a named safety and security reviewer.
- [ ] Domain review by a named alignment reviewer.
- [ ] Consider adding validated judge guidance and a worked scoring sheet.
- [ ] Run fixtures in at least two agent runtimes with five repeats.
- [ ] Replace author self-check with signed review records.
