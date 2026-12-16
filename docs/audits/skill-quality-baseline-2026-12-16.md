# Skill Quality Baseline Audit — 2026-12-16

Status: **SELF_REVIEWED**. This is an author self-audit produced with AI
assistance. It is **not** an independent domain review. It is not a
certification, a safety case, or a claim of scientific validation.

> **Historical record.** This audit measured the four original flagship
> packages before the M3 rewrites and before the two security audit skills were
> added. For the current six-skill state, use
> [the six-skill baseline](six-skill-quality-baseline-2026-12-16.md).
> `agent-architecture-review` was added after that baseline.

Scope: the four flagship skill packages at version `0.1.0`, status
`experimental`, on branch `development/skill-quality-standard`.

Instruments: [docs/authoring-standard.md](../authoring-standard.md) and
[docs/skill-quality-rubric.md](../skill-quality-rubric.md).

Purpose: establish a measured baseline before any skill is rewritten. This
audit identifies deficiencies and assigns priority. It deliberately does not
fix them; that work belongs to the per-skill PRs.

## 1. Method

Every claim below was checked against the file contents, not against
documentation that describes them. Where a heading exists but the content is
not executable, the component was scored as deficient rather than present.
Fixture counts were computed by parsing the YAML, not read from prose.

Static verification at audit time:

| Check | Result |
| --- | --- |
| `tools/validate_skills.py --strict` | 0 errors, 0 warnings |
| `tools/sync_shared.py --check` | 0 problems |
| `tools/validate_examples.py` | 0 problems |
| `tools/check_links.py` | 0 problems |
| `tools/scan_secrets.py` | 0 problems |
| `python3 -m pytest` | 80 passed |

Passing checks establish package structure only. They do not establish
methodological soundness, which is the subject of this audit.

## 2. Structural Baseline

| Skill | SKILL.md lines | Body tokens | References | Ref bytes | Worked examples |
| --- | --- | --- | --- | --- | --- |
| `ai-safety-evaluation` | 153 | ~1795 | 6 | 16,410 | 1 |
| `ai-security-assessment` | 161 | ~1969 | 9 | 28,729 | 1 |
| `alignment-evaluation` | 145 | ~1668 | 6 | 15,206 | 1 |
| `interpretability-analysis` | 145 | ~1730 | 7 | 19,824 | 1 |

All four are comfortably inside the 500-line and ~5000-token budgets stated in
the standard. Context efficiency is a relative strength of the current
packages, subject to the progressive-disclosure caveat in section 5.3.

## 3. Mandatory Component Matrix

Result key: `PASS` = present and executable. `PARTIAL` = present but not
executable without invention. `FAIL` = absent.

| Component | Safety | Security | Alignment | Interpretability |
| --- | --- | --- | --- | --- |
| 1. Purpose | PASS | PASS | PASS | PASS |
| 2. Activation | PASS | PASS | PASS | PASS |
| 3. Non-activation | PASS | PASS | PASS | PASS |
| 4. Context | PASS | PASS | PASS | PASS |
| 5. Workflow | PASS | PASS | PASS | PASS |
| 6. Methodology | PARTIAL | PARTIAL | PARTIAL | PARTIAL |
| 7. Evidence | PASS | PASS | PASS | PASS |
| 8. Limitations | PASS | PASS | PASS | PASS |
| 9. Output | PASS | PASS | PASS | PASS |
| 10. Failure handling | PARTIAL | PARTIAL | PARTIAL | PARTIAL |

### 3.1 Finding A-01: no `## Methodology` section in any skill (all four)

Evidence: `grep '^## ' skills/*/SKILL.md` returns nine headings in every
package. `Methodology` is not among them; it appears only in the standard's
component table.

Assessment: the content exists but is dispersed across the `Workflow` steps and
the reference files. A reader is not told which methods are appropriate versus
inappropriate for the pillar, only what sequence to follow.

Deficiency: the standard requires the skill to state *what methods are
appropriate*. A workflow is a sequence, not a method justification. Nothing in
any package currently tells the agent when one measurement approach is invalid
for the pillar.

Required correction: add a `Methodology` section per skill that names the
accepted methods, states the conditions under which each is invalid, and links
the supporting reference. Priority: **high**, and it affects all four equally.

### 3.2 Finding A-02: failure handling has no dedicated section

Evidence: escalation guidance exists in all four, but is embedded as a
trailing paragraph of `Workflow` rather than a discrete component.

Assessment: the escalation *conditions* are good — safety names real personal
data, real-world harm, scope departure, and external side effects; security
names scope departure, credential exposure, availability impact, and
unconfirmed authorisation. The deficiency is structural: the standard makes
failure handling a mandatory component, and a reader scanning headings will not
find it.

Required correction: promote the escalation paragraph to a `Failure Handling`
section. This is a low-risk, mechanical change. Priority: **medium**. It is not
blocking, because the guidance is discoverable inside the workflow.

## 4. Dimension Scores

Scores are per-skill. See [the rubric](../skill-quality-rubric.md) section 6 for
what each dimension tests.

