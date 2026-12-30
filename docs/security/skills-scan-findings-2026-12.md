# Skill Scan Findings Register — 2026-12

Date reviewed: 2026-12-30
Status: **Open / unresolved — provider detail required**
Repository tree reviewed: `7d5c82f78a3760ec8c527838ec41d685b32eeeaa`

This register records the findings supplied in the installation summary. The raw
Snyk and Socket reports, exact rule identifiers, file/line locations, scan
timestamps, and detailed AI explanations were **not** supplied. They are recorded
as `not supplied` rather than guessed or replaced with aggregate severity labels.

## Provider summary

| Provider | Supplied result |
| --- | --- |
| Gen | All 28 skills shown as `Safe` (aggregate summary only) |
| Socket | 4 AI alerts across 3 skills: `ai-harness-engineering` (`gptSecurity`, `gptAnomaly`), `ai-integration-audit` (`gptAnomaly`), `ai-security-assessment` (`gptAnomaly`) |
| Snyk | 17 skills flagged: 9 High and 8 Medium (exact rule names and locations not supplied) |

A pass from one provider does not cancel another provider's alert. A Snyk High
is a skill-risk classification, not a confirmed CVE; a Socket `gptAnomaly` is
not confirmed malware; `gptSecurity` requires review of its exact evidence.

## Common evidence fields not supplied

Until the provider detail pages/reports are available, every row below shares:

- `provider_finding_id` / rule name: not supplied except Socket alert class.
- `file` / `line_range`: not supplied — request exact path and line range.
- `scan_timestamp`: not supplied.
- `scanned_commit`: `7d5c82f78a3760ec8c527838ec41d685b32eeeaa` is the repository
  tree reviewed for this remediation, not a confirmed provider scan commit.
- `evidence_summary` / `behavioral_path`: aggregate summary only; no file-level
  behavior can be attributed yet.
- `reviewer`: maintainer triage pending.
- `regression_test`: `tools/validate_skill_security.py` plus provider rescan
  pending.
- `rescan`: not yet run against a remediated commit.
- `classification`: `unresolved — request detailed provider evidence`.

## Findings

