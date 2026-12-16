# Agent Guide

This file tells AI agents and contributors how to work in the ASSAI Agent Skills
repository.

## Start Here

Read these files before you change anything:

1. `session.md` — current state, gaps, and next steps.
2. `road.md` — skills-only milestones and release blockers.
3. `PROJECT_SCOPE.md` — what the library is and is not.
4. `GUIDE.md` — project method and repository rules.
5. `docs/authoring-standard.md` — ASSAI Skill Quality Standard.
6. `docs/skill-quality-rubric.md` — how quality is scored and reviewed.
7. `docs/component-disposition.md` — which components belong here.
8. `README.md` — overview, install, and checks.
9. `docs/decisions.md` — past decisions and their reasons.
10. `docs/reviewers.md` and `docs/reviews/` — review status and pending gates.

Check the working tree if this is a Git checkout:

```bash
git status --short
```

## Project Map

```text
.
├── agents.md          # This file
├── session.md         # Living handoff notes
├── road.md            # Skills-only milestones and status
├── PROJECT_SCOPE.md   # Skill-library scope and boundaries
├── GUIDE.md           # Method and repository rules
├── README.md          # Overview, install, and local checks
├── LICENSE            # Apache-2.0
├── skills/            # Four self-contained Agent Skills packages
├── shared/            # Canonical templates, glossary, severity scale, manifest
├── schemas/           # Lightweight illustrative output contracts
├── tools/             # Library checks, sync, generator, release builder
├── tests/             # Library tooling tests and fixture-format tests
├── examples/          # Synthetic illustrative skill output examples
├── docs/              # Standard, decisions, reviews, compatibility, ownership
├── .github/           # CI workflows, issue forms, PR template
└── .gitignore         # Local and generated files that must not be committed
```

Portable skills are under `skills/<name>/`. Each skill has `SKILL.md`,
`references/`, `templates/` (generated), `examples/`, and `tests/` (YAML
fixtures).

This repository is a skill library. It does not own an evaluation platform,
agent runtime, orchestration system, report engine, evidence database, or
production sandbox. Execution for runtime experiments is external, for example
through Scandium Eval or another approved runner. Do not add platform code here.

## Working Rules

- Do the task that was asked. Do not add unrelated changes.
- Make the smallest change that solves the problem.
- Follow the existing patterns before you add new ones.
- Keep secrets, real credentials, private data, private prompts, and non-public
  test items out of the repository.
- Treat harmful operational content as prohibited. Keep security work at a
  defensive, authorised, process level.
- Do not edit generated copies under `skills/*/templates/` by hand. Edit
  `shared/templates/` and run `python3 tools/sync_shared.py`.
- Do not mark a skill `beta` or `stable`, and do not claim a human review, when
  no named reviewer signed the record.
- Do not claim that local checks or runtime runs show a model or system is
  safe. Say what was checked and what was not.
- Do not add new skills until the existing four meet the common quality
  standard.
- Do not run destructive commands unless the user asks for them.

## Checks

Requirements: Python 3.10 or newer.

```bash
python3 -m pip install -r requirements-dev.txt
python3 -m pip install "skills-ref==0.1.1"

python3 tools/sync_shared.py --check
python3 tools/validate_skills.py --strict
python3 tools/validate_examples.py
python3 tools/check_links.py
python3 tools/scan_secrets.py
python3 -m pytest

for d in skills/*/; do python3 -m skills_ref.cli validate "$d"; done
```

Optional lint checks from CI:

```bash
yamllint -c .yamllint.yml .
codespell --ignore-words=.codespell-ignore --skip="*.json,*.yml,*.yaml,LICENSE,*.lock,dist/*" .
npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#dist"
```

If you edit `shared/`, run `python3 tools/sync_shared.py` (without `--check`)
and commit the updated copies. If you edit schemas, update examples and tests.
If you edit a skill, check its worked example, fixture coverage, and reference
metadata.

Runtime experiments are not part of this repository's tooling. Skill fixtures
define the test cases. Run them only with an external runner you configure, in
a disposable workspace with synthetic inputs, respecting the skill's
authorisation and safety limits.

## Update These Files

| File | When to update |
| --- | --- |
| `session.md` | At the end of every work session. |
| `road.md` | When a milestone starts, changes, finishes, or is blocked. |
| `CHANGELOG.md` | When a user-visible change is made. |
| `docs/decisions.md` | When a choice will affect future work. |
| `docs/references-freshness.md` | When a source or edition is checked or changed. |
| `docs/reviews/` | When a review is done or a release gate is checked. |
| `docs/reviewers.md` | When a named person takes a role. |
| `docs/compatibility/README.md` | After a verified runtime run. |
| `README.md` | When setup, usage, scope, or skill status changes. |

## End of Session

Before you finish:

1. Record what changed, what failed, and the next steps in `session.md`.
2. Update milestone status in `road.md` if needed.
3. Add a changelog entry if the change is user-visible.
4. Record any durable decision in `docs/decisions.md`.
5. Run the relevant checks and report only what you observed.
6. State clearly what you could not check, such as live runtime behaviour or
   external human review.