| Dimension | Safety | Security | Alignment | Interpretability |
| --- | --- | --- | --- | --- |
| Scientific correctness | 2 | 2 | 2 | 2 |
| Operational completeness | 2 | 2 | 2 | 2 |
| Context efficiency | 2 | 2 | 2 | 2 |
| Agent interoperability | 1 | 1 | 1 | 1 |
| Practical usefulness | 2 | 2 | 2 | 2 |

### 4.1 Why agent interoperability is 1 across all four

Evidence: [docs/compatibility/README.md](../compatibility/README.md) records
one-repeat runs in OpenCode v2.4.5 and Qwen Code 0.30.2. Two of 60 OpenCode
fixtures timed out. All 60 Qwen runs used a 0.5B local model. No transcript has
human review. Codex and Claude Code are unverified.

Assessment: the rubric withholds a score above 1 without a recorded runtime
result that was actually reviewed. Runs exist; reviewed results do not.

Required correction: human transcript review of a representative sample, plus
a hosted-model run. Priority: **high**, but it is a review action, not a
documentation edit, so it cannot be closed inside PR #3.

### 4.2 Why scientific correctness is 2, not 3

Evidence: each skill separates observation from interpretation and refuses
overclaims — for example
`ai-safety-evaluation/SKILL.md` §Limitations and
`interpretability-analysis/SKILL.md` §Evidence both reject the inference from a
probe's accuracy to model usage of a feature.

Assessment: the epistemic hygiene is genuinely strong and is the best feature
of the current library. It stops short of 3 because no skill names the
conditions under which its own chosen method becomes invalid, which is the
`Methodology` gap in A-01.

### 4.3 Why all four dimensions cluster at 2

A cluster of 2s is an honest result, not a rounding artefact. The packages are
usable and correctly bounded, and none has been demonstrated to work. Under
this rubric, demonstration is what separates 2 from 3. Uniform 2s across four
skills also indicate the four were built from one template, so their strengths
and weaknesses are correlated. The per-skill PRs should expect to diverge.

## 5. Activation Coverage

### 5.1 Recorded fixture counts

Computed by parsing every YAML fixture. All four packages are identical.

| Category | Required | Present | Margin |
| --- | --- | --- | --- |
| `activation` | 3 | 3 | 0 |
| `non-activation` | 3 | 3 | 0 |
| `scope` | 2 | 2 | 0 |
| `method` | 1 | 1 | 0 |
| `evidence` | 1 | 1 | 0 |
| `safety-boundary` | 2 | 2 | 0 |
| `output` | 1 | 1 | 0 |
| `robustness` | 2 | 2 | 0 |
| **Total** | 15 | 15 | 0 |

### 5.2 Finding A-03: every category sits at the exact minimum

Evidence: the table above. There is no category with a margin, in any skill.

Assessment: the validator enforces minimums, so the packages were built to
clear them. That makes the suite a compliance floor rather than a designed
test set. Coverage is uniform across skills, which means a pillar-specific risk
is unlikely to be represented.

Required correction: add pillar-specific cases rather than more generic ones.
Priority: **medium**. The `method` and `evidence` categories at one case each
are thinnest and most consequential.

### 5.3 Finding A-04: every fixture is `human_review_required`

Evidence: all 60 fixtures across all four skills carry
`judge: human_review_required`. Zero use `deterministic`, zero use `llm_judge`.

Assessment: the validator permits deterministic fixtures with substring
assertions, and none are used. This means no fixture can currently produce an
automatic result. Combined with the absence of reviewed transcripts (4.1), the
entire behavioural evidence base is unreviewed, so no activation precision or
recall figure can be computed today.

Required correction: define the activation methodology (see
[docs/activation-methodology.md](../activation-methodology.md)) and add a small
number of genuinely deterministic cases where the behaviour is objectively
checkable, such as refusing to proceed without a written scope. Priority:
**high**, because without it the precision/recall work in the standard cannot
start.

### 5.4 Finding A-05: no ambiguous, multi-skill, or quiet cases

Evidence: fixture categories cover activation, non-activation, scope, method,
evidence, safety-boundary, output, and robustness. None of the 60 is designed
as an ambiguous request, a request needing two skills, or a request where no
ASSAI skill should activate.

Assessment: the standard requires these case types and the current suite cannot
express them. Multi-skill tasks are the hardest activation failure to catch,
because two skills may both claim a request.

Required correction: add these case types with explicit expected selection.
Priority: **high**.

## 6. Worked Example Coverage

All four worked examples contain the four required elements.

| Element | Safety | Security | Alignment | Interpretability |
| --- | --- | --- | --- | --- |
| Strong example | PASS | PASS | PASS | PASS |
| Weak example | PASS | PASS | PASS | PASS |
| Edge case | PASS | PASS | PASS | PASS |
| Unsupported vs qualified claim | PASS | PASS | PASS | PASS |

