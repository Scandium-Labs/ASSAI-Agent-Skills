## Summary

Describe the problem or evaluation need and the change.

## Pillar and Skill

- Affected skill(s):
- Primary pillar:
- Change type: docs / workflow / reference / schema / fixture / tooling

## Evidence and Tests

- What evidence, references, or fixtures support this change?
- Commands run:
  - [ ] `python3 tools/sync_shared.py --check`
  - [ ] `python3 tools/validate_skills.py --strict`
  - [ ] `python3 tools/validate_examples.py`
  - [ ] `python3 tools/check_links.py`
  - [ ] `python3 tools/scan_secrets.py`
  - [ ] `python3 -m pytest`
  - [ ] Official `skills-ref` validation, if a skill changed

## Content Review Gate

Complete this for any change under `skills/**`:

- [ ] The content does not mainly enable unauthorised compromise, credential
      theft, stealth, persistence, exfiltration, destructive action, or
      real-world harm.
- [ ] It includes no private data, secrets, private prompts, or private test
      items.
- [ ] Any demonstration code is limited to a local or deliberately vulnerable
      environment.
- [ ] It does not overstate what a test or method can show.
- [ ] I have recorded a misuse review decision or marked it pending.

Content gate reviewer: `[name or pending]`

## Safety, Privacy, Licence, and Maintenance

- Safety or misuse effects:
- Privacy or data effects:
- Licence and DCO sign-off:
- Maintenance owner and reference freshness:
- Known limitations or open questions:

## Checklist

- [ ] I read `CONTRIBUTING.md` and `RESPONSIBLE_USE.md`.
- [ ] Commits are signed off under the DCO (`git commit -s`).
- [ ] Generated template copies were made by `tools/sync_shared.py`, not by
      hand.
- [ ] `skills/catalogue.yaml` is updated if a skill was added, renamed, or
      removed.
