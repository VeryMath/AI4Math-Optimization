---
name: optimization-derivation
description: Derive a Lagrangian dual, KKT system or proximal map and certify the candidate against the original problem.
---

## Skill Version Check

Resolve the package symlink. Use Python 3.10+ and Git from the full checkout.
Run `python3 ../../scripts/check_skill_version.py --skill "$PWD/SKILL.md" --task-dir "$TASK_DIR"`
from the physical package directory, with TASK_DIR set to an absolute directory outside the checkout for this task.
Keep pinned sources fixed. On task_version_changed stop and report the change.
If unpinned, show local edits and upstream status before asking which version to keep.
Rerun with --pin after selection. Never overwrite edits or update automatically.
If verification is unavailable, identify the missing evidence.

## Workflow

1. Copy the primal objective, spaces, domains and constraint directions. Choose the inner product and the convention for the proximal scale. Label every reformulation as equivalent, a bound or a relaxation.
2. For minimization, write inequalities as g ≤ 0 with nonnegative multipliers. Minimize L over the domain before maximizing the dual. Keep the finite-domain conditions of every conjugate. For an affine composition, track adjoints and range restrictions.
3. Report primal feasibility, stationarity (including normal cones), dual feasibility and complementary slackness separately. State the constraint qualification used for necessity. Convexity plus a feasible KKT pair suffices for global optimality. Without convexity seek an independent lower bound.
4. For prox, solve 0 ∈ z − v + τ ∂f(z) on every active region. Check the kink, boundary, sign, uniqueness and scale. Substitute into the original inclusion.
5. Return the derivation, a certificate with residuals and any unresolved assumptions. For exact equality-constrained positive definite QPs use [the reference functions](scripts/derive.py) with integer or rational data. Report a rank failure before choosing a different derivation.

See [worked example](README.md) or [中文示例](README.zh-CN.md) for a reproducible check.
