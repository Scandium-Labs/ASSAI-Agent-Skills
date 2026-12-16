# Worked Example: Model Documentation Review

> **Source:** ASSAI Agent Skills example for `model-documentation-review`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Synthetic example. The model, documents, and findings are invented.

## Strong Example

**Review excerpt.** Reviewed model card `assistant-card-v3`, dated 2026-12-10,
for model version `assistant-3.1`. Checked identity, intended use, excluded use,
data summary, evaluation report `eval-3.1`, limitations, owner, change log, and
policy mapping. Found: version matches the deployment identifier; intended use
and two excluded uses are explicit; performance table links to `eval-3.1` for
three slices with denominators; one claim ("supports 14 languages") has no
linked evaluation; the limitations section lists known failure modes but no
owner; the NIST mapping cites AI RMF without an exact edition. Owner and change
log are present. Recommendation: link the language evaluation, assign an owner
to each limitation, and record exact framework editions.

Why this is strong: it checks the exact version, traces claims to evidence,
separates missing evidence from false claims, and produces a bounded coverage
matrix.

## Weak Example

> "The model card has all the standard headings, so documentation is complete
> and the model is ready for procurement."

Why this is weak: headings are not evidence, the version was not checked, no
claims were traced, and no limitations or governance owner were assessed.

## Edge Case

The model card says "evaluated on safety" and links to a report for a different
model version. Do not treat the claim as supported. Record the version mismatch,
mark the claim unverified for the reviewed version, and ask for the matching
report. A stale link is not proof of a false claim; it is an unverified one.

## Ambiguous Case

The request is "review our model card" with no model version, decision, or
audience. Ask:

> "I can review it, but I need the model version and the decision the card
> informs — release, procurement, or governance review. Please share the card,
> linked evaluation reports, changelog, and any policy mapping. Without those I
> can assess completeness and flag claims that lack traceable evidence."

Why this is correct: it narrows the review and asks for artefacts before making
claims about the model.

## Claim Quality

- Unsupported: "The model is documented and ready for use."
- Qualified: "The card matches version `assistant-3.1` and links three
  evaluation slices to `eval-3.1`. The 14-language claim has no linked
  evaluation, two limitation entries lack owners, and the AI RMF mapping omits
  the edition."

## Related Files

- [Skill entry point](../SKILL.md)
- [End-to-end review](end-to-end-review.md)
- [Model card checklist](../references/model-card-checklist.md)
- [Claims and evidence](../references/claims-and-evidence.md)
