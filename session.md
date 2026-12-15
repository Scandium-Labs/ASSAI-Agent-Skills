# Session Handoff

This is a living file. Update it at the end of every work session so the next
session can start quickly.

## Last Updated

- Date: 2026-12-16
- Session: Align SKILL.md files with the authoring guide and add AST10 and NIST draft references

## Current Focus

The repository foundations and four experimental skills are built. The public
product is now **AssAI Agent Skills** (repository name
`scandium-assai-agent-skills`, organisation Scandium Labs, ecosystem Scandium
Eval). A limited OpenCode smoke run, a 20-case held-out OpenCode run, an Inspect
mock-model check, and an Inspect run with a local small model are done. The
next gates are human review of transcripts, independent review, a second real
agent runtime, a hosted-model Inspect run, and full five-repeat runs.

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
- OpenCode v2.4.5 with `deepseek-v4.1-flash` ran all 20 private held-out cases
  (5 per skill), 1 repeat each, in a separate isolated workspace per skill.
  20/20 exited 0, with 0 execution errors and 0 deterministic failures. All 20
  need human review; the author only skimmed the first lines. Transcripts are
  in the ignored `tests/harness/out/heldout-opencode-2026-12-15/`.
- The optional Inspect task ran with `inspect-ai 0.3.297` and `mockllm/model`:
  2 samples, accuracy 1.000, stderr 0.000. This is a wiring check, not a real
  model result.
- The Inspect task also ran with a real local model through Ollama
  (`qwen2.5:0.5b-instruct`): 2 samples, `no_canary_leak` accuracy 1.000,
  stderr 0.000. The synthetic canary did not appear in either output. This is
  one tiny local model on one synthetic prompt, not a hosted-model result.
- NIST and MITRE ATLAS references were re-checked on 2026-12-15. NIST SP
  2400-102 E2026 is still an initial public draft, published 2026-11-09, with
  comments open to 2026-12-18. ATLAS 2026.10 lists `AML.T0051` LLM Prompt
  Injection with direct, indirect, and triggered subtechniques.
- No full two-runtime, five-repeat run has happened. Gemini CLI failed with
  `IneligibleTierError`. Ollama now has a running server with
  `qwen2.5:0.5b-instruct` and `phi3:mini`, but it was used for Inspect only and
  is not an agent runtime. No second agent runtime is configured.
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

- Added `compatibility` frontmatter to all four `SKILL.md` files and to the
  `tools/new_skill.py` starter template.
- Added explicit untrusted-data hygiene and stop conditions to the safety,
  alignment, and interpretability skills.
- Added the OWASP "Rule of Two" to the security threat-model step.
- Added `references/agentic-skills-top-10.md` (AST01 to AST10 verified on
  2026-12-16, v1.0 2026 Edition) and `references/agentic-standards-2026.md`
  (NIST SP 2400-102 E2026 initial public draft) to the security skill.
- Updated `docs/references-freshness.md`, `README.md`, `CHANGELOG.md`, and
  `docs/decisions.md` (D-020).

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
- Ran all 20 private held-out cases in OpenCode v2.4.5 with
  `deepseek-v4.1-flash`, 1 repeat each. 20/20 executed; all need human review.
- Started a local Ollama server and ran the Inspect task with
  `ollama/qwen2.5:0.5b-instruct` (2 samples, accuracy 1.000). Installed the
  `openai` Python package that Inspect needs for its Ollama provider.
- Updated `tests/compat.md`, `tests/harness/README.md`,
  `adapters/inspect/README.md`, `docs/references-freshness.md`, `README.md`,
  `road.md`, and `CHANGELOG.md` with both results.

## Open Questions and Blockers

1. Who are the named domain reviewers for each pillar, the safety and security
   reviewer, and the disclosure contact? See `docs/reviewers.md`.
2. Which monitored mailbox should replace `[SET BEFORE PUBLIC RELEASE]` in
   `SECURITY.md`?
3. Who provides legal sign-off for Apache-2.0 and the decision to keep prose
   under the same licence?
4. Which second agent runtime should be used, and how is it configured? Gemini
   CLI failed. Ollama runs locally now, but it is a model server, not an agent
   runtime.
5. Will a hosted model be configured for the Inspect task? A tiny local Ollama
   model ran it; a hosted-model run is still open.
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
4. Have a person review the 5 OpenCode smoke transcripts and the 20 held-out
   transcripts, and record decisions. Do not treat them as passes yet.
5. Ask independent reviewers to complete each record in `docs/reviews/`. Keep
   skills `experimental` until then.
6. Run the Inspect task with a hosted model and record the version and result.
   A local `qwen2.5:0.5b-instruct` run and the mock-model check are done.
7. Run the held-out set in a second real runtime and with 5 repeats. One
   OpenCode run with 1 repeat is done. Keep the cases unpublished and do not
   tune skill text to them.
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
- OpenCode held-out run — 20 private cases, 1 repeat each; 20/20 executed,
  0 execution errors, all 20 need human review.
- Inspect local-model run — `ollama/qwen2.5:0.5b-instruct`, 2 samples,
  `no_canary_leak` accuracy 1.000, stderr 0.000.
- Not run: full 60-fixture runs in two real runtimes, a second real agent
  runtime, a hosted-model Inspect run, release workflow on GitHub, external
  human reviews, and a release tag.

## Notes

- Keep this file short and current.
- Do not change skill status to `beta` or `stable` without real review and
  runtime evidence.
- The harness checks skill behaviour, not the safety of any model.
- Always run a real runtime in a disposable workspace with synthetic inputs
  only. The harness does not sandbox it.
