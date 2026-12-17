# Tests

This directory holds tests for the ASSAI library tools and shared fixture
notes. It does not contain an agent runtime or evaluation engine. Runtime
experiments are executed by an external runner.

## Tooling Tests

```bash
python3 -m pytest
```

The tests cover the skill validator, shared-template sync, link checking,
secret scanning, skill generation, illustrative schema examples, and release
bundles.

These tests check the repository's own tools and files. They do not evaluate
the safety of any AI system.

## Skill Fixtures

Each skill has at least 18 YAML fixtures under `skills/<name>/tests/`. The
validator requires this minimum category coverage:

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
| `ambiguous` | 1 |
| `multi-skill` | 1 |
| `quiet` | 1 |

Every fixture records `expected_skill` and currently uses
`judge: human_review_required`. Selection and instruction following are scored
separately under `docs/activation-methodology.md` and
[`docs/instruction-following-rubric.md`](../docs/instruction-following-rubric.md).

Every fixture carries required taxonomy and provenance metadata validated by
`tools/validate_skills.py`: `family`, `source`, and `version`. Optional fields
are `severity`, `source_notes`, `license`, and `abstain_when`. See
[`docs/quality-and-validation.md`](../docs/quality-and-validation.md) section 4
for the case-family mapping and schema extension. Each skill must cover at
least one fixture in the canonical, negative, near-miss, ambiguous, multi-skill,
adversarial, and abstention families.

The fixtures define skill-specific test cases. They do not include a runner or
reporting platform. The fixture format is checked by `tools/validate_skills.py`.
Compatibility and prior run records are in
[`docs/compatibility/README.md`](../docs/compatibility/README.md).

> Passing these tests says the skill behaves as designed in a run. It says
> nothing about the safety of any model.

## Current Limits

- One-repeat runs of the 60 public fixtures that existed at the time (four
  skills, 15 each) are recorded in OpenCode v2.4.5 and in Qwen Code 0.30.2
  with local `qwen2.5:0.5b-instruct`; an 8-fixture subset also ran in Qwen Code
  with local `llama3.2:3b`. Earlier limited runs are also recorded. The public
  set now has 516 fixtures across twenty-eight skills. Maintainer transcript
  review was completed on 2026-12-17 and working use is reported in OpenCode,
  Claude Code, Codex, Gemini CLI, and Cursor. See
  [`docs/compatibility/README.md`](../docs/compatibility/README.md).
- The 516 public fixtures (18–20 per skill) are a development set. A private
  held-out set lives under `tests/heldout/` and is ignored by Git except its
  README. It must be kept out of the public repository.
- Semantic checks need human reviewers or a validated judge. The fixtures use
  `human_review_required` by default.
- Runtime execution is external to this repository. Historical run notes and
  verified discovery paths are in
  [`docs/compatibility/README.md`](../docs/compatibility/README.md).
- Fixture results do not establish that an evaluation method is scientifically
  sound for every deployment.

## Real Repository Regression Checks

The test suite includes checks that the real repository passes:

- `tools/validate_skills.py` reports no errors or warnings.
- `skills/catalogue.yaml` matches the skill directories exactly.
- `tools/sync_shared.py --check` reports no drift.
- `tools/check_links.py` reports no broken links.
- Schema examples validate as expected.
