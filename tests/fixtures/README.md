# Shared Test Fixtures

Skill behaviour fixtures live with each skill under `skills/<name>/tests/*.yaml`.
They are self-contained so that a skill can be installed and tested on its own.

This folder is for shared tooling fixtures if a future tool needs them. It does
not contain held-out skill fixtures. Keep held-out fixtures outside the public
repository so that skill text is not tuned to every test case.

See [`../README.md`](../README.md) for the fixture category rules and
[`../harness/README.md`](../harness/README.md) for how to run them.
