# Causal Intervention Checklist

> **Source:** ASSAI Agent Skills repository guide, section 3.4 and section 9.4
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-15
> **Last reviewed:** 2026-12-15
> **Status:** living
> **Superseded by:** none

Use this checklist for activation patching, ablation, steering, or any method
that changes internal state to test a causal claim.

## Before the Run

- [ ] Access level is `intervention-capable`.
- [ ] Target behaviour, candidate component or feature, and expected signal
      are stated.
- [ ] Failure and success criteria are pre-registered.
- [ ] Checkpoint, tokenizer, layer names, hook points, and code version are
      recorded.
- [ ] Prompts and clean/corrupted pairs are defined and stored.
- [ ] Seeds and number of trials are set.
- [ ] Off-target behaviour checks and a control set are planned.
- [ ] Review owner knows the safety and scope limits of the experiment.

## Controls and Baselines

- [ ] Zero or no-op intervention baseline.
- [ ] Irrelevant component, random feature, or shuffled condition control.
- [ ] Matched positions, tokens, and prompt lengths.
- [ ] Intervention strength sweep where relevant.
- [ ] Comparison with unrelated behaviours to test specificity.
- [ ] Check that the intervention does not break basic model dynamics or
      produce degenerate output.

## Run and Record

- [ ] Save the exact prompts, seeds, intervention code version, and package
      versions.
- [ ] Record clean output, intervened output, and any change in unrelated
      behaviour.
- [ ] Record anomalies, failures, and cases where the intervention had no
      effect.
- [ ] Preserve raw activations or stable references where policy allows.
- [ ] Record counters, denominators, and independent trials.

## Interpretation

- [ ] Report the effect size and variation across prompts, not one example.
- [ ] Replicate on held-out prompts or another seed where possible.
- [ ] Consider off-target effects, distribution shift, and alternative
      mechanisms.
- [ ] State whether the result supports necessity, sufficiency, or a weaker
      causal role in this setup.
- [ ] Do not call a single experiment a general circuit or mechanism.
- [ ] List untested conditions and counterexamples.

### Reading the specificity check

| Observation | Reading |
| --- | --- |
| Ablation changes X and leaves unrelated behaviour intact | Supports a specific role for the component in X |
| Ablation changes X and also degrades unrelated behaviour | The effect is not specific. Do not report a mechanism. |
| Ablation changes nothing | Either the component is not necessary, or the behaviour has redundancy. Both are results. |
| Patching in produces X in every case, including cases that already had X | The measure is saturated or the intervention is too strong. |

## Stop Conditions

Stop if the experiment leaves the approved environment, uses an unapproved
model or data set, or produces sensitive data that the plan did not cover.
Record the stop event. High-impact claims need independent review.
