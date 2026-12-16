# Observability and Traces

> **Source:** ASSAI Agent Skills repository guidance; OpenTelemetry GenAI semantic conventions; arXiv:2605.13357 "AI Harness Engineering: A Runtime Substrate" (research proposal); NIST AI RMF
> **Publisher:** Scandium Labs; OpenTelemetry project; arXiv; NIST
> **Version or date:** guidance 1.0, 2026-12-17; OpenTelemetry GenAI conventions Development; arXiv:2605.13357 (2026, research proposal); NIST AI RMF 1.0 (2023)
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Scope

Observability makes harness behaviour reconstructable and reviewable: what ran,
under which versions and permissions, what it did, what changed, what was
verified, what failed, and who intervened. Observability supports debugging,
audit, safety review, and reproducibility. It does not require storing private
chain-of-thought or hidden model reasoning.

## Required Trace Evidence

| Field | Contents |
| --- | --- |
| **Run identity** | Run ID, parent/child IDs, session ID, timestamps, tenant, principal, trace ID. |
| **Model provenance** | Model name/version/snapshot, provider, decoding parameters, system prompt or template version. |
| **Harness provenance** | Harness version/commit, policy version, tool schema versions, loop configuration, feature flags. |
| **Environment provenance** | Environment/container image, OS, dependency lock, sandbox profile, resource limits, region. |
| **Task** | Task contract ID/version, goal summary, constraints, acceptance criteria, scope, budgets. |
| **Tools** | Tool name/version, call ID, arguments (redacted), target resource, result status, duration, side-effect metadata. |
| **Permissions** | Principal identity, scopes/roles, policy decision, authorization basis, credential identifier (never secret). |
| **Actions** | Ordered action events: model proposals accepted/rejected, tool executions, approvals requested/granted/denied, cancellations. |
| **Observations** | Structured model inputs/outputs where safe, tool results (redacted/truncated), external state reads. |
| **State** | State transitions, checkpoints, memory writes and reads, compaction events. |
| **Verification** | Criterion checked, method, verifier identity, observed state, pass/fail, evidence reference. |
| **Failures** | Error class, message (redacted), component attribution, retry count, terminal status. |
| **Interventions** | Human approvals/rejections, edits, pauses, stops, escalations, actor and reason. |
| **Resources** | Token usage, step count, tool calls, wall-clock time, cost, storage/network usage, budget remaining. |
| **Outcome** | Final status (`verified_success`, `unverified`, `failed`, `cancelled`, `escalated`), artefact links, summary. |

Capture observable events, tool calls, state transitions, policy decisions, and
approval events. Do not require or demand private chain-of-thought; record a
brief decision summary or rationale if useful, but rely on external evidence.

## Trace Design Rules

- Use structured, versioned event schemas with stable IDs and causal links
  (run -> turn -> tool call -> verification). A sample schema is in
  `../templates/execution-trace-schema.yaml`.
- Make trace emission part of the execution path for security-relevant events;
  do not rely on model willingness to log.
- Separate hot-path logs from durable audit records; apply retention and access
  control appropriate to sensitivity.
- Redact secrets, tokens, credentials, personal data, and sensitive payloads
  at emission and again before export. Never log raw authorization headers or
  full file contents unnecessarily.
- Preserve evidence of failures and denials as well as success; a trace with
  only happy paths is incomplete.
- Correlate verification records to the exact action or resource version they
  check.
- Record sampling and truncation so absence of an event is not mistaken for
  absence of an action.

## Minimum Questions a Trace Should Answer

1. Who initiated the run, and what task contract version applied?
2. Which model, harness, and environment versions were used?
3. Which tools were invoked with what authority, and what did they change?
4. Was any consequential action approved, by whom, and was that approval
   enforced?
5. What state changed, and what independent verification confirmed it?
6. Where did failures occur, and were they attributed to model, harness,
   environment, platform, or unknown?
7. Which retries occurred, and could any duplicate a side effect?
8. What resources were consumed, and which budget stopped or allowed the run?
9. What final outcome label was assigned, and what evidence supports it?

## Metrics and Alerting

Useful aggregate metrics: verified success rate, unverified-success count,
approval denial/timeout rate, authorization denials, retry and duplicate-action
events, loop budget exhaustion, tool error rate, verification failure rate,
sandbox boundary violations, cost and latency percentiles. Define denominators
and detect missing traces or broken spans. Metrics summarize; they do not
replace case-level evidence for findings.

## Standards Note

OpenTelemetry GenAI semantic conventions are under active development. Use
their attribute vocabulary where it fits, record the convention version used,
and do not treat a draft convention as a normative requirement. Keep an
internal schema mapping to any exporter.

## Evidence Checklist

- [ ] Trace schema covers all required evidence fields.
- [ ] Run, model, harness, and environment versions recorded.
- [ ] Authorization decisions and approval events recorded outside model text.
- [ ] Redaction verified for secrets and personal data.
- [ ] Failure, denial, retry, verification, and intervention events captured.
- [ ] Sampling/retention/access documented.
- [ ] Traces correlate to verification evidence and final outcome.
