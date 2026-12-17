# Feasibility Subset Addendum — Plan Agent — 2026-12-17

The original Stage 0 feasibility attempt (2026-12-17) used OpenCode's default
build agent. The first two runs (`ai-safety-evaluation` baseline and generic)
timed out at 100 seconds while writing files and continuing tool loops. The
attempt was aborted after 2/15 runs and none of those partial outputs was
scored or used.

Before re-running, all conditions were changed to OpenCode's `plan` agent to
reduce write/tool-loop overhead and keep the comparison focused on final
written guidance. The frozen items are unchanged:

- runtime: OpenCode v2.4.5
- model: `freepi/deepseek-v4.1-flash`
- skill commit: `8832ab85051646fd987a6fd8da18bd197cfccd4a`
- tasks: five first activation fixtures listed in the original pre-registration
- conditions: baseline, generic, ASSAI skill
- generic checklist and hash: unchanged
- outcomes: execution, skill loading, and deterministic surface indicators only

Runner change: `--agent plan` added to the OpenCode command; timeout 90 seconds
per run. All fifteen runs are newly executed from scratch. This addendum is
recorded before the replacement run; the report will label the result
`SELF_REVIEWED` and retain the aborted-attempt limitation.
