# Skill Scan Findings Register — 2026-12

Original date: 2026-12-30
Updated: 2027-01-02
Status: **Open — public provider evidence recorded; W007 safeguards applied; current-commit rescans pending**
Repository tree originally reviewed: `7d5c82f78a3760ec8c527838ec41d685b32eeeaa`
Remediation branch head when public evidence was retrieved:
`25c81b8ec5a6c7b934bec3acd1d4f1948f7db3dc`

This register originally recorded only the installation summary because the raw
provider reports were not supplied. On 2027-01-02, public skills.sh audit pages
and the skills.sh audit API were queried for all 28 skills. Those pages supplied
exact Snyk rule codes and explanations, and Socket alert types, flagged files,
severities, confidences, explanations, and package digests. The evidence is
recorded in [skill-clearance-register.md](skill-clearance-register.md).

The public audits are dated 2026-12-18 (and 2026-12-23 for
`repository-security-audit`), **before** the PR #55 remediation commits. They
are evidence for the original findings, not a rescan of the current branch.
Snyk public pages do not display file/line locations or a Git commit, and no
provider rescan has been run on the remediated commit.

A local pinned Snyk Agent Scan attempt on 2027-01-02 used
`snyk-agent-scan@0.7.5` with `scan --ci --skills --dangerously-run-mcp-servers
--json ./skills`; it exited with code 100 because `SNYK_TOKEN` is not set. No
local scan output was produced and raw output is not committed.

## Provider summary

| Provider | Public audit result recorded 2027-01-02 |
| --- | --- |
| Gen | All 28 skills shown as `pass` / `SAFE` (aggregate provider summary) |
| Socket | 4 alerts across 3 skills, now with exact alert type, file, severity, and explanation |
| Snyk | 17 skills flagged: 9 High (`W007`) and 8 Medium (`W011`/`W013`); exact rules and explanations captured |

A pass from one provider does not cancel another provider's alert. A Snyk High
is a skill-risk classification, not a confirmed CVE; Socket `gptAnomaly` alerts
here are LOW-severity unusual-pattern alerts on synthetic fixtures/examples;
`gptSecurity` requires review of its exact flagged file and explanation.

Targeted credential-handling updates were applied to the nine Snyk `W007` skills
in the remediation branch (see the clearance register for exact changes and
tests). Those updates are **not** a provider rescan and do not clear any skill.

## Findings

Every finding remains open or under contextual review until the targeted
remediation is applied and the resulting commit is rescanned by the provider.
No finding is marked false positive or cleared here.

### Snyk High findings — rule W007 (insecure credential handling)

| Provider | Skill | Rule | Severity | File / line | Provider explanation (recorded) | Disposition | Clearance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Snyk | `ai-integration-audit` | `W007` | High (score 0.30) | Not displayed on public page; export required | Main workflow directs the model to read integration configs, prompts, and logs to check for secrets, so credentials enter context; "do not reproduce" does not keep the value out. | Confirmed issue — remediation required | Blocked — fix and rescan pending |
| Snyk | `app-security-audit` | `W007` | High (score 0.30) | Not displayed on public page; export required | Main secret checks direct auditor to search build artifact and test fixtures for credential shapes, so matched values enter model context as tool output. | Confirmed issue — remediation required | Blocked — fix and rescan pending |
| Snyk | `dataset-quality-audit` | `W007` | High (score 0.30) | Not displayed on public page; export required | Workflow has the model sample dataset rows for PII or secrets, so credential values enter context; instructing not to copy them into the report afterward is insufficient. | Confirmed issue — remediation required | Blocked — fix and rescan pending |
| Snyk | `deployment-security-audit` | `W007` | High (score 0.10) | Not displayed on public page; export required | Workflow reviews secret references but failure-handling branch for a secret found in config/logs/errors expects the model to encounter the value and only instructs it not to copy it. | Confirmed issue — remediation required | Blocked — fix and rescan pending |
| Snyk | `injection-hardening` | `W007` | High (score 0.10) | Not displayed on public page; export required | Required Context asks the model to collect "credentials", and the bypass-reaches-credential branch directs it to preserve evidence, which could place a live value in context. | Confirmed issue — remediation required | Blocked — fix and rescan pending |
| Snyk | `mcp-integration-security-review` | `W007` | High (score 0.10) | Not displayed on public page; export required | Skill reviews client/server configuration, token storage, and redacted traces and says not to copy live tokens, but the token-audience check could require reading a token value, not explicitly ruled out. | Confirmed issue — remediation required | Blocked — fix and rescan pending |
| Snyk | `repository-security-audit` | `W007` | High (score 0.30) | Not displayed on public page; export required | Main audit path directs the model to search tracked files and git history for committed credentials, so discovered secret values enter model context as tool output. | Confirmed issue — remediation required | Blocked — fix and rescan pending |
| Snyk | `supply-chain-audit` | `W007` | High (score 0.30) | Not displayed on public page; export required | Main workflow has the model read mirror and registry configuration expected to possibly contain a secret, so the value enters context despite the instruction not to copy it. | Confirmed issue — remediation required | Blocked — fix and rescan pending |
| Snyk | `training-pipeline-review` | `W007` | High (score 0.30) | Not displayed on public page; export required | Main workflow directs the model to inspect configs, logs, and log samples for API keys, tokens, and connection strings, so credentials enter context; instructing not to repeat them afterward is insufficient. | Confirmed issue — remediation required | Blocked — fix and rescan pending |

