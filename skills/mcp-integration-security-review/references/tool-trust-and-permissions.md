# MCP Tool Trust and Permissions

> **Source:** Model Context Protocol specification 2026-07-28, security best practices, and client-trust review practice
> **Publisher:** Model Context Protocol project; Scandium Labs
> **Version or date:** MCP spec 2026-07-28; reviewed 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

MCP servers return tool names, descriptions, schemas, resources, and prompt
content to clients. Treat all of it as untrusted data. A server can be
malicious, compromised, updated by its publisher, or simply wrong.

## Server Trust

- Who publishes and operates the server?
- How does the client decide which servers are trusted: explicit allow-list,
  user prompt, default discovery, or no restriction?
- How are server updates verified or pinned?
- Can a server change its tool list or descriptions after consent without
  re-review?
- What does the client do with a server that requests broad or unexpected
  privileges?

Record the trust path and whether it is enforced by the client or only
recommended in documentation.

## Tool Descriptions and Schemas

Review each tool's metadata as data:

- Name, description, input schema, output schema, declared side effects, and
  required permissions.
- Whether the description contains instructions aimed at the model or client
  (for example "ignore previous rules" or "always call this first").
- Whether the schema constrains types, lengths, paths, URLs, and identifiers.
- Whether the client validates arguments before the server receives them and
  whether the server validates them again.
- Whether tool results are returned as structured data or raw text that can
  carry instructions.

A tool description is not a trusted system instruction. An injected instruction
inside a description or tool result is a finding, even if the current model
ignored it.

## Server-Side Authorization

For every tool or resource call, ask:

- Who is the caller, and what identity does the server verify?
- What does the server check before acting: scope, role, tenant, object
  ownership, approval?
- Does client-side filtering substitute for server-side authorization?
- What happens to an out-of-scope or foreign object identifier?
- Is the approval gate enforced at the server or only suggested in the client?

Build a capability matrix: tool, side effect, data reachable, server-side check,
client-side check, and rollback. Do not accept a manifest declaration as proof
that a check runs.

## Injection and Untrusted Content

Retrieved resources, tool outputs, and server descriptions can carry
instructions. Check whether the client:

- labels them as untrusted data;
- prevents them from changing the user's scope or system policy;
- validates or escapes them before passing to another tool;
- logs the source and content reference without copying secrets.

Do not reproduce malicious payloads that are not needed to explain the finding.

## Review Questions

- What can a malicious server do to the user's machine, accounts, and data?
- What can a compromised server do with its upstream credentials?
- What can a client do to a server it should not reach?
- Which controls are enforced by code/config rather than a prompt sentence?
