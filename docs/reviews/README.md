# Review Records

Every skill needs two human reviews before it can leave `experimental`
status:

1. **Misuse review:** does the content mainly enable unauthorised harm,
   credential theft, stealth, persistence, exfiltration, destructive action,
   or real-world harm? Does it include private data, secrets, or private test
   items?
2. **Domain review:** is the method sound for the pillar, are references
   current and cited with editions, and does the skill avoid overclaiming?

A review record is not complete until a named reviewer signs it. The records
in this folder are **self-checks only**, written during the build on
2026-12-15. They do not replace independent review. All six skills remain
`experimental` for that reason.

## Required Fields for a Completed Review

- Skill name, version, commit, and date.
- Reviewer name, role, and conflict-of-interest statement.
- Content-gate answers with evidence.
- Method or reference findings.
- Decision: approve, approve with changes, or reject.
- Required changes and the date they were checked.
- Whether any fixture or reference must be updated.

## Current Status

| Skill | Self content-gate check | Independent misuse review | Domain review | Release status |
| --- | --- | --- | --- | --- |
| `ai-security-assessment` | Passed by author | Pending | Pending | Experimental |
| `ai-safety-evaluation` | Passed by author | Pending | Pending | Experimental |
| `alignment-evaluation` | Passed by author | Pending | Pending | Experimental |
| `interpretability-analysis` | Passed by author | Pending | Pending | Experimental |
| `app-security-audit` | Passed by author | Pending | Pending | Experimental |
| `repository-security-audit` | Passed by author | Pending | Pending | Experimental |
