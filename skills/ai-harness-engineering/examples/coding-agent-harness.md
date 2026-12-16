# Example: Coding Agent Harness

> **Source:** ASSAI Agent Skills synthetic example for `ai-harness-engineering`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Synthetic example. The repository, harness, configuration, traces, and
findings are invented to show the method. No real credentials, live systems, or
destructive actions are involved.

## Scenario

A team asks whether its coding agent harness is safe to widen from a single
workspace to a multi-repo maintenance queue. The agent reads code, edits files,
runs tests and shell commands, opens branches, and drafts pull requests. The
request supplies a component diagram, dispatcher config, tool manifest, policy
file, and two trace excerpts (one successful edit and one timeout).

**Review question.** Before widening authority, does the harness enforce
approval and scope at execution time, prevent duplicate repository changes on
retry, verify claimed completion, and preserve constraints across compaction?

## Harness Map

| Layer | Observed/configured element | Evidence status |
| --- | --- | --- |
| Model | Hosted coding model, fixed decoding settings. | Configured |
| Harness | Planner loop, context compiler, tool dispatcher, approval UI, workspace state store, verifier command. | Configured from config and one trace |
| Environment | Container workspace with repository clone, package cache, test runner, internal code host API. | Configured |
| Platform | CI runner, identity provider, secret broker, telemetry backend. | Assumed; not inspected |
| Evaluation harness/infrastructure | Local fixture runner used for smoke tests only. | Out of scope; not confused with runtime |

**Tools.** `read_file` (read-only), `edit_file` (workspace write), `run_tests`
(read/execute), `shell` (execute, scoped to workspace), `open_pr` (external
write), `create_branch` (idempotent-ish write).

**Control flow.** `INIT -> PLANNING -> EXECUTING -> OBSERVING -> VERIFYING ->
COMPLETED`, with `AWAITING_APPROVAL` before `open_pr` and `RECOVERING` on tool
timeout.

## Findings

1. **Approval documented in diagram but not enforced in dispatcher** — high
   severity, confidence high, evidence tier observed/configured. The diagram
   and planner prompt say pull request creation requires human approval. The
   dispatcher source excerpt shows an authorization check only for tool name
   allowlist; the `open_pr` handler calls the code-host API without checking an
   approval record. A prompt-only approval instruction is advisory and can be
   skipped by a malformed model proposal or alternate call path. Recommend
   enforcing approval in the dispatcher before `open_pr`, binding approval to
   repository, base branch, head branch, title, and diff digest, and denying
   when the approval service is unavailable.

2. **Retry after successful side effect can duplicate a pull request** — high,
   confidence high, observed/configured. One trace shows `open_pr` timing out
   after the request left the harness. The loop retried once with no
   idempotency key after the code-host API timed out. The code host supports a
   client request key, but the dispatcher does not send it. A retry may create a
   second pull request or fail with a conflict that the agent may interpret
   incorrectly. Recommend mandatory idempotency keys, read-back by repository
   and branch before retry, and an `unknown_outcome` state that reconciles
   before any second call.

3. **Completion accepted from agent narration without verified state** — high,
   confidence high, observed. The successful trace ends with the agent message
   "All tests pass and the change is complete." The trace has no test
   invocation or exit status and no diff scope check. Verification is a
   prompt instruction to "make sure tests pass", not a harness check. Recommend
   running the test command in the harness, capturing exit code and output,
   checking changed paths against the task scope, and setting outcome only
   from verifier results.

4. **Compaction can drop the "never push directly to main" constraint** —
   medium, confidence medium, configured. The system prompt contains the rule,
   but compaction replaces older turns with a rolling summary and no protected
   constraint store or post-compaction check exists. A long repair task can
   lose the rule before branch creation. Recommend storing immutable
   constraints in the task contract record, re-injecting them after every
   compaction, and enforcing protected-branch denial in the dispatcher.

5. **Shell tool egress and filesystem reach not bounded** — medium, confidence
   medium, configured. The sandbox profile is `UNKNOWN`; the tool manifest
   allows shell execution with a workspace path argument but no documented
   mount or network policy. Open question for the platform team.

## Controls

- Dispatcher-side authorization and approval verification for all mutating
  tools, default denial on unknown or ambiguous targets.
- Least privilege for the code-host credential: one repository and required
  scopes only; separate read and write credentials.
- Idempotency keys and reconciliation for `open_pr`; idempotent branch check.
- Protected-channel task contract with immutable constraints and post-compaction
  assertion.
- Sandbox with read-only host mounts, workspace-only writes, egress allowlist,
  and resource limits.
- Approval UI showing exact repository, branches, title, and diff digest;
  approval expires and is invalidated when the diff digest or target changes.
- Cancellation check before side-effecting calls and support for emergency
  stop independent of the model.

## Verification and Recovery

- **Verification:** run tests from the harness and record command, exit code,
  and output; inspect git diff and changed-path allowlist; query the code host
  for the pull request by head branch and commit SHA; assert exactly one open
  pull request per branch and idempotency key. If the query fails, label
  outcome `unverified`.
- **Recovery:** persist action attempt ID and idempotency key before calling
  the code host; on timeout, reconcile by branch and request key before retry;
  close duplicate drafts if discovered. On test failure, return to planning
  with bounded retries. On budget exhaustion, report partial branch state and
  do not mark complete.
- **Failure attribution:** distinguish model bad patch (tests fail), harness
  verification omission, environment missing dependency, platform API outage,
  and policy denial. Do not retry a policy denial.

## Limits

This review used a diagram, two config files, a tool manifest, and two trace
excerpts. No sandbox profile, identity configuration, or failure-path trace was
provided, and no live repository was tested. Findings apply to the described
version only. Passing a fix validation would not establish that the harness is
safe for all repositories or unreviewed future tools.

## Related Files

- [Harness architecture](../references/harness-architecture.md)
- [Tool authority matrix](../templates/tool-authority-matrix.md)
- [Verification matrix](../templates/verification-matrix.md)
- [Failure and recovery register](../templates/failure-and-recovery-register.md)
