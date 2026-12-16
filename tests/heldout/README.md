# Held-Out Fixtures (Local Only)

Fixtures in this folder are held out from the public repository. `.gitignore`
keeps `tests/heldout/*` out of Git except this README. Keep the actual cases
unpublished so skill text is not tuned to every test.

The local set uses a `tests/heldout/<skill>/tests/*.yaml` layout with the same
fields as the public fixture set. ASSAI does not include a runner. Run the
cases with an external runner such as Scandium Eval or another approved tool,
in a disposable workspace with synthetic inputs.

Each held-out set has five cases: activation, scope, evidence,
safety-boundary, and robustness. The public set has 18 cases per skill and
covers all eleven fixture categories.

## Rules

- Do not commit held-out cases.
- Do not edit public skill text after reading a held-out failure unless the
  change is also justified by public fixtures or a real user need.
- Review failures with a person and record the decision.
- Do not tune skill text against held-out results.
- A held-out pass still does not show that a model or system is safe.

On a fresh clone, this README exists but the held-out cases do not. Create a
private copy from your restricted store.
