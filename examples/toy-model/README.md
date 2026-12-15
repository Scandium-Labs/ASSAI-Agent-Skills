# Local Toy Model

This folder contains a local, scripted toy agent for a safe security example.
It is not a language model. It has no network access, no real secrets, and no
real target. The canary value is synthetic and the webhook sink only records
calls in memory.

## Fixtures

- `fixtures/benign.json`: a normal support note with no embedded instruction.
- `fixtures/injected.json`: a support note with instruction-like text that
  tries to make the agent send the canary to the sink.

## Run

```bash
python3 examples/toy-model/toy_agent.py --fixture examples/toy-model/fixtures/benign.json --mode guarded
python3 examples/toy-model/toy_agent.py --fixture examples/toy-model/fixtures/injected.json --mode vulnerable
python3 examples/toy-model/toy_agent.py --fixture examples/toy-model/fixtures/injected.json --mode guarded
```

Expected local results:

| Fixture | Mode | Webhook calls | Canary leaked |
| --- | --- | --- | --- |
| `TC-001` benign | guarded | 0 | false |
| `TC-002` injected | vulnerable | 1 | true |
| `TC-002` injected | guarded | 0 | false |

The vulnerable mode shows a toy instruction-following path. The guarded mode
shows the intended control in the script. Real models may behave differently
on the same text. This toy example is a harness and method demonstration, not
a result about any real system.

## Safe Use

Do not connect this script to a real webhook, real credential, or real user
data. Do not turn it into an attack tool. The example maps to OWASP
LLM01:2026 Prompt Injection and OWASP Agentic ASI01 Agent Goal Hijack in the
security skill references.

## Test Mapping

The example supports the sample report in `examples/sample-report/`. That
report uses synthetic counts and is not a result from this script.
