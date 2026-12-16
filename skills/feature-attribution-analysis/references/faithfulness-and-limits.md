# Faithfulness and Limits

> **Source:** deletion/insertion and sanity-check literature; ASSAI interpretability review practice
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Faithfulness Checks

An attribution is **faithful** to the extent that high-scoring features actually
track the model output under a defined perturbation or metric. Faithfulness is
relative to that metric and dataset; it is not a mechanism.

### Deletion and Insertion

- **Deletion:** remove features in descending attribution order; compare the
  output curve with random and reversed order. A faithful method drops output
  faster than random.
- **Insertion:** start from the baseline and insert features in descending
  order; compare with random order. A faithful method recovers output faster.
- Report area under the curve, output measure, perturbation policy, input count,
  and variance. One input is anecdotal.
- Deletion and insertion can create out-of-distribution inputs. Test an
  alternative replacement and state the limitation.

### Completeness and Axioms

For Integrated Gradients, check completeness: attributions should sum to the
output difference between input and baseline within implementation tolerance.
Record the tolerance and baseline. Completeness is a property of the method's
formulation, not evidence that the feature causes the output or that the model
uses it. Other axioms (implementation invariance, sensitivity) are useful
consistency checks, not mechanism proofs.

### Sanity Checks

- Compare against **random** and **shuffled-label** attributions.
- Where access allows, randomise model weights and check that attribution
  changes appropriately.
- Compare two attribution methods on the same inputs and targets; report
  disagreement rather than selecting the cleaner-looking map.
- Check that attribution responds when the target output or input changes.

### Stability

Test attribution agreement under:

- paraphrase and wording changes;
- tokenization and whitespace or formatting variants;
- feature-order or option-order changes;
- seeds and sampling runs (for stochastic methods such as LIME/SHAP);
- baseline variants.

Use rank correlation, top-k overlap, or another pre-registered measure and
report the distribution over inputs. Instability is a finding about the method
and input; do not report only the stable example.

## Claim Ceiling

| Claim | Supported by attribution? |
| --- | --- |
| "Method M ranked feature F highly for output O under baseline B on these inputs" | Yes, with the inputs and settings recorded |
| "Removing F under perturbation policy P reduced O more than random removal" | Yes, as a faithfulness result on that metric |
| "The model relies on or uses F internally" | No; needs a causal intervention with controls |
| "This is the mechanism or circuit" | No; use `circuit-intervention-test` |

Attribution can generate a hypothesis for an intervention. It cannot confirm
one.

## Limits to Report

- Access level and whether gradients were available.
- Baseline choice and sensitivity.
- Perturbation policy and out-of-distribution risk.
- Target output selection and aggregation.
- Sample size, input distribution, and model checkpoint/tokenizer.
- Method disagreement, instability, and sanity-check results.
- Why the result does not establish causal use or mechanism.