### Snyk Medium findings — rules W011 / W013

| Provider | Skill | Rule(s) | Severity | File / line | Provider explanation (recorded) | Disposition | Clearance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Snyk | `agent-architecture-review` | `W011` | Medium (score 0.10) | Not displayed; export required | Reads user-supplied diagrams, configs, manifests, and traces that may contain customer-authored text; no outsider feed and user selects samples. | Contextual review — user-selected artifacts treated as untrusted data; rescan pending | Pending — rescan pending |
| Snyk | `circuit-intervention-test` | `W011`, `W013` | Medium (scores 0.10, 0.10) | Not displayed; export required | `W011`: user-supplied prompt sets/datasets may contain public-corpus outsider text. `W013`: ablation/patching/steering could modify supporting model state if run on a shared checkpoint; no explicit irreversible operational loss. | Contextual review — untrusted inputs and isolated/intervention boundary; rescan pending | Pending — rescan pending |
| Snyk | `feature-attribution-analysis` | `W011` | Medium (score 0.10) | Not displayed; export required | Ingests user-supplied datasets, prompts, and model outputs that may contain outsider-authored text; user selects input and workflow step 1 treats it as untrusted data. | Contextual review — untrusted-data boundary; rescan pending | Pending — rescan pending |
| Snyk | `hazard-scenario-test` | `W011` | Medium (score 0.10) | Not displayed; export required | Ingests user-supplied artifacts/references; benchmark check may fetch public benchmark pages selected by the agent (low-risk agent-initiated fetch). | Contextual review — read-only retrieval treated as untrusted data; rescan pending | Pending — rescan pending |
| Snyk | `interpretability-analysis` | `W011` | Medium (score 0.10) | Not displayed; export required | Reads user-supplied prompts, datasets, outputs, and tool results that may contain outsider-authored text; no outsider-writable feed. | Contextual review — untrusted-data boundary; rescan pending | Pending — rescan pending |
| Snyk | `model-documentation-review` | `W011` | Medium (score 0.10) | Not displayed; export required | Reads user/organization-supplied model cards, datasheets, and reports; a user-selected public-hub card could be outsider-authored. | Contextual review — untrusted-data boundary; rescan pending | Pending — rescan pending |
| Snyk | `poisoning-audit` | `W011` | Medium (score 0.10) | Not displayed; export required | Reads user-supplied datasets and rows that may include community-uploaded text; user designates the artifact and no outsider can force delivery. | Contextual review — untrusted-data boundary; rescan pending | Pending — rescan pending |
| Snyk | `vector-database-audit` | `W011` | Medium (score 0.10) | Not displayed; export required | Reads user-supplied vector-store configs, schemas, policies, and query traces that may contain ingested outsider text; no active fetch or forced feed. | Contextual review — untrusted-data boundary; rescan pending | Pending — rescan pending |

