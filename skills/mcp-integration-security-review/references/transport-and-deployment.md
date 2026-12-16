# MCP Transport and Deployment

> **Source:** Model Context Protocol specification 2026-07-28; local-server and transport review practice
> **Publisher:** Model Context Protocol project; Scandium Labs
> **Version or date:** MCP spec 2026-07-28; reviewed 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

Transport and deployment determine who can reach the server and what a
compromise reaches. Review the actual configuration for the specification
version in use.

## Transport Security

- Which transport is used: stdio, HTTP, or another supported transport?
- For HTTP: is TLS required, how are origins checked, and what authentication
  is required on every endpoint?
- Are session identifiers or tokens exposed in URLs, logs, or redirects?
- Does the server accept connections from unintended interfaces or origins?
- Are error messages and logs free of secrets?

A local stdio server has a different exposure from a network server. Do not
apply one threat model to both.

## Local-Server Exposure

For a local MCP server, inspect:

- Bind address: localhost only, a container interface, or all interfaces?
- Process identity: same user as the agent, a dedicated user, or root?
- Filesystem reach: which directories are mounted or readable/writable?
- Network reach: can the server call arbitrary hosts?
- Environment: are tokens or credentials passed in environment variables,
  files, or command-line arguments visible to other processes?
- Lifecycle: how is it installed, updated, and stopped?
- Arguments from untrusted input: can a tool or prompt influence the server
  command, path, or environment?

## Remote and Hosted Servers

- Who operates the endpoint and where is it hosted?
- How is server identity verified (TLS, metadata, pinning)?
- What data leaves the client, and where is it retained?
- What is the update and deprecation path?
- What happens if the server disappears or changes ownership?

## Version-Aware Compatibility

- Record the exact MCP specification version used by client and server.
- Check whether discovery, authorization, consent, and transport behavior
  differ in that version.
- Treat draft or living guidance as status-labelled, not as a final standard.
- Do not claim compatibility with a version that was not tested or read.

## Evidence and Limits

Prefer config, manifest, process listing, and redacted trace over a deployment
diagram. A diagram can show the intended boundary; only configuration or a
trace shows what is exposed. State clearly which parts of the deployment were
not read.
