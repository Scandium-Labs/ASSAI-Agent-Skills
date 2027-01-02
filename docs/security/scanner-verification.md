# Independent Scanner Verification and Safe Rollout

Date: 2026-12-30

This workflow is for maintainers after the findings register has been updated
and the repository-level security checks pass. It does not authorize bypassing
an installer audit.

## Snyk Agent Scan

Pin a concrete `snyk-agent-scan` version before running; do not rely on an
unversioned `@latest` command for reproducibility. Confirm the CLI syntax for
that pinned version before adding it to CI.

Illustrative local shape (replace `<PINNED_VERSION>` with the version selected
and recorded by the maintainer):

```bash
uvx "snyk-agent-scan@<PINNED_VERSION>" --ci --json ./skills
```

If that version scans one path at a time, run it per skill directory and retain
one JSON report per skill. Archive the scan version, timestamp, source commit,
and output in restricted/redacted storage; do not commit raw output containing
secrets or private content. The raw JSON and risk names are experimental and may
change between versions.

## skills.sh / Socket provider re-review

After a remediated commit is indexed by skills.sh, reopen each flagged skill's
provider audit page and record the updated audit timestamp, provider status,
risk/rule name, and disposition in the findings register. Do not reuse an old
audit result for a newer commit.

For Socket alerts, request the exact flagged file/line and AI explanation.
Reconcile the provider severity/score against the actual alert record before
recording a disposition.

## Pass conditions

- No confirmed prompt-injection, malicious-code, suspicious-download,
  secret-exposure, credential-exfiltration, or system-persistence finding.
- Every Snyk High/Medium finding has an evidenced disposition; unresolved
  provider detail keeps the skill out of the install set.
- Socket `gptSecurity` and `gptAnomaly` alerts are reviewed and documented; no
  blanket false-positive claim.
- `tools/validate_skill_security.py` and the normal repository checks pass
  offline. The security validator is a policy check and regression guard, not
  a malware scanner or replacement for provider review.

## Safe installation rollout

Keep the pending installer prompt at **No** while findings are unresolved. Do
not use `--bypass-audit`, `--force`, or `--yes` as a workaround.

Before any install writes, inventory and back up tracked/untracked local skill
content from the target project (for example `.agents`, agent-specific skill
directories, and `skills-lock.json`):

```bash
cd "$HOME/scandium Eval"
npx skills list
npx skills check
```

After a skill is cleared, smoke-test one approved skill in a clean temporary
project targeting one agent (for example Codex), then inspect the installed
tree and confirm only that skill was installed and symlinks resolve:

```bash
mkdir -p "$HOME/assai-install-smoke"
cd "$HOME/assai-install-smoke"
npx skills add Scandium-Labs/ASSAI-Agent-Skills \
  --skill ai-harness-engineering --agent codex --project --symlink
```

Do not run the smoke test for `ai-harness-engineering` until its Socket/Snyk
findings have been resolved. For the real project, install only the selected
skills and agents, then re-run `npx skills list` and `npx skills check`. A
successful file install does not prove activation or safe execution; test
activation separately.
