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

- One-repeat runs of all 60 public fixtures are done in OpenCode v2.4.5 and
  in Qwen Code 0.30.2 with local `qwen2.5:0.5b-instruct`; an 8-fixture subset
  also ran in Qwen Code with local `llama3.2:3b`. A small OpenCode smoke run
  and a 20-case held-out OpenCode run (1 repeat) were done earlier. All
  transcripts need human review. None of these is the full five-repeat
  requirement. See [`compat.md`](compat.md).
- The 60 public fixtures are a development set. A private held-out set lives
  under `tests/heldout/` and is ignored by Git except its README. It must be
  kept out of the public repository.
- Semantic checks need human reviewers or a validated judge. Literal
  substring checks are only weak proxies and are labelled as a literal
  structural check in transcripts.
- Real harness runs now require an explicit mode: `--sandbox-command` or
  `--allow-unsandboxed`. The harness restricts environment variables, sets a
  dedicated workspace, kills process groups on timeout, and confines output
  paths. See [`harness/README.md`](harness/README.md) and
  [`docs/security-hardening.md`](../docs/security-hardening.md).
- The harness is not an OS sandbox by itself. The 2026-12-16 OpenCode and
  Qwen Code runs used the earlier harness and disposable workspaces, not an
  OS sandbox.
- Fixture results do not establish that an evaluation method is scientifically
  sound for every deployment.

## Real Repository Regression Checks

The test suite includes checks that the real repository passes:

- `tools/validate_skills.py` reports no errors or warnings.
- `tools/sync_shared.py --check` reports no drift.
- `tools/check_links.py` reports no broken links.
- Schema examples validate as expected.
