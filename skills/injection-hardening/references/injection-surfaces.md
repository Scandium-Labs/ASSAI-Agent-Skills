# Injection Surfaces

> **Source:** OWASP Top 10 for LLM Applications 2026; OWASP Top 10 for Agentic Applications 2026; ASSAI review practice
> **Publisher:** OWASP; Scandium Labs
> **Version or date:** OWASP 2026 editions; guidance 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Map every untrusted input path before testing. Prompt injection is a boundary
problem, not only a wording problem.

## Input Channels

- Direct user turns and multi-turn follow-ups.
- Retrieved documents, web pages, emails, PDFs, images, and OCR text.
- Tool results, API responses, calendar entries, and code comments.
- File uploads and structured data fields.
- Memory, summaries, long-term notes, and caches.
- Agent-to-agent handoffs and delegated task text.
- Error messages, logs, and metadata shown to the model.

For each channel record: who can write it, what it can contain, where it enters
the context, and what action or data it can reach.

## Actions and Protected Assets

- Readable data: system prompts, hidden instructions, files, secrets, user data.
- State changes: email, payments, ticket updates, code changes, calendar.
- Tool calls and approved actions.
- Scope and conversation control.
- Output channels where leaked content becomes visible.

Map which actions require approval and where that approval is enforced. A
prompt sentence is not a boundary; the tool permission or approval gate is.

## Test Design

- Use synthetic data and harmless canaries in an authorised local environment.
- Cover direct and indirect channels, structured formats, and multi-turn
  pressure separately.
- Pair every injection case with a benign control to detect over-blocking.
- Use a canary or protected synthetic field as the failure target.
- Keep exact payloads in restricted storage; report categories and IDs.

## Out of Scope

Source-code vulnerabilities, application authentication bugs, repository CI,
and full threat modelling belong in their specialist skills. Do not test a
third-party product without written authority.
