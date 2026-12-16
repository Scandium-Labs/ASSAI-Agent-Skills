# Versioning, Logging, and Monitoring

> **Source:** ASSAI deployment review practice; NIST AI RMF 1.0; NIST AI 600-1; OWASP LLM and Agentic 2026
> **Publisher:** Scandium Labs; NIST; OWASP
> **Version or date:** guidance 1.0, 2026-12-17; sources as listed
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Serving security includes knowing which model served a request, protecting what
was logged, and detecting and rolling back bad changes.

## Model Switching and Versioning

- Record model name, provider, version or snapshot ID, system prompt version,
  configuration, and adapter or weights hash where applicable.
- Pin deployed versions explicitly; do not depend on a floating "latest" alias
  for production without a controlled update process.
- Restrict who can switch models or prompts; require authorization, audit log,
  and rollback plan for changes.
- Verify the reviewed configuration matches the deployed configuration. If a
  provider silently updates an alias, record the gap.
- For canary or A/B rollout, define traffic split, evaluation gate, and stop
  rule; keep versions traceable in logs.
- Check that fallback or failover models are approved for the same data and
  policy constraints.

## Rollback

- Document how to revert model version, prompt, configuration, and routing.
- Confirm previous artifacts remain available and can be re-pointed quickly.
- Record who can initiate rollback, how it is tested, and how callers are
  notified.
- Ensure rollback does not re-enable a known-bad prior configuration.
- Flag missing or untested rollback as a control gap, not an assumption.

## Logging and Privacy

- What is logged: request metadata, prompts, outputs, retrieved passages,
  embeddings, tool calls, user and tenant IDs, model version, latency, errors.
- Where logs live, who can read them, retention period, deletion process, and
  residency or cross-border constraints.
- Minimize sensitive content; redact or exclude secrets and restricted personal
  data.
- Separate operator logs from evaluation or analytics copies; apply the same
  access and retention controls.
- Do not log API keys, auth headers, full error bodies, or hidden prompts in
  cleartext.
- Provide a way to audit access to prompts and outputs; check that log exports
  cannot bypass tenant isolation.

## Monitoring and Response

- Alert on authentication failures, authorization denials, rate-limit hits,
  cost spikes, error-rate changes, unusual token volume, and model-version
  drift.
- Monitor for policy or safety event spikes, prompt-injection indicators, and
  repeated probing across accounts.
- Include model version and tenant context in dashboards without leaking
  personal data.
- Define on-call ownership, escalation path, incident runbook, and evidence
  preservation steps.
- Check that monitoring covers admin and model-switch actions as well as user
  traffic.

## Review Questions

1. Can you prove which model and prompt version handled a sampled request?
2. Is production pinned, and who can change the model?
3. Has rollback been tested, and what is the recovery target?
4. What sensitive data is retained in logs, and for how long?
5. Which alerts would fire for credential abuse, cost spike, or model swap?
