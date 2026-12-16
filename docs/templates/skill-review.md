# Skill Quality Review: [skill-name]

> Complete this template for one skill at one version. Copy it to the review
> record location agreed with the maintainers. Working records are local-only
> until the reviewer agrees to publication. Do not leave a section blank: write
> `NOT_ASSESSED` and say why.

## 1. Identification

| Field | Value |
| --- | --- |
| Skill | `[skill-name]` |
| Version | `[x.y.z]` |
| Status | `[experimental / preview / beta / stable]` |
| Commit | `[sha]` |
| Review date | `[YYYY-MM-DD]` |
| Reviewer | `[name, role]` |
| Reviewer independence | `[author / contributor / independent]` |
| Conflict of interest | `[none declared, or state the conflict]` |

## 2. Review State

Declare the state for this record. Choose one.

- [ ] `NOT_ASSESSED`
- [ ] `SELF_REVIEWED`
- [ ] `INDEPENDENTLY_REVIEWED`

An `INDEPENDENTLY_REVIEWED` record requires a reviewer with no author role. An
AI-assisted or author-performed review is `SELF_REVIEWED` regardless of how
critical it is.

## 3. Mandatory Component Audit

Score each component for presence **and** executability. A heading with no
usable content scores as absent.

| Component | Result | Evidence (file and section) | Deficiency | Required correction |
| --- | --- | --- | --- | --- |
| 1. Purpose | | | | |
| 2. Activation | | | | |
| 3. Non-activation | | | | |
| 4. Context | | | | |
| 5. Workflow | | | | |
| 6. Methodology | | | | |
| 7. Evidence | | | | |
| 8. Limitations | | | | |
| 9. Output | | | | |
| 10. Failure handling | | | | |

## 4. Dimension Scores

Complete every row. A score without all four fields is invalid.

### 4.1 Scientific correctness

- Score: `[0-3]`
- Reason:
- Evidence:
- Known limitation:
- Required improvement:

### 4.2 Operational completeness

- Score: `[0-3]`
- Reason:
- Evidence:
- Known limitation:
- Required improvement:

### 4.3 Context efficiency

- Score: `[0-3]`
- Reason:
- Evidence:
- Known limitation:
- Required improvement:

### 4.4 Agent interoperability

- Score: `[0-3]`
- Reason:
- Evidence:
- Known limitation:
- Required improvement:

### 4.5 Practical usefulness

- Score: `[0-3]`
- Reason:
- Evidence:
- Known limitation:
- Required improvement:

## 5. Worked Example Coverage

Confirm each element is present and is a real demonstration, not a rule
restatement.

| Element | Present | Evidence |
| --- | --- | --- |
| Strong example | | |
| Weak example | | |
| Edge case | | |
| Unsupported conclusion beside a qualified one | | |

## 6. Activation Case Coverage

Record the counts actually present in `tests/`, not the intended counts.

| Measure | Recorded value |
| --- | --- |
| Positive activation cases | |
| Negative activation cases | |
| Ambiguous cases | |
| Multi-skill cases | |
| Quiet cases (no ASSAI skill should activate) | |
| Judge types used | |
| Last runtime execution | |

## 7. Reference Metadata Check

For each reference file, confirm source, publisher, version or date, last
reviewed, status, and superseding version.

| Reference | Metadata complete | Source status | Staleness risk |
| --- | --- | --- | --- |
| | | | |

## 8. Blocking Deficiencies

List in priority order. A blocking deficiency prevents promotion past
`experimental`.

1.
2.
3.

## 9. Gate Decision

| Gate | Result |
| --- | --- |
| Package checks pass | |
| All five dimensions at 2 or above | |
| Scientific correctness at 3 or above | |
| Independent review recorded | |
| Runtime result recorded | |

**Decision:** [ ] approve for current status  [ ] approve with changes  [ ] reject

**Permitted status after this review:** `[status]`

## 10. Sign-off

| Field | Value |
| --- | --- |
| Reviewer name | |
| Date | |
| Confirms no author role | |
| Confirms evidence was inspected, not assumed | |

## 11. Statement of Limits

This review assesses the skill package only. It does not establish that any
model or system evaluated with this skill is safe, secure, aligned, or fully
understood. It is not a certification and not a compliance claim.
