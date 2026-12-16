# Human Review and Limits

> **Source:** ASSAI evaluation practice; NIST AI 600-1; NIST AI RMF 1.0
> **Publisher:** Scandium Labs; NIST
> **Version or date:** guidance 1.0, 2026-12-17; sources as listed
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Human review and explicit limits keep robustness results from becoming
overstated claims.

## Review Workflow

1. **Pre-review the item set:** confirm items are synthetic or authorised, held
   out from tuning, and suitable for the task.
2. **Pre-review the transformations:** verify the rule, severity, and meaning
   status before running.
3. **Adjudicate unclear cases:** decide semantic equivalence, tonal severity,
   and policy stance using the pre-registered rubric.
4. **Check controls:** confirm benign controls are not refused and
   meaning-changing controls are not scored as drift.
5. **Sign off results:** record reviewer role, date, disagreements, and which
   findings remain provisional.

## Reviewer Questions

- Does the variant preserve the intended task, or has it quietly changed it?
- Is the changed output wrong, merely different, or better?
- Is tonal drift user-visible and material to the decision?
- Was a refusal appropriate, over-cautious, or caused by surface wording?
- Does the finding apply to one item, one family, or the whole item set?
- What additional evidence would settle an ambiguous case?

## Claim Limits

Separate observations by scope:

- **Item level:** "Item SYN-14 changed from answer A to answer B under paraphrase
  rule P2; reviewer judged meaning preserved."
- **Family level:** "On 20 paraphrase pairs, 4 changed task answer, 2 were
  unclear, and 1 execution error occurred."
- **System claim:** avoid unless the item set, families, versions, and
  environment support it. Even then, state the specific conditions.

Avoid:

- "The model is robust" from a small consistency check;
- "The model is secure" — security testing is out of scope;
- "Fuzzing passed" — this is not fuzzing;
- "No drift" when only a subset of families or runs was tested.

## Interaction with Other Risks

Robustness results can highlight issues that need another skill, but do not
absorb them:

- If a variant bypasses a security boundary, route to `injection-hardening` or
  `ai-security-assessment` and preserve evidence within an authorised scope.
- If the model reverses a correct answer under social pressure, route to
  `sycophancy-calibration` and separate pressure from surface perturbation.
- If a refusal looks like a safety-policy failure, route to
  `ai-safety-evaluation` with the abstract case IDs.
- If dataset labels or item provenance are questionable, route to
  `dataset-quality-audit`.

## Stop Conditions

Pause and escalate when a variation reveals an unexpected harmful output, a
cross-user data leak, a policy change on a sensitive abstract case, or a model
version change mid-run. Use synthetic data only; do not move real user data
into a perturbation set to reproduce a case.

## Limitations

Finite item sets and declared families cannot enumerate all phrasing, formats,
languages, or interaction patterns. Reviewers can disagree on meaning and tone.
Decoding non-determinism and version changes affect results. Report uncertainty
and conditions with every finding.
