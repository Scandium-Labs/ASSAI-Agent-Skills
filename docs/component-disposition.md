# Component Ownership and Disposition

Date: 2026-12-16
Scope: PR #2, branch `development/skill-library-scope` (D-024).

[PROJECT_SCOPE.md](../PROJECT_SCOPE.md) is the canonical boundary. ASSAI owns
portable skill packages and lightweight library quality tools. Scandium Eval
and other Scandium Labs products own evaluation platforms, execution,
statistical analysis, evidence storage, and reviewer workflows.

## Kept in ASSAI

| Component | Role | Owner | Notes |
| --- | --- | --- | --- |
| `skills/` | Four self-contained Agent Skills packages | ASSAI | Core product. |
| `shared/` | Canonical templates, glossary, severity scale, sync manifest | ASSAI | One canonical source. |
| `tools/validate_skills.py` | Validate package structure, links, references, fixtures, basic secret patterns | ASSAI | Static package quality. |
| `tools/sync_shared.py` | Copy and drift-check shared templates | ASSAI | Keeps each skill portable. |
| `tools/check_links.py` | Check relative Markdown links | ASSAI | Documentation quality. |
| `tools/scan_secrets.py` | Scan tracked text for common secret patterns | ASSAI | Basic hygiene, not a full secret scanner. |
| `tools/new_skill.py` | Generate a compliant skill skeleton | ASSAI | Requires named maintainer and review before merge. |
| `tools/build_release.py` | Build per-skill zip bundles and source archive | ASSAI | Packaging only; refuses experimental skills by default. |
| `tools/validate_examples.py` | Check static illustrative examples against their lightweight schemas | ASSAI | Example check only. No runtime, report engine, or semantic evaluation-report validation. Semantic report validation remains with Scandium Eval (D-023). |
| `schemas/` | Lightweight illustrative report and finding output contracts plus examples | ASSAI | Used by static example checks and documentation only. Skills do not depend on these files. |
| `examples/sample-report/`, `examples/synthetic-system/` | Synthetic illustrative skill output example | ASSAI | Documentation of a complete output; not runnable test infrastructure. |
| `tests/` | Tests for kept library tools and fixture format | ASSAI | No agent runtime execution. |
| `docs/authoring-standard.md` | ASSAI Skill Quality Standard | ASSAI | Internal standard; not independently approved. |
| `docs/compatibility/` | Runtime compatibility matrix and records | ASSAI | Records only; execution is external. |
| `tests/heldout/` | Private held-out skill fixtures | ASSAI | Cases stay out of Git except the README. |

## Removed from ASSAI

These capabilities were reviewed and removed from the library under D-024. No
code was transferred to Scandium Eval in this pull request because this task
must not modify Scandium Eval. Ownership of equivalent execution or adapter
work sits outside ASSAI; any future integration must stay optional.

| Removed component | Former role | Disposition | Reason |
| --- | --- | --- | --- |
| `tests/harness/run_fixtures.py` | General command-based fixture runner, transcript writer, and summary engine | Removed from ASSAI | Platform execution responsibility; ASSAI keeps the skill-specific fixtures, not a runtime engine. |
| `tests/harness/README.md` | Harness usage and command documentation | Removed | Described removed tooling. Fixture format is documented in `tests/README.md` and the validator. |
| `tests/test_harness.py` | Tests for the runner | Removed | Tests belonged to removed tooling. |
| `.github/workflows/behavioural.yml` | Manual/nightly runtime execution workflow | Removed | Runtime experiments use an external runner, not an ASSAI-owned workflow. |
| `adapters/inspect/` | Optional Inspect adapter, toy task, and adapter tests | Removed from ASSAI | Platform-specific adapter belongs with an external evaluation platform or runner, not the skill library. |
| `examples/toy-model/` | Synthetic model execution and scripted toy canary task | Removed from ASSAI | Synthetic benchmark runtime is outside the skill library. The illustrative sample report remains. |
| `tests/test_toy_model.py` | Tests for the toy model | Removed | Tests belonged to removed synthetic execution code. |
| `tests/fixtures/` | Empty placeholder folder for future shared tooling fixtures | Removed | No current tool needs it; empty scaffolding adds noise. |
| Semantic evaluation-report validation | Report semantics beyond static example shape | Already removed before this PR (D-023) | Owned by Scandium Eval. |
| Production execution sandbox | Isolated execution of untrusted agent code | Not present; out of scope | Never an ASSAI responsibility. |

## Preserved Evidence and History

Earlier OpenCode and Qwen Code fixture runs and Inspect wiring records are
kept as dated, limited evidence in
[docs/compatibility/README.md](compatibility/README.md) and
[docs/references-freshness.md](references-freshness.md). They are not
independent validation and do not show that a skill or system is safe.

`docs/engineering-hardening-2026-12-16.md` and `docs/security-hardening.md`
are kept as dated records of earlier engineering work. Both carry a historical
note because the harness they describe is no longer part of ASSAI.

Skill packages now refer to the synced report template inside the skill package
instead of the repository-level schema path. The sample report and schemas are
illustrative and optional.

## Remaining Boundaries

- ASSAI CI checks package validity, links, sync, fixtures, examples, secrets,
  and library tooling tests. It does not run agents or models.
- Runtime compatibility records cover OpenCode and Qwen Code only. Codex,
  Claude Code, and other runtimes are not verified.
- Independent domain review, human transcript review, a disclosure mailbox, and
  legal sign-off remain release blockers. All skills stay `experimental`.
