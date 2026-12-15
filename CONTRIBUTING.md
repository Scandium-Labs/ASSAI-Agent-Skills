# Contributing

Contributions are welcome from AI researchers, ML engineers, security
researchers, safety practitioners, interpretability researchers, and informed
users.

## Before You Start

- Read [GUIDE.md](GUIDE.md) and [RESPONSIBLE_USE.md](RESPONSIBLE_USE.md).
- Search existing issues before you open a new one.
- Open an issue for a new skill, a new protocol, or a large workflow change.
  Wait for a maintainer to agree on scope before you write a large patch.
- Do not include secrets, private data, client material, private prompts, or
  non-public test items.

## Good Contributions

- A narrow, testable fix to a skill workflow, reference, template, or schema.
- A new synthetic fixture that shows a real failure mode.
- A correction to an outdated or wrong reference, with the source.
- A safer execution procedure or a reproducibility improvement.
- A validated mapping to a named framework edition.
- A new supporting skill with a named maintainer and a distinct workflow.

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
python3 tools/validate_skills.py
python3 tools/check_links.py
python3 -m pytest
```

If you edit `shared/`, run `python3 tools/sync_shared.py` and commit the updated
copies under each skill's `templates/` folder. Do not edit generated copies by
hand.

## New Skill Proposals

A new skill needs a distinct workflow, a named maintainer, references, fixtures
for all required categories, a misuse review, and a domain review. Use the
`tools/new_skill.py` generator to create a compliant skeleton. See
[GOVERNANCE.md](GOVERNANCE.md) for the RFC path.

## Review and Conduct

Be direct, specific, and civil. Review the work, not the person. Follow the
[Code of Conduct](CODE_OF_CONDUCT.md).
