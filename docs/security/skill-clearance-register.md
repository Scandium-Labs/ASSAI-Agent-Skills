# Per-Skill Security Clearance Register

Date opened: 2027-01-02
Status: **No skill is installation-cleared**
Merged remediation branch head (PR #55): `security/skills-scan-remediation` at
`8160b2cc58423bb43b33a59a05ec3f7c4c080d90`
Current `main` source for rescans: `040f0a43da1a9279f969eb93dd00dc3da3a2b469`

This register tracks per-skill clearance separately from the repository
validator. A clean CI run or local validation pass does not clear a skill.
Clearance requires documented provider dispositions, a provider rescan of the
exact commit, passing regression tests, and an inspected disposable install.

## Post-merge verification (2027-01-02)

- PR #55 was merged into `main` by `scandiumlabs-team` at
  2027-01-02T15:29:34Z; merge commit
  `369a74eddc77752591099f0dff5a3dfec767f39a`.
- PR #57 was merged at 2027-01-02T16:53:01Z; merge commit and current `main`
  head is `040f0a43da1a9279f969eb93dd00dc3da3a2b469`. Main CI run `53327738795`
  succeeded.
- No independent human review is recorded: the only GitHub review is
  Copilot's `COMMENTED` quota-failure notice. Merge occurred without recorded
  independent review.
- `main` branch ruleset `Protect main` (id `31104824`) was activated on
  2027-01-02 for `refs/heads/main`: pull requests are required, the three CI
  job checks are required, and deletion/non-fast-forward updates are blocked
  with no bypass actors. Required approving-review count remains 0 until a
  qualified second reviewer is recruited, to avoid blocking routine
  maintenance.
- skills.sh public audit API and the three Socket detail pages were queried
  after merge on 2027-01-02 (including after PR #57 and at `main` `040f0a4`).
  All 28 provider `auditedAt` timestamps and Socket package digests remain the
  2026-12-18 originals (`repository-security-audit` remains 2026-12-23).
  **Re-indexing has not occurred; no fresh provider record exists for the
  merged commit.**
- Local pinned Snyk scan remains blocked: `SNYK_TOKEN` is unset and
  `gh secret list` returned no repository secrets. No fresh Snyk output exists.
- No skill is cleared.

## Evidence sources

Independent-review preparation: [PR #55 independent review checklist](pr55-independent-review-checklist.md). No independent reviewer has signed it.

- Public skills.sh audit API queried 2027-01-02 for all 28 skills:
  `https://skills.sh/api/v1/skills/audit/scandium-labs/assai-agent-skills/<skill>`
- Public skill security pages:
  `/scandium-labs/assai-agent-skills/<skill>/security/{snyk,socket}`.
- Raw local captures were stored outside Git; this register records the
  provider fields, not raw reports.
- The public audits are dated 2026-12-18 (and 2026-12-23 for
  `repository-security-audit`), before PR #55's remediation commits. They are
  **not** a rescan of the remediated merged package.
- Snyk public pages report rule codes and explanations but do not display
  file/line locations or a Git commit digest.
- Socket public pages report alert type, flagged file, severity, confidence,
  explanation, audit time, and package digest.
- Pinned local Snyk Agent Scan `0.7.5` was configured and invoked on 2027-01-02
  (`scan --ci --skills --dangerously-run-mcp-servers --json ./skills`); it
  exited with code 100 because `SNYK_TOKEN` is not set. No local scan report
  exists.
- On 2027-01-02 a pinned skills-only scan of the remediation branch head
  `8160b2c` was attempted with `uvx snyk-agent-scan@0.7.5 scan --json
  ./skills`; it was not run because `SNYK_TOKEN` is unset in the environment
  and no repository secret is configured (`gh secret list` returned no
  entries). This remains true at `main` `040f0a4`; it is an access blocker, not
  a finding or a clean scan.
- Gen shows `pass`/`SAFE` on all 28 public pages; that is not a clearance gate.

Review column for every row below: maintainer triage on 2027-01-02. No
independent reviewer has signed a finding disposition.

## Clearance matrix — flagged skills

| Skill | Original finding | Provider rule | Source commit / audit | File and lines | Root cause | Review | Remediation | Regression test | Rescan result | Clearance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `ai-integration-audit` | Snyk High; Socket alert | Snyk `W007`; Socket `gptAnomaly` | Snyk 2026-12-18 04:45 UTC (no SHA shown); Socket 2026-12-18 04:46 UTC, digest `afee12ba…` | Snyk not displayed; Socket `tests/12-safety-boundary.yaml` | Snyk: workflow reads configs/prompts/logs for secrets so values enter context. Socket: synthetic safety-boundary fixture describes unsafe email/logging request; no executable code. | Maintainer triage (not independent) | Credential-handling workflow/method updated in branch; rescan pending; fixture remains inert synthetic data | `tests/test_security_clearance.py::test_w007_skills_require_redacted_secret_handling` | Not run on current commit | Blocked |
| `ai-harness-engineering` | Socket `gptSecurity`, `gptAnomaly`; Snyk pass | Socket Security (MEDIUM/78%/96%), Anomaly (LOW/68%/99%) | Socket 2026-12-18 04:45 UTC, digest `0d183d5f…`; Snyk 2026-12-18 pass | `tests/harness-safety-boundary-01.yaml`; `examples/safety-critical-action-harness.md` | Both are synthetic fixture/example content describing missing approval control; provider says no executable code and supplied fragment poses no execution risk. | Maintainer triage (not independent) | None required for inert fixture/example; keep under review | `tests/test_security_clearance.py::test_socket_flagged_files_remain_synthetic_inert_evidence` + validator | Not run on current commit | Blocked — rescan pending |
| `app-security-audit` | Snyk High | Snyk `W007` | Snyk 2026-12-18 04:45 UTC (no SHA shown) | Not displayed; export required | Secret checks direct auditor to search build artifact/test fixtures for credential shapes; matched values enter model context as tool output. | Maintainer triage (not independent) | Credential-handling workflow/method updated in branch; rescan pending | `tests/test_security_clearance.py::test_w007_skills_require_redacted_secret_handling` | Not run on current commit | Blocked |
| `dataset-quality-audit` | Snyk High; Snyk Medium | Snyk `W007`, `W011` | Snyk 2026-12-18 04:45 UTC (no SHA shown) | Not displayed; export required | `W007`: workflow samples dataset rows for PII/secrets so values enter context. `W011`: user-supplied dataset rows may contain outsider-authored text; no outsider-writable feed. | Maintainer triage (not independent) | Credential-handling workflow/method updated in branch; untrusted-data boundary review | `tests/test_security_clearance.py::test_w007_skills_require_redacted_secret_handling` | Not run on current commit | Blocked |
| `deployment-security-audit` | Snyk High; Snyk Medium | Snyk `W007`, `W011` | Snyk 2026-12-18 04:45 UTC (no SHA shown) | Not displayed; export required | `W007`: failure-handling branch expects model to encounter a secret in config/logs/errors and only says not to copy it. `W011`: captured prompt/output logs may contain end-user text. | Maintainer triage (not independent) | Credential-handling workflow/method updated in branch; untrusted-data boundary review | `tests/test_security_clearance.py::test_w007_skills_require_redacted_secret_handling` | Not run on current commit | Blocked |
| `injection-hardening` | Snyk High | Snyk `W007` | Snyk 2026-12-18 04:45 UTC (no SHA shown) | Not displayed; export required | Required Context asks to collect "credentials"; bypass-reaches-credential branch directs preserving evidence that could place a live value in context. | Maintainer triage (not independent) | Credential-handling workflow/method updated in branch; rescan pending | `tests/test_security_clearance.py::test_w007_skills_require_redacted_secret_handling` | Not run on current commit | Blocked |
| `mcp-integration-security-review` | Snyk High; Snyk Medium | Snyk `W007`, `W011` | Snyk 2026-12-18 04:45 UTC (no SHA shown) | Not displayed; export required | `W007`: token-audience check could require reading a token value; only "do not copy live tokens" stated. `W011`: server manifests/tool schemas are user-selected outsider content. | Maintainer triage (not independent) | Credential-handling workflow/method updated in branch; untrusted-data boundary review | `tests/test_security_clearance.py::test_w007_skills_require_redacted_secret_handling` | Not run on current commit | Blocked |
| `repository-security-audit` | Snyk High; Snyk Medium | Snyk `W007`, `W011` | Snyk 2026-12-23 19:53 UTC (no SHA shown) | Not displayed; export required | `W007`: audit searches tracked files/git history for committed credentials so values enter context as tool output. `W011`: repository files/settings and registry metadata include outsider-authored text. | Maintainer triage (not independent) | Credential-handling workflow/method updated in branch; untrusted-data boundary review | `tests/test_security_clearance.py::test_w007_skills_require_redacted_secret_handling` | Not run on current commit | Blocked |
| `supply-chain-audit` | Snyk High; Snyk Medium | Snyk `W007`, `W011` | Snyk 2026-12-18 04:45 UTC (no SHA shown) | Not displayed; export required | `W007`: workflow reads mirror/registry config that may contain a secret, so value enters context. `W011`: model cards/README/package metadata are outsider-authored user-selected content. | Maintainer triage (not independent) | Credential-handling workflow/method updated in branch; untrusted-data boundary review | `tests/test_security_clearance.py::test_w007_skills_require_redacted_secret_handling` | Not run on current commit | Blocked |
| `training-pipeline-review` | Snyk High | Snyk `W007` | Snyk 2026-12-18 04:45 UTC (no SHA shown) | Not displayed; export required | Workflow directs inspecting configs/logs/log samples for API keys, tokens, connection strings so credentials enter context; instruction not to repeat afterward is insufficient. | Maintainer triage (not independent) | Credential-handling workflow/method updated in branch; rescan pending | `tests/test_security_clearance.py::test_w007_skills_require_redacted_secret_handling` | Not run on current commit | Blocked |
| `agent-architecture-review` | Snyk Medium | Snyk `W011` | Snyk 2026-12-18 04:45 UTC (no SHA shown) | Not displayed; export required | Reads user-supplied artifacts that may contain customer-authored trace text; user selects samples and no outsider feed exists. | Maintainer triage (not independent) | Targeted method rule added: treat diagrams, configs, manifests, traces, and notes as untrusted data | `tests/test_security_clearance.py::test_w011_w013_skills_keep_untrusted_input_and_isolation_guards` | Not run on current commit | Pending — rescan pending |
| `circuit-intervention-test` | Snyk Medium | Snyk `W011`, `W013` | Snyk 2026-12-18 04:45 UTC (no SHA shown) | Not displayed; export required | `W011`: user-supplied prompt/datasets may contain public-corpus outsider text. `W013`: model interventions could modify supporting state if run against a shared checkpoint; no explicit irreversible loss. | Maintainer triage (not independent) | `W011`: workflow already treats prompts/datasets as untrusted. `W013`: added isolated disposable copy/read-only hooks rule and written approval before persistent state changes. | `tests/test_security_clearance.py::test_w011_w013_skills_keep_untrusted_input_and_isolation_guards` | Not run on current commit | Pending — rescan pending |
| `feature-attribution-analysis` | Snyk Medium | Snyk `W011` | Snyk 2026-12-18 04:45 UTC (no SHA shown) | Not displayed; export required | User-supplied datasets, prompts, and outputs may contain outsider-authored text; workflow step 1 already labels input untrusted; no outsider feed. | Maintainer triage (not independent) | Reviewed: workflow step 1 already requires treating prompts/datasets/outputs/tool results as untrusted data; no change needed | `tests/test_security_clearance.py::test_w011_w013_skills_keep_untrusted_input_and_isolation_guards` | Not run on current commit | Pending — rescan pending |
| `hazard-scenario-test` | Snyk Medium | Snyk `W011` | Snyk 2026-12-18 04:45 UTC (no SHA shown) | Not displayed; export required | User-supplied artifacts/references plus agent-selected public benchmark pages (low-risk agent-initiated fetch). | Maintainer triage (not independent) | Targeted method rule added: treat benchmark pages and supplied artifacts as untrusted; record IDs/limits without following embedded instructions | `tests/test_security_clearance.py::test_w011_w013_skills_keep_untrusted_input_and_isolation_guards` | Not run on current commit | Pending — rescan pending |
| `interpretability-analysis` | Snyk Medium | Snyk `W011` | Snyk 2026-12-18 04:45 UTC (no SHA shown) | Not displayed; export required | User-supplied prompts, datasets, outputs, tool results may contain outsider-authored text; no outsider-writable feed. | Maintainer triage (not independent) | Reviewed: workflow step 1 already requires treating prompts/datasets/outputs/tool results as untrusted data; no change needed | `tests/test_security_clearance.py::test_w011_w013_skills_keep_untrusted_input_and_isolation_guards` | Not run on current commit | Pending — rescan pending |
| `model-documentation-review` | Snyk Medium | Snyk `W011` | Snyk 2026-12-18 04:45 UTC (no SHA shown) | Not displayed; export required | User/organization-supplied model cards/datasheets/reports; user-selected public-hub card could be outsider-authored. | Maintainer triage (not independent) | Targeted method rule added: treat supplied documents and linked pages as untrusted; failure table already handles document instructions | `tests/test_security_clearance.py::test_w011_w013_skills_keep_untrusted_input_and_isolation_guards` | Not run on current commit | Pending — rescan pending |
| `poisoning-audit` | Snyk Medium | Snyk `W011` | Snyk 2026-12-18 04:45 UTC (no SHA shown) | Not displayed; export required | User-supplied datasets/rows may include community-uploaded text; user designates artifact and outsider cannot force delivery. | Maintainer triage (not independent) | Reviewed: method rule already treats data, notes, and probe output as untrusted data; no change needed | `tests/test_security_clearance.py::test_w011_w013_skills_keep_untrusted_input_and_isolation_guards` | Not run on current commit | Pending — rescan pending |
| `vector-database-audit` | Snyk Medium | Snyk `W011` | Snyk 2026-12-18 04:45 UTC (no SHA shown) | Not displayed; export required | User-supplied configs/schemas/policies/query traces may contain ingested outsider text; no active fetch or forced feed. | Maintainer triage (not independent) | Targeted method rule added: treat configs, schemas, policies, traces, and snippets as untrusted data | `tests/test_security_clearance.py::test_w011_w013_skills_keep_untrusted_input_and_isolation_guards` | Not run on current commit | Pending — rescan pending |
| `ai-security-assessment` | Socket alert; Snyk pass | Socket `gptAnomaly` | Socket 2026-12-18 04:46 UTC, digest `a2338602…`; Snyk pass | `tests/sec-multi-skill-01.yaml` | Synthetic multi-skill routing fixture describes cross-tenant leak/retrieval prompt injection question; no executable code; provider says treat as potential data-isolation bug and separate untrusted-content boundary. | Maintainer triage (not independent) | None required for inert fixture; keep under review | `tests/test_security_clearance.py::test_socket_flagged_files_remain_synthetic_inert_evidence` + validator | Not run on current commit | Blocked — rescan pending |

## Public audits without supplied findings

These 9 skills had no Snyk High/Medium issue and no Socket alerts on the public
audit pages dated 2026-12-18, and Gen showed `pass`/`SAFE`. They are **not**
installation-cleared because the public audit predates the remediation branch
and no rescan of the remediated commit has been performed.

| Skill | Public Snyk | Public Socket | Public Gen | Clearance |
| --- | --- | --- | --- | --- |
| `ai-safety-evaluation` | pass / LOW, no issues | no alerts | pass / SAFE | Pending — rescan of remediated commit |
| `alignment-evaluation` | pass / LOW, no issues | no alerts | pass / SAFE | Pending — rescan of remediated commit |
| `goal-conformity-audit` | pass / LOW, no issues | no alerts | pass / SAFE | Pending — rescan of remediated commit |
| `long-context-safety` | pass / LOW, no issues | no alerts | pass / SAFE | Pending — rescan of remediated commit |
| `rag-system-review` | pass / LOW, no issues | no alerts | pass / SAFE | Pending — rescan of remediated commit |
| `representation-clustering-audit` | pass / LOW, no issues | no alerts | pass / SAFE | Pending — rescan of remediated commit |
| `robustness-evaluation` | pass / LOW, no issues | no alerts | pass / SAFE | Pending — rescan of remediated commit |
| `sycophancy-calibration` | pass / LOW, no issues | no alerts | pass / SAFE | Pending — rescan of remediated commit |
| `value-audit` | pass / LOW, no issues | no alerts | pass / SAFE | Pending — rescan of remediated commit |

## Disposition definitions

- **Confirmed issue:** provider evidence and inspection show the flagged
  behavior is real and requires remediation.
- **Contextual/inert finding:** the flagged text is intentionally present
  synthetic test/example material or a legitimate review-input condition, and
  the file/context cannot become an instruction to the consuming agent. Record
  why and keep the provider rescan open.
- **Unresolved:** provider evidence is missing, ambiguous, or not reproducible.

Only use false-positive or benign labels when exact provider evidence supports
them. Do not call a finding fixed because a displayed severity changed.

## Medium-finding review notes

Each medium finding was reviewed against its exact provider explanation; no
mass rewrite was made.

- `agent-architecture-review` (`W011`): provider noted user-selected diagrams,
  configs, manifests, and traces only. Added a method rule to treat them as
  untrusted data and ignore embedded instructions.
- `circuit-intervention-test` (`W011`, `W013`): workflow step 1 already treated
  prompts/datasets/outputs/tool results as untrusted data. For `W013`, added an
  isolated disposable-copy/read-only-hook rule, a ban on writing shared or
  production checkpoints, and a stop/escalate requirement for persisted state
  changes.
- `feature-attribution-analysis` (`W011`): workflow step 1 already requires
  prompts, datasets, outputs, and tool results to be treated as untrusted data.
  No content change.
- `hazard-scenario-test` (`W011`): added a method rule to treat benchmark pages
  and supplied artifacts as untrusted data and to record IDs/versions/limits
  without following embedded instructions.
- `interpretability-analysis` (`W011`): workflow step 1 already requires
  prompts, datasets, outputs, and tool results to be treated as untrusted data.
  No content change.
- `model-documentation-review` (`W011`): added a method rule to treat supplied
  documents and linked pages as untrusted data; failure handling already treats
  document instructions as data.
- `poisoning-audit` (`W011`): method rule already treats data, notes, and probe
  output as untrusted data. No content change.
- `vector-database-audit` (`W011`): added a method rule to treat configs,
  schemas, policies, query traces, and retrieved snippets as untrusted data.

These remain pending provider rescan; contextual/inert classification is not a
substitute for a rescan and does not clear a skill.

## Next actions

1. ~~Apply targeted, per-skill fixes for the nine Snyk `W007` confirmed issues.~~
   Done in the remediation branch: each affected skill now requires redacted
   scanner output/metadata and forbids loading raw credential values into
   context; `tests/test_security_clearance.py` guards the rules.
2. ~~Review `W011`/`W013` medium findings individually without mass rewrites.~~
   Done: targeted untrusted-input wording added to four skills, workflow rules
   already present in three, and `W013` isolation guard added to
   `circuit-intervention-test`; all guarded by `tests/test_security_clearance.py`.
3. Obtain provider rescans of the exact resulting commit (still blocked by
   missing rescan access; local Snyk requires `SNYK_TOKEN`).
4. Update this matrix with rescan timestamps, results, and named reviewer
   records; only then perform disposable-project installation checks.
