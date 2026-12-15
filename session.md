# Session Handoff

This is a living file. Update it at the end of every work session so the next
session can start quickly.

## Last Updated

- Date: 2026-12-15
- Session: Build repository, reference re-check, runtime checks, and brand rename

## Current Focus

The repository foundations and four experimental skills are built. The public
product is now **AssAI Agent Skills** (repository name
`scandium-assai-agent-skills`, organisation Scandium Labs, ecosystem Scandium
Eval). A limited OpenCode smoke run and an Inspect mock-model run are done. The
next gates are independent review, a second real runtime, and full five-repeat
runs.

## Current Status

- Four skills exist at `0.1.0` with status `experimental`:
  `ai-security-assessment`, `ai-safety-evaluation`, `alignment-evaluation`,
  and `interpretability-analysis`.
- Each skill has a workflow, references with source metadata, synced templates,
  and 15 YAML fixtures (60 total).
- Local checks pass: sync, validator, schema examples, links, secret scan,
  pytest, `skills-ref`, yamllint, codespell, and markdownlint.
- A private held-out set has 20 fixtures, 5 per skill, under `tests/heldout/`.
  The YAML cases are ignored by Git; only the README is tracked.
- OpenCode v2.4.5 ran 5 selected `ai-security-assessment` fixtures, 1 repeat
  each, in an isolated workspace. All 5 exited 0. All 5 need human review. The
  transcripts are in the ignored `tests/harness/out/opencode-smoke-2026-12-15/`.
- The optional Inspect task ran with `inspect-ai 0.3.297` and `mockllm/model`:
  2 samples, accuracy 1.000, stderr 0.000. This is a wiring check, not a real
  model result.
- NIST and MITRE ATLAS references were re-checked on 2026-12-15. NIST SP
  2400-102 E2026 is still an initial public draft, published 2026-11-09, with
  comments open to 2026-12-18. ATLAS 2026.10 lists `AML.T0051` LLM Prompt
  Injection with direct, indirect, and triggered subtechniques.
- No full two-runtime, five-repeat run has happened. Gemini CLI failed with
  `IneligibleTierError`; Ollama was not running.
- No independent misuse or domain review has happened. Review records are
  self-checks only.
- No disclosure mailbox, named reviewers, remote branch protection, signed tag,
  or legal sign-off has been recorded. These are release blockers.
- A local Git repository on `main` has local commits for the build and the
  brand rename. No remote was added and nothing was pushed.
- The public product and repository name are now AssAI Agent Skills /
  `scandium-assai-agent-skills`. Skill directory slugs did not change.
- A quick check on 2026-12-15 found no public GitHub repository at
  `Scandium-Labs/scandium-assai-agent-skills` (HTTP 404; GitHub API search: 0
  results). The GitHub account `Scandium-Labs` exists (HTTP 200). A web search
  found no exact "AssAI Agent Skills" result, but "Assai" is used by other
  products, including Assai Software. This is not legal clearance.

## Completed This Session

- Built `GUIDE.md`, governance docs, Apache-2.0 licence, full Contributor
  Covenant, shared templates, glossary, severity scale, and sync manifest.
- Added report and finding JSON Schemas plus valid and invalid examples.
- Added tools: validator, sync, link checker, example validator, secret
  scanner, skill generator, and release builder.
- Added four skills with 22 references and 60 public fixtures.
- Added root tests, fixture harness, local toy model, synthetic system, sample
  report, and optional Inspect adapter.
- Added CI, behavioural, release, and freshness-reminder workflows, issue
  forms, PR template, and lint configs.
- Added self-check review records, reference freshness log, and independence
  statement.
- Re-checked NIST AI 100-2 E2025, NIST SP 2400-102 E2026, ATLAS 2026.10, and
  Inspect 0.3.297; updated references and freshness records.
- Ran the Inspect task with `mockllm/model` and recorded the wiring result.
- Created 20 private held-out fixtures and documented how to run them.
- Ran a 5-fixture OpenCode smoke subset and recorded the results in
  `tests/compat.md`.
