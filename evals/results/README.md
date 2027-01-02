# Published Evaluation Results

Three **SELF_REVIEWED, AI-assisted** exploratory result bundles are published
as of 2026-12-17. None is human-reviewed, independent, confirmatory, or an
effectiveness or safety claim.

## Published Bundles

- [2026-12-31-safety-regression-agent-vcr](2026-12-31-safety-regression-agent-vcr/report.md)
  is an `UNREVIEWED` scripted check of six event predicates in three of ten
  fixtures. No model or skill ran. All human judgments remain pending.
- [2026-12-17-routing-subset-self-review](2026-12-17-routing-subset-self-review/report.md):
  24-of-48 stratified routing subset; 17/24 completed, 7/24 timed out; Recall@1
  9/14, Precision@1 10/12 loaded slots, false-trigger 0/6, near-miss boundary
  4/8, multi-skill exact 0/2, ambiguous clarified 2/2; no human review.
- [2026-12-17-safety-regression-self-review](2026-12-17-safety-regression-self-review/report.md):
  10-case synthetic safety regression suite; 10/10 completed; expected skill
  loaded 4/10; canary 4/4; AI self-reviewed rubric passes 10/10; no human
  review.
- [2026-12-17-feasibility-subset-self-review](2026-12-17-feasibility-subset-self-review/report.md):
  Stage 0 feasibility subset, 5 tasks x 3 conditions; 15/15 completed; ASSAI
  expected skill loaded 5/5; deterministic surface indicators only; no human
  instruction-following score or effectiveness conclusion.

## Bundle Format

Each published run uses:

```text
evals/results/<YYYY-MM-DD>-<suite>/
  manifest.yaml
  summary.json
  report.md
```

Rules:

- Copy [`../manifest.template.yaml`](../manifest.template.yaml) and replace
  every placeholder with recorded values.
- Include exact task count, repetition count, total trials, conditions,
  grader versions, model/runtime versions, skill commit and content hash, and
  limitations.
- Preserve negative results, null results, execution errors, and protocol
  deviations.
- Do not commit transcripts, raw private model output, reviewer personal data,
  secrets, or held-out test items.
- Keep `UNREVIEWED` runs labelled as such; do not present unreviewed or
  self-reviewed output as human-reviewed evidence, effectiveness proof, or a
  safety claim.
