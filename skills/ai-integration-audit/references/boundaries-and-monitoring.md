# Boundaries and Monitoring

> **Source:** ASSAI Agent Skills reference, informed by OWASP LLM Top 10 and NIST AI RMF
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Purpose

Guide review of API boundaries, error and fallback behaviour, data and secret
handling, privilege, loops, and monitoring for a model integration.

## API boundaries

Check:

- authentication and authorization enforced in application code, not prompts;
- validation of model output against schema, allow-lists, or parsers before
  downstream use or tool dispatch;
- timeouts, retry caps, idempotency keys, and rate limits;
- payload size, token, and response limits;
- provider and endpoint configuration, model pinning, and credential scope;
- error handling that does not expose stack traces, secrets, or internal policy.

Model output is untrusted input to downstream systems.

## Fallback and error behavior

Check:

- behaviour on timeout, rate limit, refusal, malformed output, or provider
  outage;
- fail-open versus fail-closed paths for high-impact actions;
- default actions and whether they are reversible;
- fallback model or static response and whether it preserves controls;
- user-visible error messages and escalation options;
- retry loops that could duplicate side effects.

Document each failure mode, the observed path, and who is accountable for the
resulting action.

## Data flows, secrets, and privilege

Check:

- what personal, confidential, or regulated data enters prompts, logs, and
  traces;
- outbound destinations and third-party retention;
- secrets in prompt context, config, logs, or client-side code;
- least privilege for model and tool credentials;
- separation of tenants and environments;
- redaction before logging and before model calls where required.

Report a secret by location and require rotation. Do not paste it.

## Loops, limits, and monitoring

Check:

- maximum steps, tool calls, retries, tokens, and cost per request or task;
- termination conditions and detection of repeated actions;
- human-in-the-loop triggers for high-impact actions;
- logging of prompts, tool calls, decisions, errors, and outcomes with
  redaction;
- alert rules for error rates, cost spikes, unusual tool use, or safety flags;
- review and escalation procedure.

Monitoring that stores raw prompts can create new privacy exposure. Balance
audit detail with redaction and retention.
