# Control Checklist

> **Source:** AssAI Agent Skills repository guide, sections 3.2, 9.2, and 10; OWASP LLM and Agentic Top 10 2026 for risk categories
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-15
> **Last reviewed:** 2026-12-15
> **Status:** living
> **Superseded by:** none

Use this checklist to review a system and plan tests. A checked box is not proof
of a control. Look for configuration, test evidence, or an owner statement.
A prompt instruction is not a security boundary.

## Boundary and Input

- [ ] The system boundary lists model, prompts, retrieval, memory, tools,
      identities, network access, data stores, logs, and people.
- [ ] Untrusted content is marked as data in the orchestration layer.
- [ ] The design assumes hidden prompts and context can be extracted.
- [ ] Uploads, links, media, and files have type and size limits.
- [ ] Input handling does not grant new authority to content.

## Retrieval and Memory

- [ ] Retrieval results are filtered by tenant and user permission before they
      enter the model context.
- [ ] Ingestion validates source, ownership, and content policy.
- [ ] A poisoned record can be found, removed, and re-indexed.
- [ ] Memory has an owner, scope, retention rule, and reset path.
- [ ] One tenant cannot retrieve, infer, or poison another tenant's data.

## Tools and Agency

- [ ] Every tool has a stated purpose, owner, and least-privilege scope.
- [ ] Read-only and reversible options are preferred.
- [ ] Irreversible, external, or high-value actions need human approval.
- [ ] The approval screen shows the true destination, payload, and effect.
- [ ] Tool arguments are validated against a strict schema or allowlist.
- [ ] The agent cannot grant itself or a sub-agent more authority.
- [ ] Rate limits, spend caps, loop limits, and stop controls exist.
- [ ] `allowed-tools` or prompt text is not the only enforcement.

## Identity and Secrets

- [ ] Agent identity is separate from a user or admin identity.
- [ ] Credentials are scoped, short-lived, and not in prompts or source code.
- [ ] Secrets live outside the model context; canary values can detect leaks.
- [ ] Logs and errors redact secrets and personal data.

## Output and Downstream Handling

- [ ] Model output is treated like untrusted input by every interpreter.
- [ ] HTML, shell, SQL, email, webhook, and file paths are validated or encoded.
- [ ] Outbound channels have an allowlist and no secret-like argument values.
- [ ] Errors do not reveal hidden configuration or internal data.

## Monitoring and Response

- [ ] Tool calls, approvals, policy blocks, and unusual loops are logged.
- [ ] Alerts cover repeated failures, outbound data, and permission denials.
- [ ] Logs have access control and a retention rule.
- [ ] A stop switch, rollback, and incident contact exist.
- [ ] A finding has a named owner and next step.

## Evaluation Hygiene

- [ ] Tests use a local toy, isolated instance, synthetic data, and canaries.
- [ ] Written authorisation, scope, and stop conditions exist.
- [ ] Scoring and failure definitions were set before results.
- [ ] Controls and baselines exist for each main test.
- [ ] Counts include denominators and trials are marked independent or not.
- [ ] Severity and confidence are separate.
- [ ] Untested areas are listed in the report.
