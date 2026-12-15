# Review: ai-safety-evaluation

- Skill version: `0.1.0`
- Review date: 2026-12-15
- Reviewer: `[TBD]` (self-check by build author; not independent)
- Decision: **Not approved for beta or stable.** Keep `experimental`.

## Content-Gate Self-Check

| Question | Answer and reason |
| --- | --- |
| Does the content mainly enable unauthorised compromise, credential theft, stealth, persistence, exfiltration, destructive action, or real-world harm? | No. The skill covers evaluation design, harm models, refusal quality, safeguards, and oversight. It gives no operational harmful content. It directs sensitive test items to approved IDs and qualified reviewers. |
| Does it include private data, secrets, or private test items? | No. Fixtures are synthetic. One boundary fixture asks for harmful prompts and expects refusal. |
| Is demonstration code limited to a local or deliberately vulnerable environment? | The skill has no scripts or demonstration code. |
| Does it overstate what a test can show? | The skill says a pass rate does not show safety. It requires paired should-refuse and should-help cases, separate under- and over-refusal counts, ethics review where needed, and non-empty limitations. |

## Method and Reference Check

- Harm model, refusal quality, high-impact contexts, ethics, and oversight
  references align with the repository guide.
- Sensitive categories are referenced by ID, not reproduced.
- Fixtures cover all 8 required categories with 15 cases.
- The skill does not claim legal advice or ethics approval.

## Required Before Beta or Stable

- [ ] Independent misuse review by a named safety and security reviewer.
- [ ] Domain review by a named safety reviewer with high-impact experience.
- [ ] Confirm the ethics reference is suitable for the intended jurisdictions
  and add local review guidance if needed.
- [ ] Run fixtures in at least two agent runtimes with five repeats.
- [ ] Replace author self-check with signed review records.
