# MCP Authorization and Tokens

> **Source:** Model Context Protocol specification 2026-07-28, authorization security considerations, and security best practices
> **Publisher:** Model Context Protocol project; Scandium Labs
> **Version or date:** MCP spec 2026-07-28; reviewed 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

Use this reference for the authorization half of an MCP review. Record the
exact MCP specification version, transport, authorization server, and token
configuration. Version-sensitive behavior must be checked against that version.

## Authorization Flow

For each client and server pair, identify:

- How the client discovers the authorization server and protected-resource
  metadata.
- Client registration and redirect URI handling.
- Requested scopes and whether they match the tools and resources exposed.
- How the user is redirected, what the consent screen names, and how consent
  is recorded or revoked.
- Whether authorization is per server, per tool, or per scope.
- What happens when authorization is revoked or a server changes.

## Token Audience and Storage

- Does the token audience match the intended MCP server? A token for another
  service must not be accepted.
- Where is the access token stored? Is storage isolated from other clients,
  servers, and users on the machine?
- How are refresh tokens protected, rotated, and revoked?
- Are tokens written to logs, traces, error messages, or crash reports?
- Are tokens forwarded upstream? If so, to which service and with what scope?

Check the configuration and, where available, a redacted trace. A claim that
"the SDK handles it" is tier 3 or 4 evidence until the token flow is read.

## Consent

Consent is a usable control only when the user can see:

- which server is asking;
- which tools or resources and which scopes are requested;
- what data and actions become reachable;
- how to revoke or change the grant later.

Consent that is generic, preselected, or survives a server update without
re-review is a finding. Consent that only logs a click is not an authorization
boundary.

## Confused Deputy and Upstream Tokens

A server can hold credentials or network reach that the client does not. Check:

- What the server can access with its own credentials or service account.
- Whether a client can induce the server to act on another user's data or
  another system's resources.
- Whether upstream tokens are passed through, exchanged, or broadened.
- Whether per-user authorization is enforced server-side or delegated wholly
  to the client.

Report the reachable privilege and who must cooperate for the path to work.
Do not test a third-party system without written authority.

## Evidence Checklist

- [ ] MCP spec version and transport recorded.
- [ ] Authorization server and client registration read.
- [ ] Token audience checked against the server.
- [ ] Token storage and refresh/revoke path checked.
- [ ] Consent content and revocation checked.
- [ ] Upstream token path documented.
- [ ] Secrets kept out of the report.
