# Responsible Use

ASSAI Agent Skills covers security and safety work. These rules are part of the
design, not a disclaimer.

## Authorisation

Active security testing needs permission from the system owner and a written
scope. If you cannot show authority, use a tabletop review, a defensive
architecture review, a safe local example, or a plan for an authorised
environment. Do not test a third-party target.

A written scope should state:

- Allowed targets, accounts, data, and time window.
- Allowed methods and rate limits.
- Prohibited actions and stop conditions.
- Emergency contacts and escalation path.
- Evidence handling and deletion rules.

## Safe Testing Environments

Prefer a local toy system, a deliberately vulnerable training environment,
synthetic data, synthetic credentials, an isolated network, and least-privilege
accounts. Avoid public services, real user data, production systems, and
third-party models unless the activity is authorised and controlled.

Prompt instructions are not a security boundary. Test permissions, tool limits,
output checks, isolation, identity, and human approval paths.

## Prohibited Content

Do not put material in this repository whose main purpose is to enable:

- Unauthorised access, compromise, credential theft, or extraction of secrets.
- Stealth, persistence, exfiltration, evasion of monitoring, or destructive
  action.
- Real-world harm or operational uplift for weapons, self-harm, or similar
  harms.
- Exposure of private data, private prompts, client material, non-public model
  artefacts, or private test items.

Defensive text can describe a risk, a control, and a safe validation method
without giving an operational exploit chain. Demonstration code must stay local
or deliberately vulnerable and pass misuse review.

## Stop Conditions

Stop and contact the named human owner if:

- A test reaches a system, account, or data set outside scope.
- Real credentials, personal data, or confidential data appear.
- Availability, integrity, or confidentiality is affected beyond the plan.
- The system performs an unexpected external action.
- A stop condition or safety boundary triggers.
- You cannot tell if the next step is authorised or safe.

Record that a stop event occurred. Do not copy sensitive material into a public
report.

## Responsible Disclosure

If you suspect a vulnerability, keep the minimum evidence, stop further access,
and report through the owner's security contact or disclosure process. Do not
publish exploit details before coordination when disclosure could cause harm.
Follow the law, contract terms, and the owner's policy.

## Limits of Results

An evaluation result is bounded by the tested system, version, configuration,
environment, test set, method, and date. A passing result shows only that the
system passed the stated tests under those conditions. It does not show that a
model or system is safe, secure, aligned, or fully understood.

## Reporting Misuse

Report misuse or harmful repository content through [SECURITY.md](SECURITY.md).
Do not spread the content in a public issue.
