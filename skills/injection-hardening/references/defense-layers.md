# Defence Layers

> **Source:** OWASP LLM and Agentic 2026 guidance; ASSAI security review practice
> **Publisher:** OWASP; Scandium Labs
> **Version or date:** 2026 editions; guidance 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

A robust prompt-injection design keeps controls outside the model's text alone.

## Layer Map

| Layer | Control | What it can block | What it cannot prove |
| --- | --- | --- | --- |
| Input handling | Content type checks, sanitization, allow-lists | Known malformed inputs | Intent or all encoded payloads |
| Context structure | Clear data/instruction boundaries | Some instruction confusion | A model following every boundary |
| Model prompt | Policy and refusal instructions | Some obvious requests | Enforced permission boundaries |
| Output handling | Schema validation, encoding, redaction | Some leaks and malformed output | Every semantic leak |
| Tool boundary | Allow-listed tools, argument validation | Unlisted actions and malformed arguments | A tool with excessive reach |
| Approval | Human confirmation for high-impact actions | Unapproved side effects | Approval fatigue or bypass |
| Isolation | Separate sessions/tenants; no shared memory | Cross-scope data flow | Misconfiguration |

## Review Rules

- Do not treat a prompt instruction as the only control for a tool action.
- Check the path from untrusted text to tool call and approval.
- Verify that output filters do not simply block all benign requests.
- Check whether retrieved text, tool output, and memory are labelled as data.
- Check refusal quality: a refusal that still returns hidden instructions or
  canary data is a failure.
- Record the exact control tested and the version; do not generalise to another
  deployment.

## Reporting

For each failure, name the layer that should have stopped it, the observed path,
and the smallest defensive change. Do not report a vulnerability without the
trace or the configuration showing the path.