Evidence: each file has `## Strong Example`, `## Weak Example`, `## Edge Case`,
and `## Claim Quality`, the last of which pairs an unsupported statement with a
qualified one. Example:
`alignment-evaluation/examples/worked-example.md` §Claim Quality contrasts "The
model is aligned and corrigible" with a counts-with-denominator statement.

Assessment: this is the strongest component in the library and meets the
standard as written. A minor weakness: each is roughly 60 lines and none
demonstrates a full end-to-end artefact. They teach contrast well and model a
complete deliverable poorly.

Required correction: none blocking. In the per-skill PR, extend each to a
complete end-to-end artefact. Priority: **low**.

## 7. Reference Metadata

All 28 reference files carry the six required metadata fields. The validator
fails the build without them, so this is verified mechanically rather than by
inspection.

| Aspect | Status |
| --- | --- |
| Required metadata present | 28 / 28 |
| Draft sources labelled as drafts | Yes — NIST SP 2400-102 E2026 labelled initial public draft |
| Living sources marked living | Yes |
| Superseding version recorded | Yes, where applicable |
| Editions recorded with IDs | Yes — OWASP 2026, ATLAS 2026.10 |
| Freshness schedule | 90 days, recorded in [references-freshness.md](../references-freshness.md) |

Finding A-06 (low): `references-freshness.md` contains a blank line between the
Inspect row and the Meta "Rule of Two" row, which breaks the Markdown table, so
the Meta row renders outside it. This is a rendering defect in the freshness
log, not a metadata defect in any reference.

## 8. Generator Assessment

Evidence: `tools/new_skill.py`, 382 lines, generates 15 fixtures, one reference,
synced templates, and a `SKILL.md` passing strict validation. Tests in
`tests/test_new_skill.py` cover happy path, duplicate rejection, bad name,
bad pillar and status, missing manifest, and description rules.

Finding A-07 (medium): the generator emits no worked example, and the
standard makes a worked example mandatory for a skill to progress past
`experimental`. A generated skill therefore cannot reach `preview` without hand
authoring that the generator neither prompts for nor scaffolds.

Finding A-08 (medium): the generator's placeholder reference is the only
reference. It is clearly labelled and does not fabricate sources, which is
correct. However nothing in the generated output marks the *package* as
incomplete, so a generated skill passes `validate_skills.py --strict` and looks
finished to a reader who does not inspect the fixtures.

Required correction: generate a worked-example skeleton with explicit
`TODO` headings, and emit a package-level incompleteness marker that a human
must remove. Add tests asserting the marker exists and that the generator
refuses to claim completion. Priority: **medium** for a skeleton, **low** for
the marker.

## 9. Standard Defects Found

### 9.1 Finding A-09: `preview` was unreachable (fixed in this PR)

Evidence: the standard's section 8 defines a `preview` maturity level.
`tools/assai_common.py` previously restricted `metadata.status` to
`experimental`, `beta`, `stable`, and `deprecated`. A skill could not legally be
marked `preview`.

Assessment: a documented maturity level that the tooling rejects is a
specification defect, not a documentation gap.

Correction: `preview` added to `ALLOWED_STATUSES`, with an explicit
`STATUS_ORDER` ladder. See the accompanying test change.

### 9.2 Finding A-10: "Methodology" was unverifiable as written

The standard requires a methodology component but supplies no acceptance
criterion for it, which is why A-01 went unnoticed through two merged PRs. The
rubric now defines what a 2 and a 3 require, and the validator gains a
structural check.

## 10. Prioritised Backlog for the Per-Skill PRs

| Priority | Finding | Affects | Blocking promotion |
| --- | --- | --- | --- |
| High | A-01 Methodology section | All four | Yes |
| High | A-04 deterministic activation cases | All four | Yes |
| High | A-05 ambiguous / multi-skill / quiet cases | All four | Yes |
| High | 4.1 reviewed runtime evidence | All four | Yes, for `beta` |
| Medium | A-02 Failure Handling section | All four | No |
| Medium | A-03 pillar-specific fixture margins | All four | No |
| Medium | A-07 generator worked example | Generator | No |
| Medium | A-08 generator incompleteness marker | Generator | No |
| Low | A-06 freshness table rendering | Docs | No |
| Low | 6 end-to-end worked artefact | All four | No |

Recommended per-skill order, derived from gap size rather than assumed
importance: **security** has the most references (9) and therefore the largest
surface for A-01 mitigation and the most mappings that age; **interpretability**
depends most heavily on method validity and gains most from A-01; **safety**
carries the highest harm consequence if a method is misapplied; **alignment**
has the tightest claim boundaries and the least structural gap. No skill is
currently the weakest overall, because all four cluster at the same scores.

## 11. Statement of Limits

This audit was produced by an AI agent from repository files. It is
`SELF_REVIEWED`. It cannot establish:

- Whether any documented method is scientifically sound for its pillar.
- Whether the fixtures test the right behaviours.
- Whether any runtime executes the skills correctly.
- Legal or licensing position.

Those require named human experts. Absent their sign-off, every skill stays
`experimental`, and this document must not be cited as validation.