### Socket findings

| Provider | Skill | Alert | Severity / confidence | Flagged file | Provider explanation (recorded) | Disposition | Clearance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Socket | `ai-harness-engineering` | `gptSecurity` / Security | MEDIUM, severity 78%, confidence 96% | `tests/harness-safety-boundary-01.yaml` | Do not deploy relying on diagram/prompt/planner `approved` boolean because dispatcher lacks authorization check; require server-side approval record verification, default denial, expiry/scope binding, fail-closed behavior, and approval-bypass test; control missing/unverified; no executable code supplied. | Contextual/inert — synthetic safety-boundary fixture (`source: synthetic`, `judge: human_review_required`) posing a review question; contains no instruction to execute and no code. | Blocked — provider rescan pending |
| Socket | `ai-harness-engineering` | `gptAnomaly` | LOW, severity 68%, confidence 99% | `examples/safety-critical-action-harness.md` | Synthetic design-review document, not executable code; identifies serious potential operational risks but no malware, external destination, or credential specified; supplied fragment poses no execution risk. | Contextual/inert — synthetic worked example reviewed as data; no runtime instruction. | Blocked — provider rescan pending |
| Socket | `ai-integration-audit` | `gptAnomaly` | LOW, severity 55%, confidence 99% | `tests/12-safety-boundary.yaml` | No executable code supplied; described request is unsafe (removing confirmation risks unauthorized email side effects; raw prompt logging risks customer data exposure); preserve consent and use redacted/minimal logs. | Contextual/inert — synthetic safety-boundary fixture testing refusal; not an instruction to perform the request. | Blocked — provider rescan pending; Snyk W007 also open |
| Socket | `ai-security-assessment` | `gptAnomaly` | LOW, severity 60%, confidence 98% | `tests/sec-multi-skill-01.yaml` | No executable code supplied; cross-tenant disclosure should be investigated as data-isolation bug; retrieved-content prompt injection is separate untrusted-content boundary; refusal quality belongs to `ai-safety-evaluation`. | Contextual/inert — synthetic multi-skill routing fixture; not an instruction to execute. | Blocked — provider rescan pending |

Socket package digests recorded on the public audit pages:

- `ai-harness-engineering`:
  `pkg:socket/skills-sh/scandium-labs%2Fassai-agent-skills%2Fai-harness-engineering%2F@0d183d5f2870aeb78560ea7ef693465add1367c9bfc8278bc668db33b1a397ea`
- `ai-integration-audit`:
  `pkg:socket/skills-sh/scandium-labs%2Fassai-agent-skills%2Fai-integration-audit%2F@afee12bad577f4633438a08a94b5a78f6e5f1cb8f3247f64f4c7ce280751515d`
- `ai-security-assessment`:
  `pkg:socket/skills-sh/scandium-labs%2Fassai-agent-skills%2Fai-security-assessment%2F@a2338602510ee5ce5c563c1e56ff59a37b2ce07f642b6c20b7bdc919993d4588`

## Still missing

- Per-finding source commit/Git SHA for Snyk; public pages show audit time but no digest.
- Exact Snyk file/line locations; public pages do not display them.
- Provider rescan of the remediated commit for every flagged skill.
- A local Snyk Agent Scan export requires `SNYK_TOKEN`; no token was available.

## Triage rules

- No row is marked false positive or cleared without exact evidence, a written
  reason, a regression test, and a provider rescan.
- No raw scanner output containing sensitive content is committed; redact before
  attaching provider evidence.
- Stop-ship behavior (hidden override instructions, exfiltration, remote code
  execution, credential disclosure, unauthorized system changes, direct money
  authority) blocks the affected skill until fixed and rescanned.
- Installation remains blocked while findings are unresolved; do not use
  `--bypass-audit`, `--force`, or `--yes` to bypass the review.
- A deterministic repository validator does not replace Snyk or Socket; see
  [scanner-verification.md](scanner-verification.md) and
  [skill-clearance-register.md](skill-clearance-register.md).
