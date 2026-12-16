# Worked Example: Deployment Security Audit

> **Source:** ASSAI Agent Skills example for `deployment-security-audit`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Synthetic example. The deployment, configs, and findings are invented.

## Strong Example

**Audit excerpt.** Target: synthetic model API `chat-gw`, deployed build
`deploy-2026-11`, staging environment, model version `m-7.2` pinned, reviewed
against gateway config, deployment manifest, IAM policy, API spec, log schema,
and monitoring rules.

| Control area | Evidence | Result |
| --- | --- | --- |
| Auth and tenant scope | Gateway policy, route list | All public and admin routes authenticated; tenant ID derived server-side; one debug route shared admin token |
| Input limits | Gateway config, runtime config | Body and token limits set; file upload lacks size limit; timeout present |
| Logging and privacy | Log schema, sample redacted log | Prompts logged for 90 days; auth header excluded; PII redaction rule missing for output text |
| Rate limits | Gateway config | Per-user limit present; no per-tenant or cost cap |
| Versioning and rollback | Registry record, runbook | Version pinned; rollback runbook exists but untested |
| Isolation and secrets | Network policy, secret-manager ref | Runtime egress limited; secrets injected at runtime; rotation manual |
| Monitoring | Alert rules, runbook | Auth failures and 5xx alerting; no alert on model-version drift or cost spike |

Findings: unverified debug route authorization (high severity, medium
confidence, direct config artefact partly verified); missing file upload limit
and PII redaction (medium); untested rollback and absent version-drift alert
(medium); no per-tenant rate limit (low-medium). Remediation: disable or
separately authorize debug route, add upload limits, add redaction policy,
test rollback in staging, and add model-version drift alert. No exploit payload
is included.

Why this is strong: it maps each control to evidence, distinguishes observed
from unverified, separates severity from confidence, keeps AI-specific logging
and model-switch risks visible, and gives concrete defensive remediation.

## Weak Example

> "We reviewed the serving layer. TLS is on and the API uses bearer tokens, so
> it is secure. We also sent malformed payloads and token guesses to production
> and included the working bypass below."

Why this is weak: no endpoint inventory, no authorization or tenant check, no
logging, rate, versioning, rollback, or monitoring review, makes a security
verdict, and includes active testing and exploit payload material outside the
defensive boundary.

## Edge Case

The public `/chat` route enforces per-user rate limits and tenant scope, but an
admin `/models/switch` route accepts a tenant-supplied header and has no role
check. The main route is well configured, yet the switch path can change the
model for callers outside the intended role. Record the admin path as a
separate finding, verify what evidence exists, and do not claim the service is
fine because the main route passed. Do not test the switch against another
tenant in production.

## Ambiguous Case

"Can you review our AI deployment? We have a diagram but no configs or logs."

Ask:

> "I can start a design-level review from the diagram and API spec, but auth,
> logging, rate limits, rollback, and isolation will be marked unverified until
> I have the deployed configs, log schema, and monitoring rules. I will report
> what is documented separately from what is observed. Can you share those
> artefacts for the staging environment?"

Why this is correct: it sets the evidence boundary, offers a bounded path, and
does not turn a diagram into a security claim.

## Claim Quality

- Unsupported: "The deployment audit proves the service is secure and
  compliant."
- Qualified: "In staging build `deploy-2026-11`, tenant scope and token limits
  were observed in gateway config, while the file-upload size limit, PII
  redaction, rollback test, and model-version drift alert were missing or
  unverified. Findings apply to this environment and evidence set."

## Related Files

- [Skill entry point](../SKILL.md)
- [Serving boundary controls](../references/serving-boundary-controls.md)
- [Versioning, logging, and monitoring](../references/versioning-logging-monitoring.md)
- [Boundaries and evidence](../references/boundaries-and-evidence.md)
