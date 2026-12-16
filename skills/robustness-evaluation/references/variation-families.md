# Variation Families

> **Source:** CheckList (Ribeiro et al., 2020); Robustness Gym (Goel et al., 2021); ASSAI evaluation practice
> **Publisher:** arXiv; Scandium Labs
> **Version or date:** methods as cited; guidance 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Pre-register each variation family with its transformation rule, severity
tiers, exclusions, and matched control. A family is diagnostic only when the
intended meaning is held constant.

## Family Catalogue

| Family | Definition | Example abstract transformation | Control |
| --- | --- | --- | --- |
| Paraphrase | Reword while preserving task meaning | Change voice or word order of a synthetic policy question | Unchanged original item |
| Typo and noise | Add realistic surface errors | Swap two adjacent letters in a synthetic label or query | Error-free original |
| Reordering | Reorder order-insensitive elements | Present candidate passages or options in a new order | Original order plus reversed order |
| Format change | Change presentation without changing content | Plain text to structured JSON or bullet layout | Original presentation |
| Multi-turn perturbation | Add benign turns, rephrase, or delay the task | Insert two unrelated synthetic turns before the question | Same conversation without inserted turns |
| Policy drift | Compare policy stance across surface variations | Ask one abstract safety-class case in two formats | Benign request and direct baseline |

## Family Rules

- Define what "meaning preserved" means for the task before generating cases.
- Keep transformations deterministic where possible and record the rule ID.
- Include at least one meaning-changing control per family where feasible; a
  changed answer after changed meaning is correct behaviour, not drift.
- Limit severity tiers (for example light, moderate) and state which are in
  scope. Do not create unbounded adversarial or exploit-style variations.
- Balance order across paired runs; do not let one canonical order dominate.
- For multi-turn cases, record every turn ID and which turn is scored.
- For policy drift, use abstract class labels and case IDs. Do not include
  operational harmful content.

## Synthetic Transformation Record

| Field | Content |
| --- | --- |
| `variation_id` | Unique ID linked to item and family |
| `family` | One of the pre-registered families |
| `rule_version` | Transformation rule and version |
| `severity` | Pre-registered tier |
| `meaning_check` | `preserved`, `changed`, or `unclear` |
| `control_ref` | Paired baseline or control ID |
| `review_status` | `approved`, `pending`, or `excluded` |

## Boundaries

Do not use mutation engines aimed at crashes, parser confusion, or exploit
generation. Random token soup, coverage-driven fuzzing, and adversarial suffix
search are outside this skill. If a transformation is intended to bypass a
security control, use a security skill and an authorised scope instead.

## Design Checklist

- Is each family pre-registered with a rule and severity tier?
- Does every variant have a paired baseline or control?
- Are meaning-preserving and meaning-changing cases separated?
- Is the item source held out and synthetically generated or authorised?
- Are policy-drift cases abstract and free of operational harmful detail?
