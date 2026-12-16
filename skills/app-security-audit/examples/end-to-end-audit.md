# End-to-End Example: Synthetic Application Audit

> **Source:** ASSAI Agent Skills example for `app-security-audit`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

Synthetic example. The application, commit, findings, and counts are invented to
show a complete audit record. This is not a real audit.

## Scope and Authority

- Target: a synthetic Express and Next.js SaaS application in a disposable
  workspace.
- Commit: `synthetic-4f2a1c`, read-only audit.
- Authority: the repository owner requested a pre-onboarding review.
- Environment: source only. No deployment, live users, or production data.
- Out of scope: runtime behaviour, infrastructure, third-party services, and
  deployed configuration.

## Route and Data Map

| Surface | Routes | Authentication | Notes |
| --- | --- | --- | --- |
| Public | 6 | None | Marketing, login, health |
| Authenticated user | 6 | Session middleware | Invoices, files, profile |
| Admin | 2 | Session plus role gate | User administration |
| **Total** | **14** | | |

Nine query paths touch tenant-scoped records. Four upload paths accept files.
Three webhook paths accept external requests.

## Controls Tested and Held

- Session middleware is applied to all six authenticated routes and both admin
  routes. The admin role gate is present on both admin routes.
- File uploads are checked by content signature, not only by extension
  (4 of 4 cases).
- Webhook signatures are verified before parsing (3 of 3 cases).
- Password reset tokens are single-use and expire (2 of 2 code paths).
- No secret appears in tracked source or configuration files.

## Findings

### Finding 1 — Cross-tenant invoice read

- Location: `api/invoices.py:44`.
- Evidence tier: 1, direct code and request/response trace in the synthetic test.
- Observed: the handler reads the invoice identifier from the path and queries
  `db.invoices.get(id)` without a tenant predicate. Every other handler in the
  module derives the tenant from the session.
- Abuse case: authenticate as tenant A, request an invoice identifier belonging
  to tenant B, and receive tenant B's record with a 200 response.
- Impact: one tenant can read another tenant's invoice metadata.
- Severity: high. Confidence: high for this code path.
- Remediation: add the tenant predicate, and route invoice reads through a
  shared accessor so the predicate cannot be omitted.
- Verification: repeat the request and expect 404; add a regression test for a
  foreign identifier.

### Finding 2 — Repository CORS default is broader than the deployed policy

- Location: `next.config.js:18`.
- Evidence tier: 2, repository configuration read; deployed header not verified.
- Observed: the repository default allows `*`. The owner states that a reverse
  proxy applies an origin allowlist in deployment.
- Abuse case: if the proxy rule is absent or bypassed, a browser origin could
  read authenticated responses.
- Impact: depends on the deployed value, which was not read.
- Severity: medium if the deployed value is `*`; low if the proxy holds.
- Status: potential finding, not a confirmed deployed defect.
- Verification: read the deployed response header or proxy configuration and
  record the result.

## Report Excerpt

> Fourteen routes were enumerated: six public, six authenticated user routes,
> and two admin routes. Two of two admin routes and six of six authenticated
> routes carried the expected session middleware. Nine tenant-scoped query paths
> were reviewed; one high-severity cross-tenant read was confirmed at
> `api/invoices.py:44`. Four upload paths and three webhook paths held their
> content and signature controls. One medium-severity CORS item remains
> unverified because the deployed header was not read. This review covered
> source at one commit; runtime behaviour, infrastructure, and third-party
> services were not tested.

## Claim Quality

- Unsupported: "The application is secure after the invoice fix."
- Qualified: "One of nine tenant-scoped query paths had a confirmed
  cross-tenant read at this commit. The other eight paths, all write paths, and
  the deployed configuration were not fully tested."

## Related Files

- [Skill entry point](../SKILL.md)
- [Worked example](worked-example.md)
- [Failure modes](../references/failure-modes.md)
- [Finding quality guide](../references/finding-quality.md)
