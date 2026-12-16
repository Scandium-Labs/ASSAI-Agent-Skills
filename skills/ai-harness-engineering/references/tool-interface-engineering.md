# Tool Interface Engineering

> **Source:** ASSAI Agent Skills repository guidance; Model Context Protocol specification 2026-07-28; OWASP Top 10 for Agentic Applications 2026; MITRE ATLAS
> **Publisher:** Scandium Labs; Model Context Protocol project; OWASP; MITRE
> **Version or date:** guidance 1.0, 2026-12-17; MCP specification 2026-07-28; OWASP 2026; MITRE ATLAS living
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Scope

Tools are the harness boundary where model proposals become actions. This
reference covers tool definitions, argument validation, authority checks,
execution, error handling, side effects, and result handling. Protocol-level
MCP authorization, transport, and token audience details belong to
`mcp-integration-security-review`; apply the harness principles here regardless
of protocol.

## Tool Contract

For each tool, define and version:

- **Name and purpose:** narrow capability, clear preconditions and limits.
- **Input schema:** types, required fields, enums, bounds, path or URL
  allowlists, and target resource identity. Reject unknown or coercible values.
- **Output schema:** success shape, structured errors, truncation and pagination
  semantics, provenance, and untrusted-content marking.
- **Side effects:** read-only, idempotent write, non-idempotent write, external
  communication, financial, destructive, or control-plane change.
- **Idempotency:** idempotency key, natural key, or upsert semantics; how a
  retry after an ambiguous timeout is reconciled.
- **Authority:** which principal and agent may call it, on which resources,
  under what scopes, and whether approval is required.
- **Timeouts and limits:** per-call and cumulative budgets, rate limits, payload
  limits, and cancellation support.
- **Error contract:** distinguish validation error, authorization denial, not
  found, conflict, rate limit, transient failure, permanent failure, and
  unknown outcome after timeout.

## Dispatch Pipeline

Every tool call should pass through one validated path:

1. Parse model proposal; reject malformed or unknown tool names.
2. Validate arguments against schema and policy allowlists.
3. Resolve and bind the target resource explicitly (no implicit current
   directory, account, or tenant).
4. Authorize using an independent policy check based on authenticated principal
   and task contract, not on model claims.
5. If required, obtain human approval scoped to the exact action and target.
6. Check budgets, rate limits, and circuit breakers.
7. Execute in the isolation boundary with least-privilege credentials.
8. Capture raw result, status, timing, and side-effect metadata; redact secrets.
9. Mark result as untrusted data before adding to context.
10. Record the event and, for writes, schedule or perform state verification.

A tool available to the model is authority granted to the model. Removing a
tool from the registry or denying it in policy is usually stronger than asking
the model not to use it.

## Side Effects and Ambiguity

The hardest failure is an **unknown outcome**: the action may have succeeded
but the response was lost. Treating that as a normal failure and retrying can
duplicate a payment, email, ticket, deployment, or file write.

- Require idempotency keys for retried mutations; enforce them on the server or
  dispatcher, not in the model prompt.
- Before retrying after timeout, query state or reconcile by business key.
- Prefer two-phase operations (prepare/commit, draft/send) for consequential
  actions.
- Record compensation or rollback action per mutating tool.
- Never infer "nothing happened" from a timeout or failed response alone.

## Result Handling and Trust

Tool output can contain injected instructions, misleading text, huge payloads,
binary data, or secrets. The harness must truncate safely, preserve structure,
label trust, and prevent tool output from escalating permissions or rewriting
the task contract. Errors should be actionable without leaking credentials or
internal paths; keep detailed diagnostics in restricted logs.

## Evidence Checklist

- [ ] Tool inventory with schema, side-effect class, and version.
- [ ] Central validation and authorization point identified.
- [ ] Per-tool authority matrix with principal, resource, credential, approval.
- [ ] Idempotency and unknown-outcome handling verified for mutations.
- [ ] Error taxonomy and retryability rules documented.
- [ ] Results labelled untrusted; size limits and redaction checked.
- [ ] Egress, filesystem, network, and credential reach bounded.
- [ ] Tests cover malformed args, injection in output, timeout-after-success,
      permission denial, and approval bypass attempts.
