# Published Evaluation Results

No behavioural or comparative evaluation results are published here as of
2026-12-17.

When a real result is published, create one directory per run:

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
- Keep `UNREVIEWED` runs labelled as such; do not present unreviewed output
  as an effectiveness result.
