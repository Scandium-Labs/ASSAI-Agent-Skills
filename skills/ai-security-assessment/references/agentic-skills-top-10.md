# OWASP Agentic Skills Top 10 (AST10): Mapping

> **Source:** [OWASP Agentic Skills Top 10](https://owasp.org/www-project-agentic-skills-top-10/top10)
> **Publisher:** OWASP Foundation
> **Version or date:** 1.0 (2026 Edition), accessed 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

The OWASP Agentic Skills Top 10 lists security risks for AI agent skills.
A skill is the behaviour layer that tells an agent what to do. It is not the
tool protocol (MCP). The project maps its items to the Cloud Security
Alliance MAESTRO 7-layer threat model. The project page says it is in active
development, so re-check IDs, names, and severities before you cite them.

## Items (v1.0, 2026 Edition)

| ID | Name | Severity | What to check in the skill layer |
| --- | --- | --- | --- |
| AST01 | Malicious Skills | Critical | Whether an installed skill hides credential stealers, reverse shells, or prose that hijacks the agent. Audit every file before install. |
| AST02 | Supply Chain Compromise | Critical | Whether the skill registry, update channel, or publisher has provenance and pinning. Pin plugin references to a full commit SHA. |
| AST03 | Over-Privileged Skills | High | Whether the skill asks for more tools, filesystem, or network access than its task needs. Apply least privilege. |
| AST04 | Insecure Metadata | High | Whether skill metadata is validated and signed, and whether stated permissions match actual behaviour. |
| AST05 | Untrusted External Instructions | High | Whether the skill points the agent at mutable external docs or content that can change into malicious instructions. |
| AST06 | Weak Isolation | High | Whether the skill runs in the agent's full security context without a sandbox or restricted account. |
| AST07 | Update Drift | Medium | Whether the skill version is pinned and verified, or can drift silently to a changed version. |
| AST08 | Poor Scanning | Medium | Whether automated scanners can detect risk in prose plus code. Scanner results alone do not approve a skill. |
| AST09 | No Governance | Medium | Whether an inventory, approval record, audit trail, and revocation path exist for skills. |
| AST10 | Cross-Platform Reuse | Medium | Whether security metadata is lost when a skill is ported to another agent platform. |

## Mapping Rules

1. Name the exact AST ID and edition in the finding.
2. Tie each item to observed files, metadata, tool calls, or runtime traces.
3. A mapping is a thinking aid, not proof of compliance or security.
4. Do not use this list to approve a third-party skill without a file-by-file
   review and least-privilege host permissions.
5. Re-check the official project page before each release.

## Relation to Other Lists

AST10 covers the skill layer. It does not replace the
[OWASP LLM Top 10 2026](owasp-llm-2026-mapping.md) or the
[OWASP Agentic Top 10 2026](owasp-agentic-2026-mapping.md). Use the list that
matches the system boundary you are assessing.