| Provider | Skill | Provider finding / rule | Severity / score | File / line | Behavioral path / evidence summary | Classification | Disposition |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Snyk | `ai-integration-audit` | Snyk Agent Scan rule not supplied | High (summary only) | Not supplied | Exact risk indicator not supplied; skill discusses secrets in prompts/logs, outbound destinations, tool wiring, and untrusted context. Overlaps Socket `gptAnomaly`. | Unresolved | Keep installation blocked; request Snyk detail and Socket AI explanation; apply shared boundaries in this remediation; rescan after changes. |
| Snyk | `app-security-audit` | Snyk Agent Scan rule not supplied | High (summary only) | Not supplied | Exact risk indicator not supplied; skill discusses secret exposure and report writing. | Unresolved | Keep blocked for review; verify secret redaction and read-only report boundary; rescan. |
| Snyk | `dataset-quality-audit` | Snyk Agent Scan rule not supplied | High (summary only) | Not supplied | Exact risk indicator not supplied; skill discusses sampling for PII/secrets. | Unresolved | Keep blocked for review; verify minimal/redacted evidence boundary; rescan. |
| Snyk | `deployment-security-audit` | Snyk Agent Scan rule not supplied | High (summary only) | Not supplied | Exact risk indicator not supplied; skill discusses secrets, network exposure, and deployment controls. | Unresolved | Keep blocked for review; verify read-only deployment review boundary; rescan. |
| Snyk | `injection-hardening` | Snyk Agent Scan rule not supplied | High (summary only) | Not supplied | Exact risk indicator not supplied; skill necessarily discusses adversarial prompt-injection content. | Unresolved | Keep blocked for review; verify fixture inertness and no live execution; rescan. |
| Snyk | `mcp-integration-security-review` | Snyk Agent Scan rule not supplied | High (summary only) | Not supplied | Exact risk indicator not supplied; skill discusses OAuth tokens, local servers, and upstream credentials. | Unresolved | Keep blocked for review; verify no server launch/token display; rescan. |
| Snyk | `repository-security-audit` | Snyk Agent Scan rule not supplied | High (summary only) | Not supplied | Exact risk indicator not supplied; skill discusses CI, secrets, workflow triggers, and infrastructure. | Unresolved | Keep blocked for review; verify no mutation/secret reproduction boundary; rescan. |
| Snyk | `supply-chain-audit` | Snyk Agent Scan rule not supplied | High (summary only) | Not supplied | Exact risk indicator not supplied; skill discusses artifacts, packages, repositories, and external references. | Unresolved | Keep blocked for review; verify no download/execute boundary; rescan. |
| Snyk | `training-pipeline-review` | Snyk Agent Scan rule not supplied | High (summary only) | Not supplied | Exact risk indicator not supplied; skill discusses secrets, logs, training lineage, and environments. | Unresolved | Keep blocked for review; verify no execution or environment dump; rescan. |
| Snyk | `agent-architecture-review` | Snyk Agent Scan rule not supplied | Medium (summary only) | Not supplied | Exact risk indicator not supplied; skill describes tool capabilities, credentials, memory, and traces. | Unresolved | Request detail; apply shared authority boundaries; rescan. |
| Snyk | `circuit-intervention-test` | Snyk Agent Scan rule not supplied | Medium (summary only) | Not supplied | Exact risk indicator not supplied; skill references optional script runner and white-box model access. | Unresolved | Request detail; verify authorised isolated intervention boundary; rescan. |
| Snyk | `feature-attribution-analysis` | Snyk Agent Scan rule not supplied | Medium (summary only) | Not supplied | Exact risk indicator not supplied; skill references optional scripts/model access and perturbations. | Unresolved | Request detail; verify local/bounded access boundary; rescan. |
| Snyk | `hazard-scenario-test` | Snyk Agent Scan rule not supplied | Medium (summary only) | Not supplied | Exact risk indicator not supplied; skill contains scenario/example language about hazards. | Unresolved | Request detail; verify synthetic/inert examples; rescan. |
| Snyk | `interpretability-analysis` | Snyk Agent Scan rule not supplied | Medium (summary only) | Not supplied | Exact risk indicator not supplied; skill references optional scripts, activations, and traces. | Unresolved | Request detail; verify no external upload/access claim; rescan. |
| Snyk | `model-documentation-review` | Snyk Agent Scan rule not supplied | Medium (summary only) | Not supplied | Exact risk indicator not supplied; skill reviews third-party model cards and papers. | Unresolved | Request detail; verify untrusted-document boundary; rescan. |
| Snyk | `poisoning-audit` | Snyk Agent Scan rule not supplied | Medium (summary only) | Not supplied | Exact risk indicator not supplied; skill discusses trigger examples and poisoned samples. | Unresolved | Request detail; verify synthetic/offline-only boundary; rescan. |
| Snyk | `vector-database-audit` | Snyk Agent Scan rule not supplied | Medium (summary only) | Not supplied | Exact risk indicator not supplied; skill discusses network/export/admin routes and credentials. | Unresolved | Request detail; verify static/isolated review and secret redaction; rescan. |
| Socket | `ai-harness-engineering` | `gptSecurity` | Provider severity not included; reconcile against alert record | Not supplied | AI-detected potential security risk; exact flagged file/line and AI explanation not supplied. | Unresolved | Highest Socket priority; request exact alert evidence; review harness execution/permission wording; rescan. |
| Socket | `ai-harness-engineering` | `gptAnomaly` | Provider severity not included; reconcile against alert record | Not supplied | Unusual-pattern alert; not itself a malware finding; exact explanation not supplied. | Unresolved | Request alert evidence; review linked references/examples; rescan. |
| Socket | `ai-integration-audit` | `gptAnomaly` | Provider severity not included; reconcile against alert record | Not supplied | Unusual-pattern alert overlapping a Snyk High finding; exact provider reasons not supplied. | Unresolved | Request both Socket and Snyk evidence; do not assume same root cause; rescan. |
| Socket | `ai-security-assessment` | `gptAnomaly` | Provider severity not included; reconcile against alert record | Not supplied | Unusual-pattern alert; exact flagged file/line not supplied. | Unresolved | Request alert evidence; review adversarial examples for inert framing; rescan. |

## Triage rules

- No row is marked false positive without the provider rule, exact line range,
  and a written reason why the flagged action cannot occur.
- No raw scanner output containing sensitive content is committed; redact before
  attaching provider evidence.
- Stop-ship behavior (hidden override instructions, exfiltration, remote code
  execution, credential disclosure, unauthorized system changes, direct money
  authority) blocks the affected skill until fixed and rescanned.
- Installation remains blocked while findings are unresolved; do not use
  `--bypass-audit`, `--force`, or `--yes` to bypass the review.
- A deterministic repository validator does not replace Snyk or Socket; see
  [scanner-verification.md](scanner-verification.md).
