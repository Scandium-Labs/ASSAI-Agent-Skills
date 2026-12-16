# Worked Example: AI Integration Audit

> **Source:** ASSAI Agent Skills example for `ai-integration-audit`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Synthetic example. The integration, models, and findings are invented.

## Strong Example

**Audit excerpt.** Integration `support-assistant` v2.3, model pinned to a
recorded provider version. Call path: user message → prompt assembler → retrieval
→ model → output parser → tool dispatcher. System and developer prompts are
versioned; retrieval passages are wrapped in an untrusted-data block. Output is
validated against a JSON schema before display. Three tools exist: `lookup_order`
(read-only), `update_ticket` (write, requires explicit user confirmation), and
`send_email` (external, requires confirmation showing recipient and body). Model
credentials are scoped to those endpoints. Step cap is 6 with a token and cost
limit. Findings: (1) `send_email` confirmation shows only "send email" without
recipient or preview — consent gap; (2) error handler falls back to a generic
message, but the retry loop is unbounded for `update_ticket` — duplicate-write
risk; (3) prompts are logged in raw form in the debug channel — possible personal
data exposure. Recommendation: add recipient/body preview, add retry cap and
idempotency key, and redact or drop raw prompt logging. We reviewed code and
config only and did not call the provider or test model behaviour.

Why this is strong: it maps the call path, distinguishes enforcement in code,
records concrete controls, states gaps with locations, and respects live-testing
and privacy boundaries.

## Weak Example

> "The system prompt tells the model not to reveal secrets or take risky
> actions, and the model refuses harmful requests, so the integration is safe."

Why this is weak: prompt wording is not an authorization boundary; no API,
tool, consent, data-flow, or monitoring evidence is examined; and it declares
the integration safe without testing or controls.

## Edge Case

A tool is read-only but returns customer records containing personal data, and
that output is reused as context for later turns and logged. The write-risk
control is fine, but the data flow still creates exposure. Record the data-flow
and retention finding separately from tool-permission findings, and do not close
the tool review as clean just because it is read-only.

## Ambiguous Case

"Can you check whether our chatbot is secure?" Ask:

> "That could mean application security — authentication, sessions, injection —
> or the model integration — prompts, context, tools, consent, data flows,
> fallbacks, and monitoring. Which one is the decision, and can you share the
> integration call path, prompt assembly code, tool schemas, and data-flow map?"

Why this is correct: it separates app-security ownership from integration
review, names the relevant artefacts, and avoids a blanket judgement.

## Claim Quality

- Unsupported: "The assistant integration is safe and secure."
- Qualified: "In v2.3, prompt assembly labels retrieved text as untrusted and
  tool writes require confirmation. Consent for `send_email` lacks recipient
  preview, retries for `update_ticket` are unbounded, and raw prompts are logged
  in debug. No live model testing was performed."

## Related Files

- [Skill entry point](../SKILL.md)
- [Scope and sources](../references/scope-and-sources.md)
- [Prompts, context, and tools](../references/prompts-context-and-tools.md)
- [Boundaries and monitoring](../references/boundaries-and-monitoring.md)
