# Serving Boundary Controls

> **Source:** OWASP LLM and Agentic Top 10 2026; OWASP ASVS; ASSAI deployment review practice
> **Publisher:** OWASP; Scandium Labs
> **Version or date:** OWASP 2026 editions; guidance 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Review controls at the serving boundary where callers, gateways, runtimes, and
models meet. Check configuration and traces; do not send exploit traffic.

## Authentication and Authorization

- Is every model, admin, batch, and model-switch endpoint authenticated?
- Is tenant or user scope derived server-side from authenticated identity, not
  from a client-supplied header or field?
- Do role checks cover admin, support, evaluation, and debug paths, not only
  end-user chat?
- Are service accounts scoped to the minimal model, data, and log permissions?
- Are API keys, tokens, and sessions rotated and revocable? Are long-lived
  static keys avoided?
- Does authorization fail closed if policy lookup fails?

## Input Limits and Sanitization

- Request body size, header size, file size, attachment count, and schema limits.
- Token or context-window limits, output token caps, timeout, and cancellation.
- Content-type, encoding, archive handling, and upload scanning where files are
  accepted.
- Prompt or message field validation and length limits; reject malformed roles
  and unexpected fields.
- Tool and action arguments validated by schema before execution, with human
  approval for high-impact actions.
- Error responses do not reflect internal prompts, stack traces, or secrets.

## Output Handling

- Render model output as untrusted text; escape or sanitize HTML and Markdown
  where rendered.
- Do not auto-execute links, scripts, macros, or tool calls from model output
  without policy and approval.
- Check that citations or downloads cannot expose files outside the caller's
  scope.

## Rate Limits and Cost Controls

- Per-user, per-tenant, and global request and token limits.
- Concurrency limits, queue bounds, retry and backoff behavior, and timeout.
- Cost caps and alerts for spikes or abusive long prompts.
- Separate limits for expensive endpoints, batch jobs, and admin actions.
- Monitor for distributed abuse across accounts without silently blocking
  benign users.

## Isolation and Secret Path

- Network policies for runtime, model, vector store, logging, and outbound
  access; deny unnecessary egress.
- Runtime and process isolation between tenants or untrusted workloads.
- Secret source (vault or secret manager), injection at runtime, file and
  environment permissions, rotation, and absence from images, logs, and errors.
- Provider and model-access credentials scoped to the deployment; no shared
  personal keys.
- Debug and evaluation environments isolated from production data and keys.

## Review Checklist

- Are there alternate paths (websocket, SDK, admin, batch) that skip a control?
- Is the deployed runtime the same version and configuration as the manifest?
- Are limits enforced at the gateway and the application? Which one fails open?
- Can any response error reveal internal configuration?
- Are logs and monitoring capturing enough for response without storing secrets?
