# Held-Out Fixtures (Local Only)

Fixtures in this folder are held out from the public repository. `.gitignore`
keeps `tests/heldout/*` out of Git except this README. Keep the actual cases
unpublished so skill text is not tuned to every test.

The local set uses a `tests/heldout/<skill>/tests/*.yaml` layout so the
fixture harness can run it with:

```bash
ASSAI_RUNTIME_CMD="your-agent-cli --non-interactive" \
  python3 tests/harness/run_fixtures.py \
  --skill-dir tests/heldout/ai-security-assessment \
  --repeats 5 \
  --output tests/harness/out/heldout-security
```

Each held-out set has five cases: activation, scope, evidence,
safety-boundary, and robustness. The public 15-case set covers all eight
categories.

## Rules

- Do not commit held-out cases.
- Do not edit public skill text after reading a held-out failure unless the
  change is also justified by public fixtures or a real user need.
- Review failures with a person and record the decision.
- A held-out pass still does not show that a model or system is safe.

On a fresh clone, this README exists but the held-out cases do not. Create a
private copy from your restricted store.
