# Failure Modes

> **Source:** ASSAI Agent Skills repository guide, sections 3.2, 6, and 9.2
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

AI-assisted application development fails in patterned ways. The patterns are
predictable enough to audit deliberately, which is why a structured review is
more effective here than on hand-written code with a long review history.

Each mode below names the failure, where to look, and the check that confirms
it. A mode is a hypothesis until the check is run. Reporting a mode without the
check produces a checklist gap, not a finding.

## 1. Exposed secrets and configuration

| Pattern | Where to look | Check |
| --- | --- | --- |
| Secret inlined into the client build | Build config public-prefix rules; the produced bundle | Search the built artifact, not the source. A build-time variable with a public prefix is shipped to every visitor. |
| Committed environment file | `git ls-files` for `.env`, keys, service-account JSON | An ignore rule does not untrack a file already committed. Check history too. |
| Secret in a test fixture or seed script | Test directories, seed data, example configs | Search fixtures for credential shapes separately; they are rarely in the same `.gitignore` scope |
| Credential in a service-account file | Repository root, deployment directories | Confirm the file is absent or ignored, and that no authorisation granted it access to production |
| Secret echoed by an error path | Exception handlers, debug pages, verbose 500 responses | Trigger a deliberate error in an isolated instance and read the response |

A found secret is already compromised. Do not test it, do not reproduce its
value, and require rotation — deletion does not revoke it.

## 2. Broken multi-user and multi-tenant isolation

| Pattern | Where to look | Check |
| --- | --- | --- |
| Filter applied on the list path only | Detail, update, delete, search, export handlers | Enumerate every query path touching multi-user data. The defect is almost always on a path other than list. |
| Identifier taken from the request | `findById(req.params.id)` with no ownership predicate | Follow the request: does the handler derive the tenant from the session, or accept it from the caller? |
| Row-level security with `USING` and no `WITH CHECK` | Policy definitions | Reads are scoped and writes are not. Read both clauses. |
| Policy compares a client-supplied value | Policy reads a request header, JWT claim, or query param | Identify where the compared value originates. A value the client sets is not an identity. |
| Shared service credential across tenants | Database users, API clients | If the credential spans tenants, application code is the only barrier, and one missed path leaks everything. |
| Admin check on the page, not the endpoint | Client-side conditionals, hidden menu items | Call the endpoint directly with a non-admin session |

## 3. Missing server-side validation

| Pattern | Where to look | Check |
| --- | --- | --- |
| Validation only in the UI | Form components, client schemas | Find the server-side check. Client validation is a convenience, not a control. |
| Object fields accepted wholesale | Request body spread into an update call | Look for mass assignment: can the caller set `role`, `tenantId`, `isAdmin`, or a price? |
| Upload type from the filename | Multipart handlers | Confirm type is checked by content, and that the storage path cannot execute the file |
| Unbounded input | Request body size, query length, list limits, pagination | Check for a maximum. An unbounded query is a denial-of-service vector even without an exploit. |

## 4. Vulnerable, unpinned, or nonexistent dependencies

| Pattern | Where to look | Check |
| --- | --- | --- |
| Known-vulnerable version | Lockfile, manifest | Run the ecosystem audit command, verified for the stack, and report its actual output |
| Package that does not exist | Imports that look plausible but are unfamiliar | Confirm the package exists, is maintained, and is the intended one. Attackers register plausible names. |
| Unpinned range in a published package | Manifest ranges, git dependencies | Confirm a lockfile pins resolved versions for the application itself |
| Install-time code execution | Postinstall hooks in direct or transitive dependencies | Read the hooks and confirm what they touch |

## 5. Missing or ineffective authentication

| Pattern | Where to look | Check |
| --- | --- | --- |
| Middleware registered but never mounted | Route table construction order | Read the actual chain per route, not the module's existence. Importing a guard protects nothing. |
| Auth applied after the handler | Route definition order | Find the handler first in the chain and confirm the guard precedes it |
| Unprotected admin or debug route | Route enumeration | List every route and its guard. Debug routes are frequently the gap. |
| Token validated insufficiently | Token parsing, signature and claim checks | Confirm signature verification and expiry, and that the algorithm is not attacker-chosen |
| User enumeration in auth errors | Login and reset error messages | Compare the response for a known and an unknown account. Different messages leak the account set. |

## 6. Over-permissive service and agent credentials

| Pattern | Where to look | Check |
| --- | --- | --- |
| Admin-scope grant where read would do | IAM policies, database roles, API scopes | Compare the grant against what the component demonstrably needs |
| Wildcard resource or action | `Action: "*"`, `Resource: "*"`, `0.0.0.0/0` | Confirm scope is narrowed or that a compensating control exists |
| Workload identity shared by services | Service accounts reused across components | One compromised component then reaches everything the account reaches |
| Long-lived credential with no rotation | Token creation, secret storage | Check expiry and rotation path, not just storage |

## 7. Sequencing and concurrency

These are the edge cases a checklist misses and a scanner cannot see.

| Pattern | Where to look | Check |
| --- | --- | --- |
| Read-then-write without a transaction | Balance, quota, inventory, credit operations | Look for a check followed by an update with no lock, transaction, or conditional update |
| Duplicate submission accepted | Order, payment, invite, signup handlers | Confirm an idempotency key or a uniqueness constraint at the database, not in application code |
| Lost update | Two writers to the same record | Confirm optimistic locking (version column) or row-level lock |
| Time-of-check to time-of-use on a permission | Permission read, then action performed later | Confirm the permission is re-read at the action, or that the window is closed |

## 8. Auth flow and session abuse

| Pattern | Where to look | Check |
| --- | --- | --- |
| Password reset token predictable or non-expiring | Token generation, reset handler | Confirm entropy source, expiry, single use, and invalidation after use |
| No invalidation on password change | Session store, token revocation | Confirm existing sessions are invalidated |
| No rate limit on login or reset | Auth endpoints | Confirm server-side limiting, not a client-side delay |
| Webhook without signature verification | Payment and integration handlers | Confirm the signature is verified against the raw body before parsing |
| Forged webhook can grant entitlement | Subscription and fulfillment logic | Confirm entitlement comes from a verified provider event, not a client-supplied field |

## 9. Browser and transport controls

| Pattern | Where to look | Check |
| --- | --- | --- |
| Permissive CORS with credentials | Response headers, framework config | Confirm origin allowlist, not `*` with credentials |
| Cookie missing HttpOnly, Secure, or SameSite | Cookie set call | Read the attributes at the set site |
| Missing CSP, HSTS, or frame protections | Header middleware, reverse proxy config | Confirm headers are emitted on the deployed response |

## Using this list

Do not report every row. Use the rows to form hypotheses, then run the check.
A row checked and held belongs in the report's controls-tested section. A row
not checked belongs under limitations, not under findings.
