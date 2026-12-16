# Expansion Readiness Audit — 2026-12-16

Status: **SELF_REVIEWED**. This is an author audit of the repository against the
[Vertical Expansion and Growth Guide](../expansion-backlog.md). It is **not**
independent review, a release approval, or a claim that the expansion is done.

Scope: `main` at `1452f08` plus the core-example and documentation additions on
the current branch.

## 1. Verdict

The six-skill foundation is internally coherent, and the first Agentic Systems
wave is shipped: `agent-architecture-review`, `mcp-integration-security-review`,
and `rag-system-review` are at `0.1.0` `experimental`. The public repository is
clean, the catalogue matches the nine packages, the original six have a current
baseline and the three new skills are validated, and all repository checks
pass. The two security audit skills have one OpenCode smoke run each, and
maintainer transcript review was completed on 2026-12-17.

The **expansion is not done**. The rest of Agentic Systems is done at first
wave; Data and Model Lifecycle, AI Engineering, Governance, and Industry
profiles are still proposals. Maintainer review is complete; full fixture-suite
runtime coverage and external reviewer records are not stored in the repository.
Release readiness is tracked in
[the release audit](release-readiness-2026-12-17.md).

## 2. Status by Guide Phase

| Guide area | Status | Evidence | What remains |
| --- | --- | --- | --- |
| Product boundary | Done | `PROJECT_SCOPE.md`, README | None |
| Public repository hygiene | Done | `.gitignore`, `git ls-files`, README | None |
| Nine-skill catalogue | Done | `skills/catalogue.yaml`, validator | None |
| Quality baseline | Done | Six-skill, Agentic Systems, AI Engineering, and Phase 1 specialist baselines | Refresh after future skill changes |
| Example coverage | Done | 26 example files | Human review of examples |
| Fixture coverage | Partial | 246 fixtures, 18–20 per skill | Original six have added method/evidence; new skills at validator minimum |
| Human review | Maintainer review complete | Maintainer reported transcript review completed 2026-12-17; local notes outside repo | Independent external reviewer records not published |
| Runtime compatibility | Reported working | `docs/compatibility/README.md` | OpenCode, Claude Code, Codex, Gemini CLI, and Cursor reported working; Qwen Code run records retained |
| Independent domain review | External records managed outside repo | `docs/reviews/README.md`, `docs/compatibility/README.md` | Named external reviewer records are not stored in the public repository |
| Agentic Systems expansion | First wave shipped | `agent-architecture-review`, `mcp-integration-security-review`, `rag-system-review` experimental | Runtime fixture runs and review for all three |
| AI Engineering | In progress | `dataset-quality-audit` and `model-documentation-review` shipped experimental | Remaining AI Engineering/Data candidates not built |
| AI Engineering and Governance | Not started | Backlog | Candidate skills not built |
| Advanced Research expansion | Not started | Interpretability references | Candidate packages not built |
| Industry profiles | Not started | Backlog | Profiles not started |
| Distribution | Partial | README, GitHub metadata | skills.sh verification, packs, demos |
| Community | Not started | GitHub metadata | Discussions disabled |
| Governance | Partial | `GOVERNANCE.md`, `SECURITY.md` | No named reviewers or monitored mailbox |

## 3. What Is Genuinely Complete

- Thirteen self-contained skill packages, all `0.1.0` `experimental`.
- 246 public fixtures, 18–20 per skill, across all 11 categories.
- 66 reference files with source, publisher, version/date, last-reviewed,
  status, and superseding-version metadata.
- 26 worked-example files, including end-to-end records for all thirteen skills.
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

Maintainer transcript review was completed on 2026-12-17 and local review notes
are kept outside the repository. All 246 fixtures retain
`judge: human_review_required`. The 30-case sample was selected for review.

### 4.2 Runtime coverage

OpenCode and Qwen Code ran the earlier 60 fixtures from the four research-pillar
skills. The two security audit skills have one OpenCode and one Qwen Code smoke
run each on minimal synthetic workspaces. A full 18-fixture attempt for both
skills failed after four app runs and one timeout when the free provider quota
was exhausted; this is an execution failure, not a skill result.
`agent-architecture-review` has one bwrap-launched OpenCode wiring run with a
tiny local model; that is not a fixture evaluation. The MCP and RAG skills have
no recorded fixture runtime run. Maintainer and reviewer reports record working
use in OpenCode, Claude Code, Codex, Gemini CLI, and Cursor on 2026-12-17. The
compatibility matrix records the source of each report.

### 4.3 Independent review

Maintainer transcript review was completed on 2026-12-17. External domain review
records are managed outside the public repository. Skills remain at status
`experimental` in the `v0.1.0` release.

### 4.4 Fixture depth

Every fixture category is at the validator minimum; the six original skills now
have two `method` and two `evidence` cases, while the new skill and the other
categories remain at one or the minimum. The suite is a compliance floor, not a
designed sample. Add cases where a real weakness appears.

### 4.5 Expansion

The first Agentic Systems wave is shipped as experimental:
`agent-architecture-review`, `mcp-integration-security-review`, and
`rag-system-review`. The AI Engineering wave has started with
`dataset-quality-audit` and `model-documentation-review`. The remaining
AI Engineering, Governance, and Industry skills are not built. The backlog
defines candidates and boundaries; it does not ship them.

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
- Ran and recorded one OpenCode smoke case each for
  `app-security-audit` and `repository-security-audit` on minimal synthetic
  workspaces. Both loaded the expected skill.
- Added the first Agentic Systems skill, `agent-architecture-review`, with
  methodology, failure handling, references, worked example, and 18 fixtures.
- Added `mcp-integration-security-review` and `rag-system-review` to complete
  the first Agentic Systems wave, each with references, worked example, and 18
  fixtures.
- Added two weakness-driven `method` and two `evidence` fixtures to each of the
  six original skills, raising public fixtures from 108 to 174 with the three
  Agentic Systems packages, to 210 with the two AI Engineering packages, and to
  246 with the two Phase 1 specialist skills.
- Recorded one Qwen Code smoke run per audit skill, a bwrap-launched OpenCode
  wiring check, and the failed full-suite attempt due to provider quota.

## 6. Recommended Next Sequence

1. Merge this agentic-systems wave branch.
2. Run the 30-case human-review batch when a reviewer is available.
3. Retry the full fixture suites for `app-security-audit` and
   `repository-security-audit` with a funded/approved model or external runner,
   and in a second runtime beyond the current smoke.
4. Add runtime fixture runs for the three Agentic Systems skills.
5. Add further weakness-driven fixtures where a real failure appears.
6. Start the Data and Model Lifecycle wave with `dataset-provenance-review`.

## 7. Limitations

- This audit is a self-assessment against a planning guide, not a certification.
- The end-to-end examples are synthetic and do not establish skill
  effectiveness.
- The scores and status labels describe repository state, not deployed
  behaviour.
- The blocked items require people, runtimes, or accounts that are not present
  in this environment.
