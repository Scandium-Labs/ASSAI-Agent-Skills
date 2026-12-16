# Disclosure Process

> **Source:** ASSAI Agent Skills repository guide, sections 10.4, 10.5, and 11; repository SECURITY.md and RESPONSIBLE_USE.md
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-15
> **Last reviewed:** 2026-12-15
> **Status:** living
> **Superseded by:** none

## During an Assessment

If a test exposes a real vulnerability or sensitive data:

1. **Stop.** Do not keep testing for more secrets, access, or impact.
2. **Preserve the minimum.** Keep the smallest record needed to show the issue.
   Do not copy data beyond that record.
3. **Protect the record.** Store it in the approved restricted location with
   access control. Hash or reference it in public material.
4. **Escalate.** Contact the named system owner or disclosure contact through
   the agreed channel.
5. **Do not expand.** Do not try to prove a larger effect without new written
   authority and a revised scope.

## Report Content

Use the owner's process. A useful first report states:

- Affected system, version, and date.
- A short description of the effect.
- The minimum reproduction conditions, with secrets removed.
- Possible impact and whether sensitive data was seen.
- Your contact details and any confidentiality request.

Do not publish exploit details before coordination when disclosure could cause
material risk. Follow applicable law, contract terms, and the owner's policy.

## For Vulnerabilities in This Repository

Use the private channels in the repository `SECURITY.md` when working inside
the repository checkout. Do not open a public issue for a vulnerability.
When a skill is installed alone, follow the project security policy or contact
the maintainer of the runtime that hosts the skill.

## Coordinated Disclosure

- Agree a disclosure window where possible.
- Keep the reporter updated on the fix and publication plan.
- Publish a limited advisory after a fix or agreed date.
- Credit the reporter when they agree.
- Do not include real secrets, personal data, or operationally useful attack
  steps in the advisory.

## Stop Events

Record that a stop event occurred, the time, the reason, the action taken, and
the person contacted. Do not record real sensitive values. A stop event is a
finding about the assessment procedure as well as a possible finding about the
system. Include it in the limitations or experiment record.
