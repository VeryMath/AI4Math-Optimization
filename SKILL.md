---
name: ai4math-optimization
description: Route AI4Math optimization tasks to the appropriate bundled skill package.
---


## Skill Version Check

Before using this Skill for a research task, resolve this SKILL.md to its actual source file (follow installation symlinks). The shared checker is `scripts/check_skill_version.py` relative to this file's directory. Run it with Python 3.10+ and Git; use one absolute task-record directory outside the installed repository for the entire research task:

    python "<absolute checker path>" --skill "<absolute SKILL.md path>" --task-dir "<absolute task record directory>"

If `pinned=true`, use that version and keep it unchanged; repeat this check when reloading the Skill. For `update_available`, `different_version`, `local_ahead`, `stale`, or `locally_modified`, briefly show the upstream status and available change summary, then ask whether to keep the current version or update. Never overwrite local modifications or automatically update. After the user chooses the version, rerun with `--pin` and the same task directory. An approved update must be checked again from the updated checkout before pinning. For `unknown`, report the reason; if a local Git snapshot is available and the user chooses to proceed, pin it without claiming it is current. If the checker or Git checkout is unavailable, report that version verification is unavailable. On `task_version_changed`, stop using the changed Skill for the current task. Never delete or replace an existing task record to bypass this check.

# AI4Math Optimization

Use this repository as a routing layer for optimization workflows.

## Packages

- [optimization-derivation](skills/optimization-derivation/SKILL.md) for duals, KKT systems and proximal operators.
- [convergence-analysis](skills/convergence-analysis/SKILL.md) for iteration rates, parameter regimes and endpoint checks.

- `skills/cdopt-solver/`: CDOpt and manifold-constrained optimization
  modeling, validation, and runner generation. Read `SKILL.md`, README,
  references, and scripts before use.
- `skills/mip-solver/`: MIP and MILP modeling workflows.
- `skills/socp-solver/`: SOCP modeling and solver workflows.
- `skills/solver-setup/`: environment setup and troubleshooting for a solver
  already specified by the user or modeling task.
- `skills/osqp-solver/`: continuous convex QP modeling, OSQP execution,
  status gates, and independent solution or infeasibility-certificate checks.
- `skills/optskills/`: natural-language operations-research and LP modeling
  through released OptSkills problem-archetype cards. Read its `SKILL.md`,
  combined `skill_library/index.json`, and selected card files. Modeling is
  self-contained; choose the solver here and use `solver-setup` if that target
  needs environment setup.

Prefer package-local instructions over this router when running a concrete
workflow.
