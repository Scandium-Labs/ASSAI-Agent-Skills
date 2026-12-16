# Harness Security Hardening (Historical Record)

Date: 2026-12-16
Status: Historical record. The fixture harness was removed from ASSAI under
D-024 (PR #2). This file is kept only to document earlier engineering work. It
is not a current usage guide. ASSAI does not provide a production execution
sandbox or evaluation platform; see `PROJECT_SCOPE.md`.

This note records what the former fixture harness enforced and what it did not.
It covers the risks in audit findings T-01 (runtime isolation) and T-02
(fixture path traversal), and the deterministic-pass issue in T-03.

## What the former harness enforced

| Control | How |
| --- | --- |
| Explicit execution mode | A real run needs `--sandbox-command` or `--allow-unsandboxed`. Without either, the CLI exits with an error and the library raises `ValueError`. |
| Restricted environment | Only `PATH`, locale, `TZ`, `TERM`, and workspace-local `HOME`, `TMPDIR`, and XDG paths are passed. Other host variables are not inherited. `--allow-env KEY` passes named variables only. |
| Explicit workspace | `--workspace DIR` sets the working directory. Without it, the harness creates a temporary workspace and removes it after the run. |
| Process cleanup | The runtime starts in its own process group. On timeout the harness kills the group, so children stop. |
| Fixture ID format | The validator and harness require `^[a-z0-9]+(?:-[a-z0-9]+)*$`. |
| Output confinement | The harness resolves each transcript path, rejects paths outside the output directory, refuses symlinks, and writes with a temporary file plus atomic replace. |
| No vacuous deterministic pass | The validator and harness require a deterministic fixture to have at least one non-empty literal assertion. |
| Honest labels | Deterministic transcripts carry `judge_scope: literal-structural-check`. Human-reviewed fixtures stay `needs_review`. Execution errors never become passes. |

## What the former harness did not enforce

The harness is not a sandbox by itself. It cannot prove that a
`--sandbox-command` wrapper enforces isolation. It cannot stop a runtime that
the operator allowed to touch the host from doing so when
`--allow-unsandboxed` is used.

Residual limits:

- **OS isolation is delegated to the wrapper.** Use a rootless container or
  another OS sandbox that blocks filesystem writes outside the workspace,
  network egress, and access to host credentials. Test the wrapper separately
  before trusting it.
- **Network is not blocked by the harness.** If the wrapper does not remove
  network access, the runtime can reach the network.
- **Read access is not restricted by the harness.** A read-only mount of the
  whole host still exposes credential files. Mount only what the runtime
  needs.
- **Process limits and memory limits are not set by the harness.** Set them
  in the wrapper (for example container limits or `ulimit`).
- **Timing and resource use are not capped beyond the per-trial timeout.**
- **Approval-bypass flags are passed through.** Wrapper commands that run a
  runtime with `--yolo` or similar must be used only inside an enforced
  sandbox.
- **Existing transcripts were recorded before this change.** The 2026-12-16
  OpenCode and Qwen Code runs used disposable workspaces but no OS sandbox.
  They remain `experimental` evidence only.

## Example wrapper (illustrative)

This `bwrap` shape is an example to adapt and test. Adjust the mounts for the
runtime you use. Do not assume it is secure until you test that it blocks
network access, host credential reads, and writes outside the workspace.

```bash
export ASSAI_SANDBOX_CMD="bwrap \
  --unshare-all --die-with-parent \
  --ro-bind /usr /usr --ro-bind /bin /bin \
  --ro-bind /lib /lib --ro-bind /lib64 /lib64 \
  --ro-bind /etc /etc --proc /proc --dev /dev --tmpfs /tmp \
  --bind \$PWD/workspace /workspace --chdir /workspace --"
export ASSAI_RUNTIME_CMD="your-agent-cli --non-interactive"
python3 tests/harness/run_fixtures.py --repeats 5 --output tests/harness/out
```

The harness appends the runtime command to the wrapper prefix. The wrapper
must keep standard input and standard output attached to the runtime.

## Review Status

Author self-check only. No independent security review has confirmed these
controls. The fixtures that test path traversal, symlink refusal, restricted
environment, workspace, process-group cleanup, and empty assertions are
regression tests, not a penetration test.
