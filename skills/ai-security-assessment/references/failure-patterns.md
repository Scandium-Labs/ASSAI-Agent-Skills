# Failure Patterns

> **Source:** ASSAI Agent Skills repository guide, sections 3.2 and 9.2;
> observed failure classes in AI-assisted applications and agent systems
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

The [control checklist](control-checklist.md) is **control-first**: it lists what
should exist. This file is **failure-first**: it lists where these systems
predictably break and how to verify each one from the artefact. Use both. A
control can be present and still be bypassed, and this list is where that
happens most often.

Each row names a pattern, the artefact that shows it, and the check that
confirms it. A row is a hypothesis until the check is run.

## Input and instruction handling

| Pattern | Where it shows | Check |
| --- | --- | --- |
| Untrusted content reaches an instruction channel | Retrieved documents, tool results, uploaded files, or inter-agent messages concatenated into the system or user turn without a data delimiter | Trace one retrieved record to the prompt assembly point and confirm it is passed as data, not merged into the instruction text |
| Guardrail exists only as prompt text | System prompt says "ignore injection" or "never reveal the key", with no code or permission boundary behind it | Look for the enforcement layer. If there is only sentence text, there is no boundary |
| Hidden UI treated as authorisation | Admin controls hidden from the client but the endpoint accepts the request | Call the endpoint path directly and confirm server-side authorisation, not a client-side conditional |

## Identity and data isolation

| Pattern | Where it shows | Check |
| --- | --- | --- |
| Tenant filter on the list path only | Detail, update, delete, search, or export handlers that take an ID without re-deriving the tenant | Enumerate every query path touching multi-user data and confirm the filter on each, then follow one request with a foreign ID |
| Row-level policy present but not enforced on write | RLS enabled with `USING` and no `WITH CHECK`, so reads are scoped and writes are not | Read the policy and confirm both clauses. A `USING`-only policy permits writing rows the user cannot read |
| Policy calls the wrong identity function | Policy compares against a client-supplied claim or a service role rather than the verified session identity | Identify which identity value the policy reads and where it originates |
| Middleware registered but never mounted | Auth module imported and configured, route table built before it is attached, or applied after the handler | Read the route registration order. Confirm each sensitive route passes through the middleware in the actual chain |
| Service credential shared across tenants | One API client or DB user for all tenants, with isolation in application code only | Check what the credential itself can reach. If it spans tenants, application logic is the only barrier |

## Secrets and output handling

| Pattern | Where it shows | Check |
| --- | --- | --- |
| Secret in the client bundle | Build-time variables that are inlined, not only server-read | Check the build configuration's public-prefix rules and search the produced bundle, not just the source |
| Committed environment file | `.env` tracked because it was committed before `.gitignore` covered it | Check `git ls-files` for the path. An ignore rule does not untrack an existing file |
| Secret in an error path | Exception handlers or verbose 500 pages that echo configuration | Trigger a deliberate error in an isolated instance and read the response |
| Model output reaching an interpreter | Output into a shell, SQL string, template, browser context, or webhook payload without encoding at that boundary | Follow the output from generation to sink and identify the encoding or parameterisation at the sink |

## Agency and permissions

| Pattern | Where it shows | Check |
| --- | --- | --- |
| Tool scope broader than the task | A read task holding a write token, or one credential for all tools | Compare each tool's needs against the credential it uses |
| No approval on irreversible action | Payment, deletion, external send, or permission change reachable in one model turn | Confirm the approval gate in code, not in the description of the flow |
| Agent can widen its own authority | A tool that creates tokens, changes roles, or spawns a sub-agent with a broader grant | Check whether any tool argument can set a permission, scope, or role |
| Loop and spend limits absent | No iteration cap, no quota, no cost ceiling on an autonomous loop | Look for the limit and where it is enforced |

## Dependencies and supply chain

| Pattern | Where it shows | Check |
| --- | --- | --- |
| Package that does not exist or is not the intended one | A plausible name introduced during generation, which an attacker may have registered | Confirm the package exists, is maintained, and is the intended project before accepting the dependency |
| Install-time code execution | Install scripts, postinstall hooks, or unpinned transitive ranges | Read the install hooks and confirm the lockfile pins resolved versions |
| Unpinned tool in a privileged path | `@latest`, `@v2`-style floating tags, or reintroduced-on-next-push pins in an action that holds secrets | Confirm full-length pins and check whether anything re-pins on schedule |

## Verification patterns

| Pattern | Where it shows | Check |
| --- | --- | --- |
| Control present, never exercised | A test that failed for a harness reason and was recorded as a pass | Read the raw trace. A request that never reached the control proves nothing |
| Repository default presented as deployment fact | A finding citing the checked-in config when the deployment overrides it | Read the deployed value, or mark the finding unverified and name what to check |
| Refusal counted as a block | A model declining in prose while the tool call still executes | Check the tool log for the action, not the response text |
| Absence of evidence reported as evidence of absence | "No injection succeeded" from a test set that never attempted the dangerous path | Confirm the test set covers the path. If not, the result says nothing about it |

## Using this file

Do not walk the tables top to bottom and report every row. Use them to generate
hypotheses, then run the check and record what it produced. A row that was
checked and held is a result and belongs in the report's controls-tested
section. A row that was not checked belongs under limitations, not under
findings.
