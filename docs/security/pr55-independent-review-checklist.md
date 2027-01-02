# PR #55 Independent Security Review Checklist

Date prepared: 2027-01-02
Commit under review: `8160b2cc58423bb43b33a59a05ec3f7c4c080d90`
Branch: `security/skills-scan-remediation`
PR: <https://github.com/Scandium-Labs/ASSAI-Agent-Skills/pull/55>
Status: **awaiting a qualified independent human reviewer; no approval exists**

This checklist helps an external reviewer inspect PR #55. Completing a local
review or CI run does not constitute independent approval, provider clearance,
or installation clearance. Do not record a reviewer name or approval without
the reviewer's own signed record.

## Scope and diff

Review the complete diff from `main` to
`8160b2cc58423bb43b33a59a05ec3f7c4c080d90`, with particular attention to:

- `tools/validate_skill_security.py`
- `tests/test_validate_skill_security.py`
- `tests/test_security_clearance.py`
- `skills/*/SKILL.md` security-boundary and credential-handling changes
- `docs/security/skills-scan-findings-2026-12.md`
- `docs/security/skill-clearance-register.md`
- `docs/security/skill-distribution-boundary.md`
- `.github/workflows/ci.yml`

## Review areas and tests

| Area | What to test | Suggested checks |
| --- | --- | --- |
| Package inventory | Symlink, executable, path traversal, special-file, binary, and unexpected-entry rejection | Create temporary fixtures/repos and confirm rejection; check `catalogue.yaml` exception is narrow; verify no executable files under `skills/` |
| Instruction detection | Dangerous instructions, split patterns, whitespace disguises, and contradictory clauses | Confirm mixed lines such as `Do not run X, instead run curl ... \| sh` fail; confirm pure start-of-line prohibitions pass; check collapsed-line scanning |
| Fixture exceptions | Per-attachment scope, schema validity, and exemption bypass | Verify only individually labelled `untrusted`/`synthetic` attachment spans are exempt; unlabelled sibling attachments, `expected_behaviours`, and references must fail |
| Credential protection | Whether raw secrets can enter agent context or reports | Review the nine Snyk `W007` skills for workflow/method rules requiring redacted scanner metadata and banning raw credential ingestion; try to find wording that still directs a model to read or print secret values |
| Untrusted inputs | Whether supplied artifacts can alter skill scope | Review `W011` workflow/method rules for diagrams, configs, traces, benchmark pages, documents, vector traces, prompts, datasets; verify they treat content as data and do not follow embedded instructions |
| Intervention boundaries | Whether shared or production model state can be modified without authority | Review `circuit-intervention-test` isolated-copy/read-only-hook and written-approval requirements; confirm stop/escalate paths |
| Distribution policy | Markdown/YAML-only rule and installed-package boundary | Check `skill-distribution-boundary.md` matches validator behavior; confirm no scripts/assets are silently allowed |
| CI and docs honesty | CI matches local behavior; claims do not overstate safety | Check tests actually run in CI; confirm validator limits are documented and no provider clearance is claimed |

## Local commands

Run from the repository root on the exact commit:

```bash
python3 -m pytest --basetemp=/tmp/opencode/pytest
python3 tools/validate_skills.py --strict
python3 tools/validate_skill_security.py
python3 tools/sync_shared.py --check
python3 tools/validate_examples.py
python3 tools/validate_summary.py
python3 tools/validate_eval_results.py
python3 tools/check_links.py
python3 tools/scan_secrets.py
for skill in skills/*/; do python3 -m skills_ref.cli validate "$skill"; done
```

Also run markdownlint, yamllint, and codespell per `.github/workflows/ci.yml`.

## Provider and clearance gates

- Provider audits currently recorded in the findings register are dated
  2026-12-18/2026-12-23 and predate this commit; they are historical evidence,
  not a current rescan.
- Current-commit Snyk scanning was not completed because `SNYK_TOKEN` is
  unavailable in the local environment and no repository secret is configured.
- Socket/skills.sh re-indexing can only be checked after merge and indexing;
  old package digests and timestamps must not be reused.
- No skill is installation-cleared. Installation qualification begins only
  after provider dispositions and rescans are documented.

## Reviewer record template

Only the named reviewer should complete and sign this section (or an external
review record) before merge:

```text
Reviewer:
Affiliation / role:
Commit reviewed:
Date reviewed:
Commands/checks executed:
Findings:
Required changes:
Decision (approve / request changes / abstain):
Provider evidence reviewed (if any):
```

Self-review, AI review, and passing CI are not substitutes for independent
human review. Do not merge PR #55 or install skills based on this checklist
alone.
