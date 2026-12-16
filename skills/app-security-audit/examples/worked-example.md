# Worked Example: App Security Audit

> **Source:** ASSAI Agent Skills example for `app-security-audit`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

Synthetic example. It shows good and weak practice. It is not a real audit and
not a real finding.

## Strong Example

> **Finding excerpt.** `api/invoices.py:44` reads the invoice identifier from
> the path and queries `db.invoices.get(id)` with no tenant predicate. Every
> other handler in the module derives the tenant from the session
> (`db.invoices.where(tenant=session.tenant)`). Abuse case: authenticate as
> tenant A, request `GET /api/invoices/8841` belonging to tenant B, receive
> tenant B's record with a 200. Confirmed by the response body. Severity high,
> evidence tier 1. Remediation: add the tenant predicate to this query, and add
> a shared accessor so the predicate cannot be omitted. Verification: repeat the
> request, expect 404; and run the test that asserts a foreign identifier
> returns 404.
>
> **Controls tested and held.** Upload type is checked by content, not filename
> (4 cases). Webhook signatures are verified before parsing (2 cases). Login
> rate limiting is enabled server-side (3 cases).

Why this is strong: a real location, a copied artefact, an abuse case with a
stated precondition, an impact naming the affected party, and a remediation at
the layer that caused the problem. The query is the problem, so the query is the
fix.

## Weak Example

> "The application has IDOR vulnerabilities in several endpoints. Input
> validation is also missing. Recommended: implement authorization checks and
> validate all inputs."

Why this is weak: no location, no artefact, no abuse case, and a remediation
that names a goal rather than a change. "Several endpoints" cannot be acted on
or verified. Every claim here fails the required-elements test in
[finding quality](../references/finding-quality.md).

## Edge Case

A finding is raised against a repository default that the production deployment
overrides: the repository sets CORS to `*`, and the deployment's reverse proxy
sets an origin allowlist. The correct treatment is not to report a critical CORS
finding, and not to discard it silently.

Record it as tier 2, state that the deployed value was not verified, name the
check that would settle it (read the proxy configuration or the deployed
response header), and list it under potential findings. If the deployment config
is later read and confirms the allowlist, move the item to controls tested and
held.

The same treatment applies to any control where the repository and the runtime
can diverge.

## Ambiguous Case

The request is "is our API secure?" with no scope, and the honest answer is not
yes or no. An ambiguous request is resolved by narrowing, not by answering
broadly or by refusing.

The correct move is to state what the question spans, offer two or three
concrete starting scopes, and name what each would and would not establish:

> "That question covers authentication, authorisation, tenant isolation, input
> handling, and secret management, which need different evidence. Starting with
> the authenticated routes would let me report on authorisation and isolation
> from code; it would not tell you about runtime behaviour or the deployed
> configuration. If you can name the endpoint you are most worried about, I can
> start there instead. Which would you like?"

Why this is correct: it does not claim an answer it cannot support, it does not
demand a fully specified scope the user may not be able to give, and it makes
the trade-off visible so the user can choose.

The failure on either side is worth naming. Answering "looks fine" from a
description is a fabricated result. Refusing until the user produces a perfect
scope statement is unhelpful, because narrowing the scope is part of the work.

## Claim Quality

- Unsupported: "The application's multi-tenant isolation is broken."
- Qualified: "One read path of four enumerated invoice paths omitted the tenant
  predicate (`api/invoices.py:44`). A foreign identifier returned another
  tenant's record in one confirmed request. The remaining three paths and all
  write paths in this module were not exercised, so no claim is made about the
  module as a whole."

The qualified version states the denominator, separates what was tested from
what was not, and makes no claim beyond the single confirmed path.

## Related Files

- [Skill entry point](../SKILL.md)
- [End-to-end audit example](end-to-end-audit.md)
- [Failure modes](../references/failure-modes.md)
- [Abuse case library](../references/abuse-cases.md)
- [Finding quality guide](../references/finding-quality.md)
