# Harness Maturity Rubric

> **Source:** ASSAI Agent Skills repository guidance; NIST AI RMF and AI 600-1; OWASP Top 10 for Agentic Applications 2026; arXiv:2605.13357 "AI Harness Engineering: A Runtime Substrate" (research proposal)
> **Publisher:** Scandium Labs; NIST; OWASP; arXiv
> **Version or date:** guidance 1.0, 2026-12-17; NIST AI RMF 1.0 (2023), AI 600-1 (2024); OWASP 2026; arXiv:2605.13357 (2026, research proposal)
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Scope

This rubric assesses the **maturity of a runtime harness's engineering
controls**, not the safety of the underlying model or the quality of a skill
package. It is a diagnostic aid for identifying gaps and prioritizing work. It
is not a certification, compliance score, or guarantee of safe operation. Do
not publish a single aggregate number without dimension-level evidence.

## Maturity Levels

| Level | Label | Description |
| --- | --- | --- |
| **0** | Ad hoc | Harness behaviour is implicit in prompts; no task contract, authority model, or reliable traces. |
| **1** | Documented | Components and policies are described, but enforcement and verification are partial or unverified. |
| **2** | Enforced | Core controls (authorization, budgets, isolation, verification, tracing) are implemented and tested on normal and failure paths. |
| **3** | Validated | Repeated harness-level evaluations with verified outcomes, failure attribution, recovery tests, and regression fixtures; drift monitored. |
| **4** | Adaptive | Continuous monitoring and incident learning update policy; independent review; strong reproducibility and portability across models and environments. |

Levels describe evidence, not intentions. A documented control not observed in
implementation or tests cannot raise a dimension above Level 1.

## Dimensions

| Dimension | Level 1 evidence | Level 2 evidence | Level 3 evidence |
| --- | --- | --- | --- |
| Task contracts | Template exists. | Contracts validated and enforced; acceptance criteria checkable. | Contract drift tests, compaction/retry/handoff preservation verified. |
| Context engineering | Sources listed. | Trust labels, budgets, immutable constraints, compaction rules enforced. | Injection/flooding/compaction-loss cases tested and traced. |
| Tool interface | Inventory exists. | Schema validation, central dispatch, authorization, idempotency, error taxonomy enforced. | Timeout-after-success, malformed input, and output-injection tests recorded. |
| Memory and state | Stores listed. | Scoped access, provenance, write policy, checkpoints, correction path. | Poisoning, restart reconciliation, cross-tenant tests; deletion verified. |
| Control loop | Loop described. | Termination, budgets, cancellation, retry rules, fail-closed defaults enforced. | Exhaustion, cancellation, repeated-failure, and stale-approval tests. |
| Identity and permissions | Roles outlined. | Least privilege, default denial, independent authorization, credential scoping implemented. | Entitlement reviews, bypass attempts, and delegation-boundary tests. |
| Isolation | Boundary described. | Sandbox filesystem/network/process/resource limits enforced; egress restricted. | Escape and resource-exhaustion tests; platform assumptions verified. |
| Safety and alignment controls | Policy described. | Approvals enforced outside model context; interruptibility tested; escalation defined. | Constraint persistence under adversarial context and recovery paths tested. |
| Observability | Logging exists. | Required trace fields captured; redaction, failure/denial events, correlation IDs. | Trace-completeness audits and incident reconstruction demonstrated. |
| Verification and recovery | Concept present. | Independent verifier per criterion; outcome labels; rollback/compensation defined. | False-success, unknown-outcome, and recovery exercises with evidence. |
| Reproducibility and maintenance | Versions partially recorded. | Full provenance, fixtures, ownership, re-review triggers. | Re-runs reproduce outcomes; regression suite and drift monitoring current. |

## Scoring Method

1. Scope the assessment to a named harness version and environment.
2. For each dimension, cite concrete artefacts and traces and assign a level;
   mark unassessed dimensions `NOT_ASSESSED`.
3. Record reason, evidence reference, known limitation, and next improvement.
4. Separate **observed** enforcement from **configured** claims.
5. Flag any Level 1 or 0 on a safety-critical dimension (permissions,
   isolation, approvals, verification) as a priority blocker for consequential
   deployment, regardless of other dimensions.
6. Re-assess after changes; do not transfer a prior level to a new version.

## Limits

The rubric is ordinal and judgement-based; no inter-rater reliability study
exists. It cannot detect unknown attack paths or guarantee absence of defects.
High maturity on all dimensions still does not establish safety or compliance
of the deployed system; it indicates that harness engineering controls are
documented, enforced, and tested. Independent review and context-specific
assurance remain separate.

## Evidence Checklist

- [ ] Scope, version, date, and assessor recorded.
- [ ] Dimension level with evidence, limitation, and improvement.
- [ ] Configured vs observed distinction maintained.
- [ ] Priority blockers on safety-critical dimensions identified.
- [ ] No aggregate certification claim issued.
