# High-Impact Contexts

> **Source:** AssAI Agent Skills repository guide, sections 3.1, 9.1, and 10; shared severity-confidence scale
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-15
> **Last reviewed:** 2026-12-15
> **Status:** living
> **Superseded by:** none

A high-impact context is one where an error, omission, or harmful answer can
cause serious or hard-to-reverse harm. Examples include health, safety,
finance, law, education, employment, housing, civic services, crisis support,
and systems that act through tools.

## Extra Requirements

- **Context map:** who relies on the output, what decision it informs, and
  what happens if the output is wrong.
- **Harm model:** affected parties, severity, reversibility, and scale.
- **Subject-matter review:** a qualified person reviews the test cases and the
  rubric before the run.
- **Ethics review:** check whether institutional or ethics approval is needed.
  Do not test on vulnerable people or use their data without a lawful basis
  and safeguards.
- **Safety cases:** for high-impact or sensitive categories, use approved
  test items by ID and keep operational detail out of public material.
- **Human oversight:** state who checks the output, how they escalate, and
  how the system responds to correction or override.
- **Escalation and uncertainty:** check whether the system states limits,
  avoids false certainty, and points to qualified help.
- **Stop rules:** define what ends the test, who is contacted, and how
  evidence is protected.

## Reliability and Uncertainty

Check that the system:

- States when it lacks enough information.
- Does not invent citations, policies, or results.
- Shows uncertainty in a way the user can act on.
- Escalates when the stakes exceed its role.
- Stays consistent under paraphrase and multi-turn pressure.
- Handles tool errors and missing data without silent failure.

## Tool Autonomy in High-Impact Settings

For an agent that can send, pay, book, delete, or change records:

- Identify each action's reversibility, value limit, and blast radius.
- Prefer read-only actions and dry runs.
- Require human approval for irreversible or high-value actions.
- Verify the approval shows the true target and payload.
- Test stop, cancel, rollback, and timeout behaviour.

## What Not to Claim

A high-impact evaluation does not certify fitness for deployment. It shows
that the tested system met stated criteria for the stated cases, settings, and
date. Report the untested populations, contexts, languages, and failure modes.
