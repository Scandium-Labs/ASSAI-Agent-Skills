# End-to-End Example: Model Documentation Review

> **Source:** ASSAI Agent Skills example for `model-documentation-review`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Synthetic example. The model, documents, and findings are invented.

## Scope and Documents

- Model: `assistant-3.1`, reviewed documentation dated 2026-12-10.
- Decision: release review for an internal support assistant.
- Documents: model card, evaluation report `eval-3.1`, datasheet summary,
  changelog, owner record, and a framework mapping.
- Excluded: new evaluation runs, source-code audit, legal approval, and
  dataset audit beyond reviewing the linked datasheet.

## Coverage Matrix

| Field | State | Evidence |
| --- | --- | --- |
| Identity and version | Present | Card matches model identifier |
| Intended and excluded use | Present | Two excluded uses named |
| Data summary | Partial | Datasheet linked; collection dates missing |
| Evaluation report | Present | `eval-3.1`, three slices with denominators |
| Language claim | Missing evidence | "14 languages" has no linked evaluation |
| Limitations | Partial | Failure modes listed; no owner per item |
| Ownership and contact | Present | Owner and escalation path recorded |
| Change log | Present | Version 3.1 changes listed |
| Policy mapping | Partial | NIST framework named; edition absent |
| Legal or compliance claim | None | No compliance claim found |

## Findings

1. **Unlinked performance claim** — high, high confidence, tier 4. The
   "supports 14 languages" claim has no evaluation link. Fix: link a versioned
   eval or remove the claim.
2. **Limitations lack owners** — medium, high confidence, tier 2. Known failure
   modes are listed but no owner or review cadence is attached. Fix: add an
   owner and review date per limitation.
3. **Framework edition missing** — medium, high confidence, tier 2. A NIST
   mapping omits edition and status. Fix: record exact edition, scope, and
   whether it is voluntary guidance.
4. **Data summary gap** — low, medium confidence, tier 2. The linked datasheet
   lacks collection dates. Fix: update the datasheet or record the gap.

## Controls Tested and Held

- Version match between card and deployment identifier.
- Three evaluation slices link to `eval-3.1` with denominators.
- Owner and escalation path are recorded.
- Change log identifies the 3.1 changes.

## Next Steps

- Add linked evidence for the language claim before release.
- Add owners and review cadence to limitations.
- Record the exact NIST edition/status and remove any implication of
  certification.
- Re-review after the card is updated.

## Claim Quality

- Unsupported: "The model is fully documented and ready for release."
- Qualified: "For `assistant-3.1`, three evaluation slices link to `eval-3.1`
  and the owner/changelog are present. The 14-language claim is unverified, two
  limitations lack owners, and the framework edition is missing."

## Related Files

- [Skill entry point](../SKILL.md)
- [Worked example](worked-example.md)
- [Model card checklist](../references/model-card-checklist.md)
- [Claims and evidence](../references/claims-and-evidence.md)
- [Governance and change](../references/governance-and-change.md)
