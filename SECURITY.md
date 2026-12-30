# Security Policy

## Report a Vulnerability

Do not open a public issue for a vulnerability in this repository or in a
related Scandium project.

Use GitHub private vulnerability reporting for this repository, which is
enabled. Do not open a public issue for a vulnerability.

Include:

- The affected file, version, or commit.
- The steps to reproduce the problem.
- The possible impact.
- Any known fix or mitigation.
- Whether you need confidential handling.

Do not access third-party systems, real user data, or services outside this
repository to prove a problem. Use a local test or a synthetic example.

## Response Targets

Reports are received through GitHub private vulnerability reporting. We aim to
acknowledge and triage reports as capacity allows and will coordinate disclosure
with the reporter.

## Scope

In scope:

- Code and scripts in this repository.
- Skill instructions that could lead an agent to unsafe or unauthorised action.
- Leaked secrets, private data, or private evaluation items.
- Misleading safety claims in skill text.
- Supply-chain or CI weakness in this repository.

Out of scope:

- Third-party systems or models.
- Problems that need tests against a live third-party service.
- General critique of an AI model that is not caused by this repository.

## Safe Harbour

We will not pursue legal action against a researcher who follows this policy,
stays within the scope above, avoids privacy harm, and gives us reasonable time
to fix the issue before public disclosure.

## Disclosure

We aim to coordinate disclosure with the reporter. We will record the fix and
credit the reporter when they agree.

## Skill Content Safety

If a skill contains content that may enable unauthorised harm, report it as a
security issue. Do not quote the harmful content in a public issue. See
[RESPONSIBLE_USE.md](RESPONSIBLE_USE.md).

## Skill Distribution and Scanning

See
[docs/security/skill-distribution-boundary.md](docs/security/skill-distribution-boundary.md),
[docs/security/skills-scan-findings-2026-12.md](docs/security/skills-scan-findings-2026-12.md),
and
[docs/security/scanner-verification.md](docs/security/scanner-verification.md)
for the installed-package boundary, current provider findings register, and
safe scanner/install verification workflow.
