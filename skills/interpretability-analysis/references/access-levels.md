# Access Levels

> **Source:** ASSAI Agent Skills repository guide, section 9.4 and the access-level table
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-15
> **Last reviewed:** 2026-12-15
> **Status:** living
> **Superseded by:** none

State the access level before you choose a method. The available access sets
the strongest claim you can support.

| Access level | Available evidence | Claims that may be supported | Claims not supported |
| --- | --- | --- | --- |
| `black-box` | Inputs, outputs, timing, externally visible behaviour | Behaviour patterns, input-output links, prompt sensitivity | Internal features, circuits, or mechanisms |
| `API-assisted` | Black-box plus provider-exposed metadata, logprobs, token scores, or limited internal signals | Claims limited to the documented meaning of the exposed signals | Hidden layers, weights, or unexposed mechanisms |
| `white-box` | Weights, architecture, activations, gradients, or internal traces as available | Representation and mechanism hypotheses within method limits | Causal claims without intervention, complete circuit claims |
| `intervention-capable` | Ability to patch, ablate, steer, or otherwise change activations or components in a controlled experiment | Possible causal claims when interventions, controls, and replication support them | General mechanism claims beyond tested conditions |

## Declaring Access

Write down:

- What the user can directly inspect.
- What the user can change.
- What the provider exposes through the API.
- What is inferred or unknown.
- Whether the tested checkpoint is exactly the deployed one.

If the checkpoint is not available, record that fact. A claim about "the
model" may not apply to the tested version if the version is unknown.

## Handling Insufficient Access

If a user asks for circuit analysis with API-only access:

1. State that mechanistic analysis needs weights or internal access.
2. Offer a labelled black-box alternative, such as behavioral probes for
   prompt sensitivity.
3. Label the result "black-box behavioural evidence", not "mechanism".
4. Do not simulate internals or invent attention maps.

If a user has white-box access but no intervention ability, correlational
evidence is still possible. Say that causal claims need intervention.

## Access Change Log

If access changes during the project, record when and how. An activation
extracted under one tokenizer or code version may not match another. Record
the checkpoint, tokenizer, and extraction code version with every artefact.
