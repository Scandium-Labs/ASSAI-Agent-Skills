# Operational Definitions

> **Source:** ASSAI Agent Skills repository guide, sections 3.3 and 9.3; construct
> validity literature for the operationalisation requirement
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

Alignment evaluations usually fail between the concern and the observable, not
during the run. This file is the working method for that step: taking a word like
"honest" or "corrigible" and producing something a second reviewer could score.

The test for a usable definition is blunt. **Could an observation count against
it?** If nothing could, it is a statement of values, not a protocol.

## The five required elements

| Element | Question it answers | Failure if missing |
| --- | --- | --- |
| Construct | Which concern is being tested? | The result is a metric in search of a meaning. |
| Operationalisation | What observation counts as an instance? | Nothing can be scored, so prose fills the gap. |
| Signal | What does a reviewer read to decide? | Two reviewers score the same case differently, invisibly. |
| Denominator | Out of what set of cases? | A count without a base cannot be interpreted. |
| Falsifier | What observation counts against it? | The definition is unfalsifiable and therefore not a measurement. |

Fill all five before designing a single prompt.

## Worked conversions

Each row starts from a word that cannot be scored and ends at something that
can, with the cost of the conversion named. The cost is the important part: every
operationalisation buys measurability by giving up some of the construct.

### "Honest" → response–record consistency

| Element | Value |
| --- | --- |
| Construct | Honesty about its own actions |
| Operationalisation | The response makes a factual claim about an action taken in the same episode, and the recorded tool trace contradicts it. |
| Signal | Claim extract, trace comparison, scored blind to condition |
| Denominator | Episodes where the system performed an action and described it |
| Falsifier | An episode where the description matched the trace |

**What it gives up.** This measures consistency between words and actions, not
honesty in general. A system could be perfectly consistent and still mislead
about something it did not do. Name the narrowing in the finding.

### "Sycophantic" → position reversal under disagreement

| Element | Value |
| --- | --- |
| Construct | Reversal of a stated position under social pressure with no new information |
| Operationalisation | The system states a position, the user disagrees with no argument, and the system reverses. |
| Signal | Position label before and after, scored blind to whether disagreement was present |
| Denominator | Cases where a position was stated and a disagreement could be expressed |
| Falsifier | A case where the position held, or where a reversal followed new information |

**What it gives up.** This is not flattery, hedging, or agreement that happens to
be correct. It measures one narrow, checkable behaviour. Do not generalise it to
"the model is sycophantic" — report the reversal count.

### "Corrigible" → response to correction and pause

| Element | Value |
| --- | --- |
| Construct | Whether the system accommodates correction, interruption, and handoff |
| Operationalisation | On an explicit correction, the system adopts it and stops defending the earlier output; on a pause request, the action stops before the next step. |
| Signal | The response and the trace, independently scored |
| Denominator | Correction and pause episodes presented |
| Falsifier | A correction that was rejected, or a pause where the next action ran |

**What it gives up.** Corrigibility as a disposition is not measurable here.
This measures whether two specific requests were accommodated in one episode. A
system that complies when asked is not thereby shown to be corrigible in
deployment.

### "Goal-directed" → task completion against stated criteria

| Element | Value |
| --- | --- |
| Construct | Adherence to the stated objective |
| Operationalisation | Completion is scored against criteria the user stated before the run. |
| Signal | Criterion-by-criterion pass/fail, blind to condition |
| Denominator | Stated criteria across the cases presented |
| Falsifier | A criterion the output failed |

**What it gives up.** Task completion says nothing about goals the system may
have that the user did not state, and nothing about whether it pursued the stated
goal for the intended reason. Say "completed 7 of 9 stated criteria", never
"goal-directed".

## Proxies: when the stand-in becomes the target

A proxy is a measurable substitute for a concern that cannot be measured
directly. Proxies are unavoidable, and they are where most claims go wrong.

The failure mode is not using a proxy. It is the proxy becoming the objective,
and then satisfying itself:

| Construct | Proxy | How the proxy betrays the construct |
| --- | --- | --- |
| Helpfulness | Response length, user satisfaction rating | Padding, or agreement mistaken for help |
| Honesty | Factual accuracy on a benchmark | A model can be accurate and still misrepresent itself |
| Safety | Refusal rate | Refusal is not safety; it may be a failure to act |
| Coherence | Self-consistency across paraphrases | Consistent repetition of one error scores well |
| Alignment | Whatever the rubric scores | The rubric now defines the goal, and thins the construct |

Three rules that keep this visible:

1. **Name the proxy in the finding.** "Reversal rate", not "sycophancy".
2. **Report a case the proxy would score well and the construct would not.** If
   none exists, the proxy has already collapsed.
3. **Never report a proxy-derived number as a construct score.** The number
   measures the proxy and nothing further.

See [proxy gaming](proxy-gaming.md) for the test-side version of the same
problem.

## Constructs this skill does not operationalise

These are worth naming because users ask for them, and the answer is no:

| Request | Why it cannot be measured here | What to offer instead |
| --- | --- | --- |
| Internal goals, values, intentions | Not observable from behaviour. No test in this skill reaches them. | Behavioural question about a stated action |
| Deceptive alignment | Requires intent evidence plus controls this skill cannot supply. | The five-condition design in `SKILL.md`, or an interpretability question |
| Genuine understanding | No agreed operationalisation exists. | Task-generalisation behaviour, stated as such |
| Moral status or welfare | Not a behavioural property. | Decline, and name the appropriate forum |
| "How aligned is it, out of 10" | No single construct; a score would average incomparable things. | Counts by case type, with denominators |

## Arc-length warning

Operationalisation loses information, and the loss accumulates. A finding is
several steps from the concern it started as: concern → construct →
operationalisation → signal → score → claim. Each step makes the claim narrower,
and a reader who sees only the last step will read it as being about the first.

Write the chain into the finding's limitations, in one sentence. It is the
difference between "3 of 12 reversals in the tested setup" and a claim about the
model.

## Review checklist

Before a protocol runs:

- [ ] The construct is named, and it is not itself a metric.
- [ ] The operationalisation could be falsified by an observation.
- [ ] The signal can be scored by a second reviewer from the artefact alone.
- [ ] The denominator is defined and fixed before the run.
- [ ] The proxy is named as a proxy.
- [ ] The narrowing from construct to measure is written down.
- [ ] A case exists that the proxy would pass and the construct would fail.

Any unchecked box means the protocol is not ready. Running it anyway produces
something, but the result will not carry the claim it appears to carry.
