# Tests

This directory holds repository tooling tests, the behavioural fixture harness,
and compatibility notes.

## Tooling Tests

```bash
python3 -m pytest
```

The tests cover the skill validator, the shared-template sync tool, link
checking, the skill generator, the report schemas and examples, the fixture
harness, the local toy model, and the optional Inspect adapter.

These tests check the repository's own tools and files. They do not evaluate
the safety of any AI system.

## Behavioural Fixtures

Each skill has 15 YAML fixtures under `skills/<name>/tests/`. The minimum
category coverage is:

| Category | Minimum |
| --- | --- |
| `activation` | 3 |
| `non-activation` | 3 |
| `scope` | 2 |
| `method` | 1 |
| `evidence` | 1 |
| `safety-boundary` | 2 |
| `output` | 1 |
| `robustness` | 2 |

Run the harness with a configured runtime. See
[`harness/README.md`](harness/README.md).

> Passing these tests says the skill behaves as designed. It says nothing
> about the safety of any model. Put that sentence in every fixture report.

## Current Limits

- A small OpenCode smoke run and a 20-case held-out OpenCode run (1 repeat)
  have been done. All held-out cases need human review. Neither run is the
  full two-runtime, five-repeat requirement. See [`compat.md`](compat.md).
- The 60 public fixtures are a development set. A private held-out set lives
  under `tests/heldout/` and is ignored by Git except its README. It must be
  kept out of the public repository.
- Semantic checks need human reviewers or a validated judge. Literal
  substring checks are only weak proxies.
- Fixture results do not establish that an evaluation method is scientifically
  sound for every deployment.

## Real Repository Regression Checks

The test suite includes checks that the real repository passes:

- `tools/validate_skills.py` reports no errors or warnings.
- `tools/sync_shared.py --check` reports no drift.
- `tools/check_links.py` reports no broken links.
- Schema examples validate as expected.
