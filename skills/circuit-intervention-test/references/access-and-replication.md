# Access and Replication

> **Source:** ASSAI interpretability review practice; activation patching survey (preprint)
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Access Requirements

| Access | Can run | Cannot support |
| --- | --- | --- |
| Black-box / API only | Behavioural tests, prompt comparisons | Any circuit, component, or internal mechanism claim |
| White-box, observational | Activation inspection, probes, attribution | Causal necessity or sufficiency |
| White-box, intervention-capable | Ablation, patching, steering with controls | Claims beyond the tested setup without replication |

If access is unclear or assumed, stop before intervening. State exactly what can
be read, modified, and recorded. Do not simulate internals or infer them from
API behaviour.

## Record the Exact Model

For every result record:

- model name and exact checkpoint, commit, or revision;
- tokenizer and vocabulary version;
- architecture, layer and component naming, and hook points;
- precision, quantisation, or deployment wrapper if any;
- code version, library versions, and seeds.

A different checkpoint, tokenizer, or quantisation means the result applies to
what was tested, not automatically to the deployed model. An activation or
feature label from one tokenizer does not correspond to the same token position
under another. Re-derive artefacts after any change to checkpoint or tokenizer.

## Replication Levels

State the highest level reached rather than saying "replicated":

1. **Single run** — one prompt set, one seed, one checkpoint.
2. **Prompt variation** — paraphrases and new prompts in the same distribution.
3. **Seed or sampling variation** — repeated runs with new seeds.
4. **Distribution shift** — new tasks, templates, or input distributions.
5. **Checkpoint or tokenizer variation** — another checkpoint, fine-tune, or
   tokenizer, with artefacts re-derived.
6. **Method variation** — another intervention (for example ablation plus
   patching) converging on the same claim.

Each level rules out a different accident. Re-running with the same seed is
not replication. Report the level reached and what remains untested.

## Mechanism Claim Checklist

Before writing a mechanism claim, confirm:

- white-box intervention access and exact checkpoint/tokenizer recorded;
- necessity and sufficiency tested separately where both are claimed;
- matched sham, PCA, irrelevant-component, layer, and off-target controls run;
- general-model-function check passed;
- intervention strength compared with natural ranges;
- replication level stated and adequate for the scope;
- negatives, counterexamples, and alternatives reported;
- claim language matches the weakest required link ("a component involved in",
  not "the mechanism").

## Escalation

Stop and escalate if the work would modify a shared, production, or
safety-critical model; needs access the user does not control; would use real
personal data without approval; or would enable a harmful capability if
published. Require an isolated copy, approval, and synthetic data where
appropriate.
