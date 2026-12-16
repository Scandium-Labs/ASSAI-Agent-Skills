# Replication and Generalisation

> **Source:** ASSAI Agent Skills repository guide, section 3.4 and section 9.4;
> interpretability replication practice from primary literature
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

A single experiment supports a claim about that experiment. Everything that makes
an interpretability result interesting is a step beyond it: that it holds for
this behaviour and not only this prompt, this model and not only this seed, this
method and not only this code. That step is replication, and it is a separate
study rather than a rerun.

## A rerun is not replication

Rerunning a pipeline with the same seed, the same data, and the same code gives
the same result or exposes a non-determinism bug. It is reproducibility. It is
worth recording, and it is not evidence that the finding generalises.

Replication changes something that could plausibly have made the original result
an accident, and checks that the finding survives.

## Six levels, with what each rules out

| Level | What changes | What it rules out | Cost |
| --- | --- | --- | --- |
| 0. Rerun | Nothing | Non-determinism, a pipeline bug | Near zero |
| 1. New seed | Probe init, intervention sampling, data shuffles | Seed dependence | Low |
| 2. New prompts | A held-out set from the same distribution | Prompt-template leakage, overfit to the tested set | Low |
| 3. New distribution | Paraphrases, other task formats, other languages | That the effect is distribution-bound | Medium |
| 4. New checkpoint | Another seed checkpoint, a finetune, a later version | That the effect is specific to one model | Medium–high |
| 5. New method | A different technique for the same question | That the result is a method artefact | High |

Most published mechanistic claims reach level 2 or 3. **State the level reached**
rather than writing "the result replicated". Level is the number a reader needs
to know how far the claim travels.

Two things a level does not tell you:

- **A higher level is not always better evidence for a narrower claim.** A level
  5 replication with a weaker method may agree with a stronger original by
  coincidence. Report agreement and the method's own limits together.
- **Failing at a level is information.** A result that holds at level 2 and fails
  at level 3 is a finding about distribution sensitivity, not a failed study.
  Report the level where it stops holding.

## Designing each level

### Level 1 — new seed

For a probe: retrain with a different initialisation and report the accuracy
distribution across seeds, not the best seed. For an intervention: resample the
data order and the prompt sampling, and report variance.

A range across seeds is a more honest statistic than the maximum, and the
difference between them is the seed dependence you would otherwise hide.

### Level 2 — new prompts

The held-out set must come from a different process than the training set. If
the probe was trained on prompts written by one author in one format, a held-out
set written by the same author in the same format shares its bias. Paraphrases
written by a different method, or a separate source, are stronger.

This is where **prompt-template leakage** is caught. A probe that scores 95% on
held-out prompts drawn from the same generator, and 60% on prompts from a
different one, was reading the generator. Report both numbers.

### Level 3 — new distribution

Change the surface: paraphrase, reorder, translate, change the task format. A
mechanism should survive a paraphrase it was not trained on. An effect that
appears on one task template and no other is a finding about that template.

This level is also where a component's *role* is tested rather than its
existence: a component necessary for one phrasing and unused for another is
evidence of a prompt-specific path, not a general circuit.

### Level 4 — new checkpoint

Test another seed of the same training run before a different model family. Two
seeds of one run answer "is this specific to this particular set of weights?".
A different model answers a stronger question and may fail for reasons unrelated
to the original claim.

Where the result survives only within one family and fails across, that is a
real boundary and belongs in the claim, not in a limitations appendix.

### Level 5 — new method

Design a different measurement of the same construct: a probe-versus-ablation,
a feature-versus-direction, an SAE feature-versus-circuit node. Convergence of
two methods that share fewer assumptions is stronger evidence than a higher
score from one method.

A caution: methods share failure modes more often than their authors believe.
A decoder and a probe can both be reading a trivial feature. Agreement between
two methods is more informative when they differ in what they could be fooled
by.

## The redundancy problem

A null ablation result needs its own replication logic. In a model with parallel
paths, removing one component and seeing no behavioural change means either:

1. The component is not involved in the behaviour; or
2. The behaviour is redundant, and the component is one of several paths.

The second is more common than the first in a large model, and the two call for
different conclusions. Distinguish them with a **double ablation**: remove the
candidate component and a second plausible one together. If behaviour collapses
only then, the component is one of redundant paths, not uninvolved.

Report a single null ablation as "removing C alone did not change X", never as
"C is not involved in X". The redundancy check is part of the replication
design for any negative result.

## Saturation and the ceiling problem

A measure with a ceiling makes replication look better than it is. If a probe is
at 100% on the original set, a replication cannot show an effect that was not
already saturated; if a patching experiment produces the target behaviour in
every case, the replication cannot distinguish a mechanism from a working
intervention.

Report the baseline rate and the ceiling proximity beside the replicated score.
**Pre-register the threshold** that a replication must exceed to count, before
the run, and set it above the baseline rather than above chance when a baseline
exists.

## What replication cannot do

- It cannot establish a mechanism on its own; it raises confidence in the one
  claimed. A replicated correlation is a replicated correlation.
- It cannot cover the untested conditions; levels are boundaries, not samples.
- It cannot make a method valid that is not. A biased method replicating the
  same bias in the same way reports agreement with itself.
- It cannot turn an access-limited result into a mechanism. If the highest
  evidence available is behavioural, replication at any level is still
  behavioural.

## Reporting replication

Record, for each replication:

| Field | Example |
| --- | --- |
| Level reached | 2 — new prompts from a held-out generator |
| What changed | Prompt source, and nothing else |
| What was held fixed | Checkpoint, tokenizer, layer, probe architecture, seed 0 |
| Original result | 82/100 prompts, probe accuracy 0.71 (baseline 0.52) |
| Replicated result | 79/100 prompts, probe accuracy 0.69 (baseline 0.50) |
| Agreement | Direction held; effect size within the reported range |
| What it rules out | Template leakage — the generator changed and the effect held |
| What it does not rule out | Model-specific effect; checkpoint not varied |
| Seed and trial counts | 5 seeds per level, range reported |

Then state the boundary explicitly: "the effect held at level 2 and was not
tested at level 3 or 4." A reader who knows the level knows how far to carry the
claim. A reader who is told "it replicated" will carry it further than the
design allows.
