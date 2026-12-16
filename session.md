# Session Handoff

This is a living file. Update it at the end of every work session so the next
session can start quickly.

## Last Updated

- Date: 2026-12-16
- Session: PR #2 scope alignment on `development/skill-library-scope`

## Current Focus

ASSAI is now aligned as an open skill library only. PR #1 merged at `28294f6`.
PR #2 removes the fixture runner, behavioural workflow, Inspect adapter, toy
model, and empty test placeholder from ASSAI; aligns documentation; records
component ownership; adds the ASSAI Skill Quality Standard; and adds the runtime
compatibility matrix. See [docs/component-disposition.md](docs/component-disposition.md).

ASSAI owns skill packages, references, examples, fixtures, authoring standards,
and lightweight local test tooling. Evaluation platforms, runtimes, production
sandboxes, and evaluation-report validation belong to Scandium Eval or other
Scandium Labs projects. Next priority is PR #3: formalise and apply the Skill
Quality Standard, then deepen the four flagship skills.

## Current Status

- Four skills exist at `0.1.0` with status `experimental`:
  `ai-security-assessment`, `ai-safety-evaluation`, `alignment-evaluation`, and
  `interpretability-analysis`.
- Each skill has a workflow, references with source metadata, synced templates,
  a worked example, and 15 YAML fixtures (60 total).
- `docs/authoring-standard.md` is now the adopted ASSAI Skill Quality Standard.
  It is not independently reviewed.
- `docs/skills-audit-2026-12-16.md` records an author self-audit only.
- `docs/component-disposition.md` records PR #2 ownership decisions.
- `docs/compatibility/README.md` records verified runtime evidence and the
  compatibility matrix.
- Local checks after PR #2: see the verification list in this file. They pass
  only if recorded below.
- A private held-out set has 20 fixtures, 5 per skill, under
  `tests/heldout/`. YAML cases are ignored by Git; only the README is tracked.
- Runtime evidence remains one repeat per public fixture in OpenCode v2.4.5 and
  Qwen Code 0.30.2, plus an 8-fixture local `llama3.2:3b` subset and earlier
  limited runs. No transcript has independent human review.
- NIST SP 2400-102 E2026 is still an initial public draft (published
  2026-11-09, comments close 2026-12-18). Its reference URL was corrected to
  `https://csrc.nist.gov/pubs/sp/2400-102/e2026/ipd` and the DOI was added.
- Informal name checks are in `docs/name-check.md`. They are not legal
  clearance.
- No independent misuse or domain review has happened. Review records are
  self-checks only.
- No disclosure mailbox, named reviewers, remote branch protection, signed tag,
  or legal sign-off has been recorded. These are release blockers.

## Completed This Session

- PR #2 documentation alignment: `README.md`, `GUIDE.md`, `agents.md`, `road.md`,
  `CONTRIBUTING.md`, `session.md`, `docs/authoring-standard.md`, and
  `docs/component-disposition.md`.
- Corrected the brand to **ASSAI** and repository name
  `ASSAI-Agent-Skills` across the repository.
- Removed platform-specific components from ASSAI: fixture runner, behavioural
  workflow, Inspect adapter, toy model, and empty test placeholder. Recorded
  them in `docs/component-disposition.md`.
- Moved compatibility records to `docs/compatibility/README.md` and added the
  required runtime matrix.
- Updated skills to use the synced template inside each package instead of a
  repository-level schema path. Updated sample report and schema examples to
  remove references to removed toy-model files.
- Updated `docs/decisions.md` with D-024 and marked earlier decisions affected
  by it.
- Updated `CHANGELOG.md` with PR #2 entries.
- Updated GitHub repository metadata with the approved description and topics.
- Committed and pushed branch `development/skill-library-scope` and opened PR #2:
  <https://github.com/Scandium-Labs/ASSAI-Agent-Skills/pull/2>.

## Open Questions and Blockers

1. Who are the named domain reviewers for each pillar, the safety and security
   reviewer, and the disclosure contact? See `docs/reviewers.md`.
2. Which monitored mailbox should replace `[SET BEFORE PUBLIC RELEASE]` in
   `SECURITY.md`?
3. Who provides legal sign-off for Apache-2.0, the prose licence, and the name?
4. Will a hosted model be configured for an external experiment? Only mock and
   tiny local Ollama models have run.
5. Are the CODEOWNERS team handles real, and is there a remote repository for
   branch protection and signed tags?
6. Has a formal trademark, domain, and package-name clearance been done? A
   quick web and GitHub check in `docs/name-check.md` is not legal clearance.
7. Will PR #2 be reviewed before merge?

## Next Steps

1. Review PR #2 and merge only after review.
2. Create PR #3 to formalise and apply the Skill Quality Standard.
3. Use the standard to improve the four flagship skills independently.
4. Run external compatibility and effectiveness experiments through an approved
   runner. Record results in `docs/compatibility/README.md`.

## Verification (run on 2026-12-16 for PR #2)

- `python3 tools/validate_skills.py --strict`: 0 errors, 0 warnings
- `python3 tools/sync_shared.py --check`: 0 problem(s)
- `python3 tools/validate_examples.py`: 0 problem(s)
- `python3 tools/check_links.py`: 0 problem(s)
- `python3 tools/scan_secrets.py`: 0 problem(s)
- `python3 -m pytest`: 80 passed
- `skills-ref validate` for all four skills: valid
- `yamllint`, `codespell`, and `markdownlint-cli2`: pass
- GitHub repository metadata update: complete
- GitHub PR #2: <https://github.com/Scandium-Labs/ASSAI-Agent-Skills/pull/2> (opened; review and merge pending)
