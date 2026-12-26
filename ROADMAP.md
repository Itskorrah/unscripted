# Roadmap

This is a set of potential directions, not a promise or a list of implemented features. Preserve the lightweight V1 baseline before experimenting.

| Stage | Direction | Status |
|---|---|---|
| V1 — Skill | Portable, explicit-only independent ideation and execution | Initial source and documentation |
| V2 — Research | Investigate better opportunity discovery, novelty checks and evidence quality | Proposed |
| V3 — Studio | Optional independent research and critique agents, without imposing a creative persona | Proposed |
| V4 — Arena | Reproducible experiments across models, reasoning levels and agent hosts | Proposed |
| V5 — Evolution | Separate rounds in which models revisit and improve their own creations | Proposed |

## Immediate priorities

1. Install and smoke-test the current package in Codex, Claude Code and Antigravity. Verify discovery, explicit invocation and non-invocation for unrelated tasks. Confirm platform-specific metadata against current documentation.
2. Run several blank-slate experiments per host in separate, comparably provisioned workspaces. Preserve results, tool access, model/version, settings, execution budget, duration and interventions.
3. Compare against a minimal blank-slate prompt and lighter/heavier versions of the protocol; use blind artifact review where practical.
4. Add automated structural checks for metadata validity and parity of the two skill bodies if useful. Do not confuse these checks with real agent behaviour tests.
5. Investigate packaging and optional installer conveniences only if actual adoption warrants them. Keep the core free of runtime dependencies.
6. Decide on an explicit repository licence with the owner before advertising it as open-source licensed.

## Experiment design

Keep the evaluation separate from the creative run. Record actual outcomes, including incomplete or blocked runs, rather than discarding poor results. Vary one factor at a time where feasible. Model comparisons are confounded by different agent harnesses and tool access; report these limitations.

Possible experimental factors: protocol length, research depth, critique method, reasoning effort, tool budget, host and model. Avoid mandatory research or elaborate scoring procedures unless testing demonstrates a benefit. Prefer optional modules over a monolithic prompt.

## Definition of progress

An improvement should demonstrate stronger independent idea selection, real utility, differentiation, quality of execution, or verification without materially increasing creative bias or weakening user control. More instructions and more features are not themselves evidence of progress.
