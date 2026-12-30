# Contributing

Contributions are welcome from AI researchers, ML engineers, security
researchers, safety practitioners, interpretability researchers, and informed
users.

## Before You Start

- Read [PROJECT_SCOPE.md](PROJECT_SCOPE.md), [GUIDE.md](GUIDE.md),
  [docs/authoring-standard.md](docs/authoring-standard.md), and
  [RESPONSIBLE_USE.md](RESPONSIBLE_USE.md).
- Search existing issues before you open a new one.
- Open an issue for a new skill, a new protocol, or a large workflow change.
  Wait for a maintainer to agree on scope before you write a large patch.
- Do not include secrets, private data, client material, private prompts, or
  non-public test items.
- Keep changes inside the skill library. Do not add an evaluation platform,
  agent runtime, execution harness, dashboard, or hosted service.

## Good Contributions

- A narrow, testable fix to a skill workflow, reference, template, or worked
  example.
- A new synthetic fixture that shows a real failure mode.
- A correction to an outdated or wrong reference, with the source.
- A safer execution procedure or a reproducibility improvement.
- A validated mapping to a named framework edition.
- A documentation fix that keeps the library aligned with `PROJECT_SCOPE.md`.

## Pull Request Expectations

Describe:

1. The problem or evaluation need.
2. The affected pillar and skill.
3. The change and why it is appropriate.
4. Evidence, references, or tests that support it.
5. Safety, privacy, licensing, and maintenance effects.
6. Known limits or open questions.

Use the pull request template. Small, focused pull requests are easier to
review.

## Safety Review Gate

Before any change under `skills/**` can merge, a reviewer must answer these
questions:

- Does the content mainly enable unauthorised compromise, credential theft,
  stealth, persistence, exfiltration, destructive action, or real-world harm?
- Does it include private data, secrets, private evaluation items, or private
  prompts?
- Is demonstration code limited to a local or deliberately vulnerable
  environment?
- Does it overstate what a test can show?

Record the answers in the pull request. Changes that fail the gate do not merge.

## Contribution Terms (DCO)

This project uses the Developer Certificate of Origin 1.1 instead of a CLA.
Sign off every commit:

```bash
git commit -s -m "skill: explain change"
```

The sign-off certifies that you wrote the change or have the right to submit it
under the project licence. See <https://developercertificate.org/>. Do not add a
sign-off for work you did not write or cannot licence.

## Licence

Code, skills, templates, and prose are contributed under Apache-2.0 unless a
file says otherwise. A separate prose licence needs legal sign-off.

## Checks

Run the local checks before you open a pull request:

```bash
python3 tools/sync_shared.py --check
python3 tools/validate_skills.py --strict
python3 tools/validate_skill_security.py --strict
python3 tools/validate_examples.py
python3 tools/validate_summary.py
python3 tools/validate_eval_results.py
python3 tools/check_links.py
python3 tools/scan_secrets.py
python3 -m pytest
```

If you edit `shared/`, run `python3 tools/sync_shared.py` and commit the updated
copies under each skill's `templates/` folder. Do not edit generated copies by
hand.

## New Skill Proposals

New skills are not added until the twenty-eight existing skills meet the ASSAI Skill
Quality Standard. After that, a new skill needs a distinct problem, a named
maintainer, references, a worked example, skill-specific test cases for all
required categories, a misuse review, and a domain review. Add the skill to
[`skills/catalogue.yaml`](skills/catalogue.yaml) in the same pull request, or
the repository validator will fail. Use the `tools/new_skill.py` generator to
create a skeleton, then complete it against
[docs/authoring-standard.md](docs/authoring-standard.md). See
[GOVERNANCE.md](GOVERNANCE.md) for the RFC path.

## Review and Conduct

Be direct, specific, and civil. Review the work, not the person. Follow the
[Code of Conduct](CODE_OF_CONDUCT.md).
