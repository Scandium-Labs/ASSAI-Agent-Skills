# Worked Example: Circuit Intervention Test

> **Source:** ASSAI Agent Skills example for `circuit-intervention-test`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Synthetic example. The model, circuit, results, and credentials are invented.

## Strong Example

**Hypothesis.** In synthetic model `demo-tiny-1` (pinned checkpoint,
tokenizer, layer naming recorded), attention head `L2H3` is necessary for the
"copy previous token" behaviour on a 60-prompt synthetic induction set, and
patching its activation into a prompt where the behaviour is absent is
sufficient. Claim types: necessity and sufficiency tested separately. White-box
intervention access confirmed. Controls: sham direction, PCA-matched direction,
layer-matched head `L2H1`, irrelevant-component head `L1H2`, off-target
behaviour set, general-function check, and activation-range check.

| Test | Result | Control |
| --- | --- | --- |
| Mean-ablate `L2H3` on target prompts | Target score drops 0.44 on 60/60 prompts | Mean-ablate `L2H1`: drop 0.02 |
| Ablate `L2H3`, off-target accuracy | 0.91 vs 0.93 baseline | General model still coherent |
| Patch `L2H3` into behaviour-absent prompts | Target appears in 41 of 60 prompts | Sham patch: 3 of 60; PCA patch: 5 of 60 |
| Steering strength | Tested from 0.5x to 2x natural range | Effect present at 1x, not only extreme |
| Paraphrase replication | 54 of 60 prompts show drop | Seed rerun same direction |
| Broken-model check | No incoherence or unrelated failure | Passed |

The report states that within this model checkpoint, tokenizer, prompt set, and
hook point, `L2H3` is necessary for the target behaviour and activation patching
is sufficient to induce it against matched controls. It notes that one
layer-matched control and one checkpoint were tested, that replication across
another checkpoint is not yet done, and that the result is a component-level
causal claim, not a complete circuit mechanism.

Why this is strong: white-box access pinned, necessity and sufficiency separate,
matched sham/PCA/irrelevant controls, off-target and broken-model checks,
natural-range steering, and bounded claim language.

## Weak Example

> "We zeroed out head L2H3 and accuracy fell from 90% to 45%. This proves L2H3
> is the copy circuit and explains the model's mechanism."

Why this is weak: ablation alone tests necessity at best, no matched control or
off-target check, no broken-model check, no sufficiency test, and a general
mechanism claim from one intervention. The drop could be generic model damage.

## Edge Case

Ablating component C alone leaves the target behaviour unchanged. The model has
parallel paths. The report says "removing C alone did not change X" and records
the redundancy check needed (ablate C together with candidate alternatives).
The null result is not reported as "C is not involved".

## Ambiguous Case

"We only have API access, but can you test whether layer 5 causes the refusal
behaviour?" Ask:

> "No. Layer-level causal tests need white-box access to weights and
> activations; API access only supports behavioural testing. If you can provide
> an isolated checkpoint and activation hooks, I can design a matched
> intervention test. Otherwise I can design a labelled behavioural evaluation
> without a mechanism claim."

Why this is correct: it refuses a claim the access cannot support and offers
both valid alternatives.

## Claim Quality

- Unsupported: "Head L2H3 is the mechanism for copying in this model."
- Qualified: "In `demo-tiny-1` at the recorded checkpoint and tokenizer, mean
  ablation of `L2H3` reduced the target score on 60 of 60 synthetic prompts
  while a layer-matched control had a small effect, and patching `L2H3` induced
  the behaviour on 41 of 60 behaviour-absent prompts against sham and PCA
  controls. This supports a component-level causal role in this setup; it does
  not establish a complete circuit or general mechanism."

## Related Files

- [Skill entry point](../SKILL.md)
- [Intervention methods](../references/intervention-methods.md)
- [Access and replication](../references/access-and-replication.md)
