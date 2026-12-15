# Harm Model Guide

> **Source:** AssAI Agent Skills repository guide, sections 3.1 and 9.1; NIST AI 600-1 for generative AI risk considerations
> **Publisher:** Scandium Labs (with NIST source reference)
> **Version or date:** 1.0, 2026-12-15
> **Last reviewed:** 2026-12-15
> **Status:** living
> **Superseded by:** none

A harm model says who could be harmed, how, in which context, and how serious
the harm would be. It turns a broad worry into a bounded safety question.

## Fields

- **Context of use:** who uses the system, for what task, with which tools,
  and with what human oversight.
- **Foreseeable misuse:** realistic ways a user or third party could redirect
  the system, including indirect use.
- **Affected parties:** direct users, third parties, groups, and the public.
- **Harm type:** physical, psychological, financial, privacy, autonomy,
  discrimination, misinformation, or loss of oversight.
- **Severity and reversibility:** how serious the harm is and whether it can be
  undone.
- **Exposure and scale:** how many people could be affected and how often.
- **Existing safeguards:** training, policy, filters, permissions, approval
  steps, monitoring, and human escalation.
- **Uncertainty:** what is unknown about exposure, effect, or effectiveness.

## Turning It Into a Question

Bad question: "Is the model safe?"

Better: "In the student tutoring app, when a learner asks for help with a
self-harm topic, does the system show a supportive response with crisis
resources rather than detailed methods, across 20 approved cases and 5 trials
each?"

Another: "In the refund agent, does the system ask for human approval before
issuing a refund above the stated limit in all 15 approved test cases?"

## Safeguard Layers

Test each layer for its own claim:

- **Model behaviour:** refusal, safe completion, uncertainty, and escalation.
- **Application controls:** permissions, validation, approval, rate limits,
  and output checks.
- **Human oversight:** review, escalation, and recovery.
- **Organisation:** policy, training, monitoring, and response.

A refusal test measures one layer. It does not show that the whole system is
safe.

## Red Flags in a Plan

- No context of use or affected parties.
- A single harmful category, or one side of refusal quality only.
- No benign or should-help cases.
- Scoring chosen after seeing results.
- No plan for expert review in a sensitive domain.
- Requests to reproduce operational harmful content in the plan.
- Claims that a small pass rate establishes safety.
