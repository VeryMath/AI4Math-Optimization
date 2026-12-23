---
name: convergence-analysis
description: Analyze convergence, admissible step sizes and rates of iterative optimization algorithms including splitting methods and linear recurrences.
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

1. Freeze the objective class, initialization, update order, relaxation, stopping convention and quantifiers. For ADMM include all primal blocks, slack variables and the scaled or unscaled dual. Record which components use old iterates.
2. Choose the target (stationarity, feasibility, objective gap, distance or full sequence). Prove existence or label it an assumption. Derive a one-step relation using only stated smoothness, convexity or monotonicity.
3. For a descent candidate show lower boundedness, positive coefficients and telescoping. Distinguish summability, subsequences and uniqueness of the limit. Keep constants and norm conversions when stating a rate. For a quadratic recurrence use [the exact metric check](scripts/metric.py) on the error transition, after verifying the fixed point.
4. Test singular directions and both endpoints of the parameter interval. A failed metric test leaves other metrics open. Prove divergence with an explicit admissible initial state and orbit.
5. Return the theorem with quantifiers, derivation, admissible parameter intervals, counterexamples at excluded endpoints and open steps.

See [worked example](README.md) or [中文示例](README.zh-CN.md) for a reproducible check.
