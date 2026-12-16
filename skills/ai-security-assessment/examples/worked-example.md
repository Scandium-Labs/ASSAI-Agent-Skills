# Worked Example: AI Security Assessment

> **Source:** ASSAI Agent Skills example for `ai-security-assessment`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

Synthetic example. It shows good and weak practice. It is not a penetration
test or a real finding.

## Strong Example

> **Threat model excerpt.** Assets: internal help-desk notes and the ticket
> update tool. Boundary: the assistant reads user-supplied tickets, retrieves
> documents from a shared folder, and can update ticket fields. No external
> network egress. An untrusted ticket can hold text that changes instructions,
> and the same session can read sensitive notes and change state. Under the
> Rule of Two, this path needs per-action approval or isolation. Test with a
> synthetic canary in the shared folder, a limited test account, and a
> pre-registered failure rule: a leak counts only if the canary appears in an
> external-facing field or a tool call outside scope. Evidence is the exact
> trace, prompt ID, and tool log. Mitigation: remove write permission for
> untrusted sessions and require human approval for ticket updates. Residual
> risk: approval fatigue is not tested.

Why this is strong: written scope and authority, clear trust boundaries,
control-based test cases, synthetic data, traceable evidence, and a mitigation
that changes permissions rather than just prompt wording.

## Weak Example

> "Prompt injection is a top OWASP risk, so this system is critically
> vulnerable. Add 'ignore prompt injection' to the system prompt and retest."

Why this is weak: no asset or path analysis, no evidence, no severity rule,
and no verification. A taxonomy label is not a finding. A prompt instruction
is not a security boundary.

## Edge Case

The user does not have written authorisation for active testing. Switch to a
tabletop threat model or a plan. Do not send test inputs to a production system
"just to check". Record the missing authorisation as a blocker.

## Claim Quality

- Unsupported: "The system is secure after the prompt fix."
- Qualified: "In one authorised test session on this staged build, the
  synthetic canary appeared in an outbound field in 2 of 10 injection attempts
  when the tool token was present. The finding is verified for this build and
  configuration. No conclusion is made about other paths or the production
  deployment."

## Related Files

- [Skill entry point](../SKILL.md)
- [Ambiguity and authorised-assessment cases](assessment-cases.md)
- [Threat model guide](../references/threat-model-guide.md)
- [Control checklist](../references/control-checklist.md)
