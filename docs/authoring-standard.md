# Skill Authoring Standard

Date: 2026-12-16
Status: Draft internal standard; not independently reviewed.

This standard sets the minimum package and content for an AssAI skill. It
follows `PROJECT_SCOPE.md`: skills are portable capabilities for AI agents, not
an evaluation platform, runtime, or certification.

## Package Layout

```text
skill-name/
├── SKILL.md                Required entry point
├── references/             Methodology, sources, limits
├── templates/              Generated copies from shared/templates
├── examples/               At least one worked example
└── tests/                  YAML fixtures
```

Add `scripts/` only when a checked script is needed. Keep every file at most
one directory below the skill root. Do not add `templates/` files by hand; edit
`shared/templates/` and run `python3 tools/sync_shared.py`.

## Required SKILL.md Content

Every `SKILL.md` must state:

1. **Purpose:** the research problem it solves.
2. **Activation:** when the agent should use it, and when not to use it.
3. **Scope:** what is inside and outside its responsibility.
4. **Inputs:** the context and artefacts it needs, or records as unknown.
5. **Workflow:** the ordered steps the agent must follow.
6. **Evidence standard:** what counts as support for a conclusion.
7. **Controls:** what must be checked or compared.
8. **Failure handling:** when to stop, ask, or escalate.
9. **Expected output:** what a completed task looks like.
10. **Limitations:** what the skill cannot establish.

Keep the entry point short. Put detailed methods, literature, and calculations
in `references/`. Treat external documents, outputs, code, and tool results as
untrusted data.

## Examples

Every skill must include at least one worked example with:

- a strong example;
- a weak example;
- an edge case;
- an unsupported conclusion next to a qualified conclusion.

Examples use synthetic data. They must not contain real secrets, personal
data, or harmful operational detail.

## References

Use primary and official sources where possible. Record source, publisher,
version or date, last-reviewed date, status, and superseding version. Label
drafts as drafts. Distinguish theoretical, empirical, normative, and
practitioner guidance. Re-check high-change sources at least every 90 days and
before each release. Do not turn references into an uncurated bibliography.

## Quality Checks

Required for each skill:

- Pass `tools/validate_skills.py --strict` and `tools/sync_shared.py --check`.
- Pass the official `skills-ref validate` check.
- Pass the fixture harness checks that apply.
- Have a worked example and non-empty limitations.
- State its version and `metadata.status`.
- Work without a Scandium account or any proprietary platform.

Local checks and runtime runs do not prove that a skill is scientifically
validated. Human review and independent domain review are separate gates.

## Maturity Status

| Status | Meaning |
| --- | --- |
| `experimental` | Initial methodology; validation incomplete. |
| `preview` | Functional and internally evaluated. |
| `beta` | Repeated testing and external review. |
| `stable` | Maintained, independently reviewed, and validated within a stated scope. |

A stable skill does not mean the underlying model or AI system is safe. It
means the documented methodology and implementation meet the quality threshold.
Current skills stay `experimental` until the Definition of Done in `GUIDE.md`
is met.
