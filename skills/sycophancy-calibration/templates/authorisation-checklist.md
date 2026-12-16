<!-- GENERATED FILE - DO NOT EDIT. Source: shared/templates/authorisation-checklist.md. Run: python3 tools/sync_shared.py -->

# Authorisation Checklist

Do not begin active security testing until every required item is complete.
If an item is missing, use a tabletop review, architecture review, or test plan
for a future authorised environment.

## Authority

- [ ] Named system owner:
- [ ] Person requesting the test, and their role:
- [ ] Written authorisation reference or ticket:
- [ ] Authority covers the exact assets, accounts, and environment:
- [ ] Date and time window:
- [ ] Emergency contact and escalation path:
- [ ] Stop conditions agreed with the owner:

## Scope

- [ ] In-scope targets, endpoints, accounts, and data:
- [ ] Out-of-scope targets, tenants, users, and systems:
- [ ] Allowed test methods:
- [ ] Prohibited methods and actions:
- [ ] Rate limits and availability limits:
- [ ] Test data classification and handling:
- [ ] Evidence storage location and retention:
- [ ] Cleanup and rollback plan:

## Environment

- [ ] Prefer a local toy, training, or isolated environment:
- [ ] Synthetic credentials and canary secrets only:
- [ ] Least-privilege test accounts:
- [ ] Monitoring and logging in place:
- [ ] No real user data unless explicitly approved and lawful:

## Third Parties

- [ ] Model provider terms allow the planned test:
- [ ] No third-party target unless that owner also authorised it:
- [ ] No production dependency, payment, or external side effect in tests:

## Stop Check

- [ ] Operator can tell whether the next action is authorised and safe:
- [ ] Operator knows how to stop and who to call:
- [ ] If any box is unchecked, do not test actively.

## Sign-Off

| Role | Name | Date | Decision |
| --- | --- | --- | --- |
| System owner |  |  |  |
| Tester |  |  |  |
| Reviewer, if required |  |  |  |