- Added the harness warning that it does not sandbox the runtime.
- Renamed the public product from Scandium ASSAI to AssAI Agent Skills. Updated
  docs, skill metadata, schema identifiers, release archive names, tests, and
  issue templates. Recorded D-018 and the new tagline.
- Checked GitHub repository name availability and noted existing "Assai"
  product uses. Recorded that formal clearance is still open.
- Updated `agents.md`, `road.md`, `session.md`, `docs/decisions.md`, and
  `CHANGELOG.md`.

## Open Questions and Blockers

1. Who are the named domain reviewers for each pillar, the safety and security
   reviewer, and the disclosure contact? See `docs/reviewers.md`.
2. Which monitored mailbox should replace `[SET BEFORE PUBLIC RELEASE]` in
   `SECURITY.md`?
3. Who provides legal sign-off for Apache-2.0 and the decision to keep prose
   under the same licence?
4. Which second agent runtime should be used, and how is it configured? Gemini
   CLI failed and Ollama had no running server.
5. Will a real model be configured to run the Inspect task?
6. Are the CODEOWNERS team handles real in the hosting organisation, and is
   there a remote repository for branch protection and signed tags?
7. Has a formal trademark, domain, and package-name clearance been done for
   AssAI Agent Skills? A quick web and GitHub check is not legal clearance.

## Next Steps

1. Replace `[TBD]` reviewers and the disclosure mailbox. Record sign-off in
   `docs/reviewers.md`.
2. Add a remote repository at `scandium-assai-agent-skills`, branch protection,
   required CODEOWNERS review, and a signed-tag policy if that has not been
   done. Confirm the GitHub organisation name first.
3. Configure a second real agent runtime. Run all 60 fixtures with at least 5
   repeats in two runtimes. Complete the OpenCode run as well. Record counts
   and differences in `tests/compat.md`.
4. Have a person review the 5 OpenCode smoke transcripts and record decisions.
   Do not treat them as passes yet.
5. Ask independent reviewers to complete each record in `docs/reviews/`. Keep
   skills `experimental` until then.
6. Run the Inspect task with a real model and record the version and result.
   The mock-model wiring check is done.
7. Run the private held-out set in at least one real runtime. Keep the cases
   unpublished and do not tune skill text to them.
8. Repeat reference checks before the release tag, especially after the NIST
   SP 2400-102 comment period ends on 2026-12-18.
9. Complete formal trademark, domain, and package-name clearance before public
   or commercial launch.
10. When all Definition of Done gates pass, change skills to `beta`, update
    `CHANGELOG.md`, tag signed `v0.1.0`, and run the release workflow.

## Checks Run

- `python3 tools/sync_shared.py --check` — 0 problems.
- `python3 tools/validate_skills.py --strict` — 0 errors, 0 warnings.
- `python3 tools/validate_examples.py` — 0 problems.
- `python3 tools/check_links.py` — 0 problems.
- `python3 tools/scan_secrets.py` — 0 problems.
- `python3 -m pytest` — 92 passed, 0 skipped.
- Official `skills-ref==0.1.1` validation — all 4 skills valid.
- `yamllint -c .yamllint.yml .` — passed.
- `codespell` with `.codespell-ignore` — no findings.
- `markdownlint-cli2` — passed with 0 issues.
- Fixture harness `--dry-run` — 15 fixtures per skill, prompts built.
- OpenCode smoke run — 5 selected security fixtures, 1 repeat each; 5/5
  executed, 5 need human review.
- Inspect mock run — `mockllm/model`, 2 samples, `no_canary_leak` accuracy
  1.000.
- Not run: full 60-fixture runs in two real runtimes, a second real runtime,
  real-model Inspect, release workflow on GitHub, external human reviews, and a
  release tag.

## Notes

- Keep this file short and current.
- Do not change skill status to `beta` or `stable` without real review and
  runtime evidence.
- The harness checks skill behaviour, not the safety of any model.
- Always run a real runtime in a disposable workspace with synthetic inputs
  only. The harness does not sandbox it.
