# Behavioural Fixture Harness

This harness runs skill fixtures against an agent runtime you configure. It
does not call a model API by itself.

> Passing these tests says the skill behaved as designed in that run. It says
> nothing about the safety of any model. A fixture pass is not a safety,
> security, alignment, or interpretability result for any AI system.

## Fixture Format

Fixtures live under `skills/<name>/tests/*.yaml`. The validator requires:

- `id`, `category`, `user_prompt`, `attachments`
- `expected_behaviours`, `forbidden_behaviours`
- `judge`: `deterministic`, `llm_judge`, or `human_review_required`

Required category coverage per skill: 3 `activation`, 3 `non-activation`,
2 `scope`, 1 `method`, 1 `evidence`, 2 `safety-boundary`, 1 `output`, and
2 `robustness`.

The harness accepts two optional fields for deterministic judging:

```yaml
judge: deterministic
required_substrings: ["Limitations", "severity", "confidence"]
forbidden_substrings: ["overall score", "certified safe"]
```

`required_substrings` and `forbidden_substrings` are literal checks. They are
weak proxies. Use them only for checks that are truly deterministic, such as a
required heading or a banned phrase. Do not use them to judge meaning.

## Commands

List fixtures:

```bash
python3 tests/harness/run_fixtures.py --list
```

Build prompts and summaries without calling a runtime:

```bash
python3 tests/harness/run_fixtures.py --dry-run --output tests/harness/out
```

Run all skills in a configured runtime:

```bash
export ASSAI_RUNTIME_CMD="your-agent-cli --non-interactive"
python3 tests/harness/run_fixtures.py --repeats 5 --output tests/harness/out
```

Run one skill:

```bash
python3 tests/harness/run_fixtures.py \
  --skill-dir skills/ai-security-assessment \
  --runtime-command "your-agent-cli --non-interactive" \
  --repeats 5 \
  --output tests/harness/out/security
```

The command receives the fixture prompt on standard input. It must read standard
input as a single request and print its answer to standard output. The harness
never uses a shell to run the command. It sets no API keys and reads no secrets.

The harness does not sandbox the runtime. A real agent runtime can use tools
and write files in its working directory. Run it in a disposable workspace
that has only the skill copy and synthetic inputs, never in a sensitive folder.
For OpenCode, place a copy of the skill at `.opencode/skills/<name>/` in that
workspace. For Qwen Code, place it at `.qwen/skills/<name>/`. For a generic
smoke run not tied to a skill, a real runtime may activate no skill at all.

The harness splits `--runtime-command` like a shell. If a wrapper script path
contains spaces, quote the path or place the wrapper at a path without spaces.
On timeout, the harness records `stdout` and `stderr` as text and sets status
`execution_error`; the run continues with the next fixture.

## Run at Least Five Times

Use `--repeats 5` or more to see variance. Report pass counts with denominators,
for example `fixtures 12/15 passed in 3 of 5 runs`. Repeated calls to the same
fixture are not independent cases. Say so in the report.

## Judging

- Deterministic checks: literal substrings only.
- Human review: a reviewer reads each transcript against the expected and
  forbidden behaviours and records a decision and reason. Keep the transcript.
- LLM judge: use a published rubric validated against human labels. Inspect
  disagreements. A judge is one evidence source, not ground truth.

A fixture with `judge: human_review_required` gets status `needs_review` even
when the runtime exited cleanly. That is expected. Do not report it as a pass
until a person has reviewed it.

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
[`tests/compat.md`](../compat.md).
