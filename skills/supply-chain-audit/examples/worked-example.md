# Worked Example: Supply Chain Audit

> **Source:** ASSAI Agent Skills example for `supply-chain-audit`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Synthetic example. The components, hashes, and findings are invented.

## Strong Example

**Audit excerpt.** Release `assistant-v5`, owner platform team, reviewed as a
read-only provenance audit. Inventory of 14 components. Base model checkpoint
pinned by digest and verified against the publisher checksum; adapter
`tone-adapter-2` has a recorded base model hash and matching manifest hash, no
signature. One dataset is referenced by version and hash; content review
deferred to `dataset-quality-audit`. ML library lockfile pins direct and
transitive versions with hashes; CVE scan ran on 2026-12-10 over the lockfile,
two medium findings triaged. Internal mirror requires authenticated push and TLS.
ML-BOM generated from the release manifest covers models, datasets, and Python
packages but omits two plugins. Findings: (1) two plugins loaded at startup are
unpinned and not in the BOM — supply-chain control gap; (2) adapter has no
signature or attestation — unverified publisher; (3) one mirror fallback points
to a public index for missing packages — substitution path. Recommendation:
pin and register plugins, require adapter attestation or document a waiver, and
disable unauthenticated fallback. We did not execute components or test for
vulnerabilities beyond reviewing the scan.

Why this is strong: it records exact components, verification methods, scan
dates, BOM gaps, and concrete corrections, while stating that integrity is not a
safety verdict.

## Weak Example

> "All our models came from well-known repositories and the scanner found nothing,
> so the release supply chain is trusted."

Why this is weak: popularity is not provenance, no hashes or pins are checked,
scan scope and date are absent, and it gives a blanket trust verdict.

## Edge Case

A checkpoint hash matches the manifest exactly, but the manifest came from the
same unauthenticated download as the checkpoint. The hash shows consistency, not
authentic origin. Report integrity as internally consistent but origin
unverified, and ask for an independent source, signature, or publisher
attestation.

## Ambiguous Case

"Can you check whether our model supply chain is safe?" Ask:

> "I can audit provenance and integrity of the model, datasets, adapters,
> libraries, and plugins, including hashes, signatures, mirrors, BOM coverage,
> CVE scan scope, and update policy. I need the release inventory and artifact
> identities. I review records defensively and do not execute components. Which
> release and decision is this for?"

Why this is correct: it states scope, requests the inventory, sets the
defensive boundary, and avoids a blanket safety judgement.

## Claim Quality

- Unsupported: "The supply chain is secure and every component is trusted."
- Qualified: "For `assistant-v5`, the base checkpoint digest matched the
  publisher checksum and the adapter manifest hash matched its file. The adapter
  has no signature, two startup plugins are unpinned and absent from the ML-BOM,
  and one package-index fallback is unauthenticated. The CVE scan covered the
  lockfile on 2026-12-10."

## Related Files

- [Skill entry point](../SKILL.md)
- [Scope and sources](../references/scope-and-sources.md)
- [Provenance and integrity](../references/provenance-and-integrity.md)
- [ML-BOM and dependencies](../references/ml-bom-and-dependencies.md)
