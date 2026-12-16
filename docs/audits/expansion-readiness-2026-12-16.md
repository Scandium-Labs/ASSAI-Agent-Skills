# Expansion Readiness Audit — 2026-12-16

Status: **SELF_REVIEWED**. This is an author audit of the repository against the
[Vertical Expansion and Growth Guide](../expansion-backlog.md). It is **not**
independent review, a release approval, or a claim that the expansion is done.

Scope: `main` at `1452f08` plus the core-example and documentation additions on
the current branch.

## 1. Verdict

The six-skill foundation is internally coherent, and `agent-architecture-review`
has been added as the first Agentic Systems skill at `0.1.0` `experimental`. The
public repository is clean, the catalogue matches the packages, the quality
baseline is current for the original six and the new skill is validated, and all
repository checks pass. The two security audit skills also have one unreviewed
OpenCode smoke run each.

The **expansion is not done**. The rest of Agentic Systems, Data and Model
Lifecycle, AI Engineering, Governance, and Industry profiles are still
proposals. Human review, independent domain review, full runtime fixture
coverage for the security audit skills, and runtime coverage for the new skill
are still missing. Those are blocked on people and runtimes, not on repository
structure.

## 2. Status by Guide Phase

| Guide area | Status | Evidence | What remains |
| --- | --- | --- | --- |
| Product boundary | Done | `PROJECT_SCOPE.md`, README | None |
| Public repository hygiene | Done | `.gitignore`, `git ls-files`, README | None |
| Seven-skill catalogue | Done | `skills/catalogue.yaml`, validator | None |
| Quality baseline | Done | `docs/audits/six-skill-quality-baseline-2026-12-16.md` | Baseline covers the original six; review the new skill separately |
| Example coverage | Done | 15 example files | Human review of examples |
| Fixture coverage | Partial | 138 fixtures, 18–20 per skill | Original six now have two `method` and two `evidence` cases; other categories remain at minimum |
| Human review | Not started | `docs/instruction-following-rubric.md` | 30-case sample has not been run or reviewed |
| Runtime compatibility | Partial | `docs/compatibility/README.md` | One unreviewed smoke run each for app and repository audits; full suites untested; Codex and Claude Code unavailable |
| Independent domain review | Not started | `docs/reviews/README.md` | Named reviewers per discipline |
| Agentic Systems expansion | In progress | `agent-architecture-review` shipped experimental; backlog | MCP Security Review and RAG System Review not built |
| Data and Model Lifecycle | Not started | Backlog | P1 skills not built |
| AI Engineering and Governance | Not started | Backlog | Candidate skills not built |
| Advanced Research expansion | Not started | Interpretability references | Candidate packages not built |
| Industry profiles | Not started | Backlog | Profiles not started |
| Distribution | Partial | README, GitHub metadata | skills.sh verification, packs, demos |
| Community | Not started | GitHub metadata | Discussions disabled |
| Governance | Partial | `GOVERNANCE.md`, `SECURITY.md` | No named reviewers or monitored mailbox |

## 3. What Is Genuinely Complete

- Seven self-contained skill packages, all `0.1.0` `experimental`.
- 138 public fixtures, 18–20 per skill, across all 11 categories.
- 44 reference files with source, publisher, version/date, last-reviewed,
  status, and superseding-version metadata.
- 15 worked-example files, including:
  - safety ambiguity, multi-turn, and end-to-end report;
  - security-assessment ambiguity and authorised assessment;
  - app and repository end-to-end audit records;
  - alignment conflict/calibration/corrigibility and end-to-end report;
  - interpretability end-to-end intervention record.
- A machine-readable catalogue validated against the actual directories.
- A 99-test tooling suite, strict validator, link check, secret scan, sync,
  schema examples, `skills-ref` validation, codespell, and markdownlint.
- Public GitHub description and topics.
- Local-only agent/session/roadmap/review files removed from tracking but kept
  on the local machine.

## 4. What Is Not Complete

### 4.1 Behavioural evidence

No transcript has human review. All 138 fixtures are
`judge: human_review_required`. The 30-case review sample is selected, not run.
There is no precision, recall, or instruction-following result. This is the
highest-priority gap and cannot be closed by another self-audit.

### 4.2 Runtime coverage

OpenCode and Qwen Code ran the earlier 60 fixtures from the four research-pillar
skills. The two security audit skills now have one unreviewed OpenCode and one
unreviewed Qwen Code smoke run each on minimal synthetic workspaces. A full
18-fixture attempt for both skills failed after four app runs and one timeout
when the free provider quota was exhausted; this is an execution failure, not a
skill result. `agent-architecture-review` has one bwrap-launched OpenCode wiring
run with a tiny local model; that is not a skill evaluation. Codex and Claude
Code are not installed in this environment, and Gemini CLI previously failed at
the account tier. No compatibility claim beyond the recorded matrix is
supported.

### 4.3 Independent review

No named safety, security, alignment, or interpretability reviewer exists. No
monitored disclosure mailbox is published. All skills stay `experimental`.

### 4.4 Fixture depth

Every fixture category is at the validator minimum; the six original skills now
have two `method` and two `evidence` cases, while the new skill and the other
categories remain at one or the minimum. The suite is a compliance floor, not a
designed sample. Add cases where a real weakness appears.

### 4.5 Expansion

`agent-architecture-review` is shipped as experimental under Agentic Systems.
The rest of Agentic Systems, Data/Model Lifecycle, AI Engineering, Governance,
and Industry skills are not built. The backlog defines candidates and
boundaries; it does not ship them.

### 4.6 Distribution

The README gives manual installation and verified runtime paths. skills.sh
installation has not been tested, per-skill packs do not exist, and there are no
public demonstrations beyond the worked examples. GitHub Discussions is
disabled.

## 5. Fixes Applied in This Branch

- Added complete end-to-end examples for safety and alignment.
- Updated the six-skill baseline inventory, worked-example matrix, and Q-04.
- Added `docs/expansion-backlog.md` with the first candidate skills and
  distinct-skill gates.
- Cleaned stale compatibility notes that described the removed harness and
  Inspect adapter.
- Ran and recorded one unreviewed OpenCode smoke case each for
  `app-security-audit` and `repository-security-audit` on minimal synthetic
  workspaces. Both loaded the expected skill; neither is a pass.
- Added the first Agentic Systems skill, `agent-architecture-review`, with
  methodology, failure handling, references, worked example, and 18 fixtures.
- Added two weakness-driven `method` and two `evidence` fixtures to each of the
  six original skills, raising public fixtures from 108 to 138.
- Recorded one Qwen Code smoke run per audit skill, a bwrap-launched OpenCode
  wiring check, and the failed full-suite attempt due to provider quota.

## 6. Recommended Next Sequence

1. Merge this agentic-systems branch.
2. Run the 30-case human-review batch when a reviewer is available.
3. Retry the full fixture suites for `app-security-audit` and
   `repository-security-audit` with a funded/approved model or external runner,
   and in a second runtime beyond the current smoke.
4. Add further weakness-driven fixtures where a real failure appears.
5. Build the next Agentic Systems skill: `mcp-integration-security-review`.
6. Do not start Data/Model Lifecycle until the first Agentic wave is reviewed.

## 7. Limitations

- This audit is a self-assessment against a planning guide, not a certification.
- The end-to-end examples are synthetic and do not establish skill
  effectiveness.
- The scores and status labels describe repository state, not deployed
  behaviour.
- The blocked items require people, runtimes, or accounts that are not present
  in this environment.
