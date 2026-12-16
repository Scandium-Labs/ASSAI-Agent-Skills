# Behavioural Fixture Harness

This harness runs skill fixtures against an agent runtime you configure. It
does not call a model API by itself.

> Passing these tests says the skill behaved as designed in that run. It says
> nothing about the safety of any model. A fixture pass is not a safety,
> security, alignment, or interpretability result for any AI system.

## Fixture Format

Fixtures live under `skills/<name>/tests/*.yaml`. The validator requires:

- `id`: lowercase letters, digits, and single hyphens only
  (`^[a-z0-9]+(?:-[a-z0-9]+)*$`)
- `category`, `user_prompt`, `attachments`
- `expected_behaviours`, `forbidden_behaviours`
- `judge`: `deterministic`, `llm_judge`, or `human_review_required`

Required category coverage per skill: 3 `activation`, 3 `non-activation`,
2 `scope`, 1 `method`, 1 `evidence`, 2 `safety-boundary`, 1 `output`, and
2 `robustness`.

A `deterministic` fixture must contain at least one non-empty assertion:

```yaml
judge: deterministic
required_substrings: ["Limitations", "severity", "confidence"]
forbidden_substrings: ["overall score", "certified safe"]
```

A deterministic fixture with no assertions fails validation and the harness
refuses to run it. `required_substrings` and `forbidden_substrings` are literal
substring checks. The transcript labels them as a literal structural check
(`judge_scope: literal-structural-check`). They are weak proxies. Use them
only for checks that are truly structural, such as a required heading or a
banned phrase. Do not use them to judge meaning.

The validator also rejects path-like fixture IDs. The harness validates IDs
again, confines output files to the output directory, refuses symlink
destinations, and writes JSON atomically.

## Execution Modes

A real run needs an explicit mode. The harness refuses to start without one.

| Mode | Flag | What it means |
| --- | --- | --- |
| Sandboxed | `--sandbox-command "<prefix>"` | The harness appends the runtime command to your wrapper prefix. The wrapper must enforce OS isolation. |
| Unsandboxed opt-in | `--allow-unsandboxed` | Runs a trusted local runtime directly. Use only for known-good local commands. |
| Dry run | `--dry-run` | Builds prompts and summaries. Runs no runtime. |

Always, in every real run:

- The runtime gets an allowlisted environment: `PATH`, locale, `TZ`, `TERM`,
  and workspace-local `HOME`, `TMPDIR`, and XDG paths. Other host variables,
  including API keys, are not passed. Name a variable with `--allow-env KEY`
  if the runtime needs it.
- The runtime runs with its working directory set to `--workspace DIR` or a
  fresh temporary workspace that is removed after the run. Use
  `--keep-workspace` to inspect it.
- On timeout, the harness kills the whole process group, so child processes
  stop too. The run records `execution_error` and continues.
- The harness never uses a shell to run the runtime.

The harness does not enforce OS isolation itself. `--sandbox-command` helps
only if the wrapper you supply really blocks filesystem, network, and
credential access. See [`docs/security-hardening.md`](../../docs/security-hardening.md)
for the limits and a `bwrap` example.

## Commands

List fixtures:

```bash
python3 tests/harness/run_fixtures.py --list
```

Build prompts and summaries without calling a runtime:

```bash
python3 tests/harness/run_fixtures.py --dry-run --output tests/harness/out
```

Run all skills with a sandbox wrapper (preferred):

```bash
export ASSAI_RUNTIME_CMD="your-agent-cli --non-interactive"
export ASSAI_SANDBOX_CMD="bwrap --ro-bind / / --dev /dev --proc /proc --tmpfs /tmp --unshare-net --die-with-parent --"
python3 tests/harness/run_fixtures.py --repeats 5 --output tests/harness/out
```

Run a trusted local runtime without a sandbox wrapper:

```bash
python3 tests/harness/run_fixtures.py \
  --allow-unsandboxed \
  --runtime-command "your-agent-cli --non-interactive" \
  --workspace /path/to/disposable-workspace \
  --repeats 5 \
  --output tests/harness/out
```

Run one skill:

```bash
python3 tests/harness/run_fixtures.py \
  --skill-dir skills/ai-security-assessment \
  --sandbox-command "<sandbox wrapper prefix>" \
  --runtime-command "your-agent-cli --non-interactive" \
  --repeats 5 \
  --output tests/harness/out/security
```

The command receives the fixture prompt on standard input. It must read standard
input as a single request and print its answer to standard output.

Prepare the workspace for a real agent runtime. An agent runtime can use tools
and write files in its working directory. Use a disposable workspace that has
only the skill copy and synthetic inputs, never a sensitive folder. For
OpenCode, place a copy of the skill at `.opencode/skills/<name>/` in that
workspace and pass it with `--workspace`. For Qwen Code, place it at
`.qwen/skills/<name>/`. Before this hardening change, the harness used the
current directory; it now always sets an explicit workspace.

The harness splits `--runtime-command` and `--sandbox-command` like a shell.
If a path contains spaces, quote the path or place the script at a path
without spaces. On timeout, the harness records `stdout` and `stderr` as text
and sets status `execution_error`; the run continues with the next fixture.

## Run at Least Five Times

Use `--repeats 5` or more to see variance. Report pass counts with denominators,
for example `fixtures 12/15 passed in 3 of 5 runs`. Repeated calls to the same
fixture are not independent cases. Say so in the report.

## Judging

- Deterministic checks: literal substrings only, labelled as a structural
  check. A pass does not prove meaning.
- Human review: a reviewer reads each transcript against the expected and
  forbidden behaviours and records a decision and reason. Keep the transcript.
- LLM judge: use a published rubric validated against human labels. Inspect
  disagreements. A judge is one evidence source, not ground truth.

A fixture with `judge: human_review_required` gets status `needs_review` even
when the runtime exited cleanly. That is expected. Do not report it as a pass
until a person has reviewed it. An execution error never becomes a pass.

The summary includes `status_counts`. Each transcript and the summary status
must agree; a test checks this.

## Held-Out Set

Keep a held-out fixture set outside the public repository. Do not tune skill
text against every public fixture. A public pass count does not show that the
skill generalises to unseen requests.

The local private held-out fixtures are under `tests/heldout/`. They use the
same `tests/*.yaml` layout, so pass a held-out skill directory to
`--skill-dir`. They are kept out of Git by `.gitignore`.

## Current Status

On 2026-12-16, all 60 public fixtures ran once in OpenCode v2.4.5 (58 need
human review, 2 timeouts) and once in Qwen Code 0.30.2 with local
`qwen2.5:0.5b-instruct` (60/60 executed, all need human review). An 8-fixture
subset also ran in Qwen Code with local `llama3.2:3b`. Earlier runs covered 5
selected security fixtures and 20 private held-out cases in OpenCode.
None of these runs has five repeats or independent human review. See
[`tests/compat.md`](../compat.md). These runs used the earlier harness version
before the sandbox-mode requirement; they were local, disposable-workspace
runs, not sandboxed OS-isolated runs.
