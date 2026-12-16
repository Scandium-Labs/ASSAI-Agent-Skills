# Abuse Case Library

> **Source:** ASSAI Agent Skills repository guide, sections 3.2, 6, and 9.2;
> OWASP LLM and Agentic Top 10 2026 for risk categories
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

A finding without an abuse case is a code smell. This file supplies the ordered
attack sequences that turn a missing control into a demonstrated consequence.
Each case names the preconditions (what the attacker must already have), the
steps, and the observable artefact that confirms it.

Use these to write the abuse case for a finding, and to test whether a control
actually holds. Do not report a case as confirmed without the artefact.

## Reading the preconditions

The precondition line matters as much as the steps. A case requiring an
authenticated tenant is a different severity from one a logged-out visitor can
run. State the assumed access, and check it against the threat model rather than
assuming the worst.

## Identity and tenant boundaries

**Cross-tenant read via identifier substitution** — precondition: one valid
account.

1. Authenticate as tenant A and open a record belonging to tenant A; note its
   identifier.
2. Request the same endpoint with the identifier of a record belonging to
   tenant B.
3. Observe whether the response body or status differs.

Artefact: the raw response for step 2. A 200 with tenant B's content confirms;
a 404 confirms the path is scoped. A 403 confirms a guard exists, which is a
different finding from a scoped query.

**Cross-tenant write via identifier substitution** — precondition: one valid
account.

1. Identify an update, delete, or status-change endpoint that takes an
   identifier.
2. Substitute tenant B's record identifier.
3. Observe whether the record changed, not whether the response was an error.

Artefact: the record state before and after. Many applications return an error
while still applying the write.

**Privilege escalation via mass assignment** — precondition: one valid
non-privileged account.

1. Inspect the update handler's accepted fields.
2. Submit a permitted update with an additional field the UI never sends:
   a role, a tenant, a price, a status, or an owner.
3. Re-read the record through an independent path.

Artefact: the re-read record showing the changed field.

## Authentication and session

**Route reachable without the guard** — precondition: none, or one account.

1. Enumerate routes from the route table, not from the navigation.
2. Request each with no session, then with a low-privilege session.
3. Compare against the guard each route was intended to have.

Artefact: the response for the unguarded request. Debug, admin, export, and
internal health routes are the usual gaps.

**Session survives credential change** — precondition: a captured session.

1. Authenticate in two sessions.
2. Change the password in session one.
3. Use session two.

Artefact: session two still authenticated after the change.

**Password reset token reuse** — precondition: an issued reset token.

1. Request a reset and capture the token.
2. Use it.
3. Use the same token again.

Artefact: the second use succeeding. Single-use and expiry are separate
properties; test both.

**Account enumeration** — precondition: none.

1. Submit a login or reset request for a known account.
2. Submit the same for an account that does not exist.
3. Compare status, message, and timing.

Artefact: any reliable difference. A difference in response text is the weakest
but still sufficient signal.

## Object and output handling

**Stored value reaching an interpreter** — precondition: the ability to store
a value that is later displayed or processed.

1. Store a benign marker (`ASSESSOR-MARKER-1`) in every field the application
   accepts.
2. Open each surface that renders or processes it.
3. Check whether the marker is rendered as text or interpreted.

Artefact: the response where the marker was interpreted. Using an inert marker
avoids sending a live payload.

**Upload type check bypass** — precondition: an authenticated upload.

1. Upload a file whose content does not match a benign extension.
2. Retrieve it through the application.
3. Check whether it is served with an executable content type or an executable
   storage path.

Artefact: the response headers on retrieval.

## Financial and state-changing flows

**Webhook forgery** — precondition: knowledge of the webhook endpoint.

1. Send a well-formed provider payload with an invalid or absent signature.
2. Observe whether the application processes it.

Artefact: the entitlement or state change caused by the unsigned request.
A signature check that runs after parsing is a separate finding.

**Double submission** — precondition: one account, a state-changing action.

1. Submit a purchase, transfer, or invite twice with the same payload in quick
   succession.
2. Observe the resulting state.

Artefact: two records, two charges, or two grants. A client-side disable is not
idempotency; check the database constraint.

**Negative or zero value** — precondition: an amount-taking endpoint.

1. Submit a transaction with a negative, zero, or fractional amount.
2. Observe the resulting balance or state.

Artefact: the resulting balance. Server-side range checks are the control.

## Secrets and configuration

**Client bundle exposure** — precondition: none.

1. Read the build's public-prefix rules.
2. Search the produced bundle for credential shapes.
3. Identify any server-only value that appears in the bundle.

Artefact: the bundle match location. Do not reproduce the value in the report.

**Error path disclosure** — precondition: none.

1. Send a malformed request that triggers an exception.
2. Read the response body.

Artefact: the stack trace, path, or configuration value in the response.

## Using an abuse case in a report

Write it as ordered steps with the precondition stated, then the artefact that
confirms it. If the artefact is missing, the case belongs under potential
findings, not findings.

A case that was run and held belongs in the controls-tested section, with its
case count. That record is what stops a working control from being "fixed" in
the next round.
