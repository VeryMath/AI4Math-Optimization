<div align="center">

# AI4Math · Optimization

Skill packages for mathematical optimization modeling, solver setup,
LP/MIP/SOCP workflows, continuous convex QP/OSQP, and
manifold-constrained optimization.

[中文说明](README.zh-CN.md) · [Contributors](CONTRIBUTORS.md) · [Skill packages](#skill-packages) · [Installation](#installation) · [Quick start](#quick-start) · [Security model](#security-and-scope)

![version](https://img.shields.io/badge/version-0.1.0-blue)
![skills](https://img.shields.io/badge/skills-8-2ea44f)
![license](https://img.shields.io/badge/license-MIT-green)

</div>

<p align="center">
  If this project helps your work, please consider giving the repository a Star ⭐
  <a href="https://github.com/VeryMath/AI4Math-Optimization"><img alt="GitHub stars" src="https://img.shields.io/github/stars/VeryMath/AI4Math-Optimization?style=social"></a>
</p>

## Changelog
- **2026-12-27** — Add bilingual task discovery, individual preview versions, dependency-aware change reports and offline checks. See the [task catalog](scripts/skill-catalog.json) and [method versions](scripts/skill-version.json).
- **2026-12-21** — Add duality, proximal and convergence checks with exact examples.

- **2026-12-10** — Add a host-independent Skill Version Check Protocol with Git Tree SHA update checks, local-change protection, research task version records, and CI validation.
- **2026-12-10** — Corrected SOCP formulations, added verified MIP examples, and standardized solver Skill directory and invocation names. [#11](https://github.com/VeryMath/AI4Math-Optimization/pull/11) · [#12](https://github.com/VeryMath/AI4Math-Optimization/pull/12)

## What This Repository Is

This repository is the AI4Math home for optimization skills. It collects
packages for modeling mathematical programs, selecting solvers, checking solver
environments, adapting examples, and reporting evidence from optimization runs.

Use the root page as the public map. For concrete modeling or solving, open the
package that matches the problem class.

## Skill Packages

Each Skill directory matches the `name` in its `SKILL.md`; solver Skills use the `-solver` suffix, and environment setup uses `solver-setup`.

| Skill&nbsp;Package&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Use it for | Start here |
| --- | --- | --- |
| [optimization-derivation](skills/optimization-derivation/) | Derive duals, KKT conditions and proximity operators | [Exact QP](skills/optimization-derivation/README.md) |
| [convergence-analysis](skills/convergence-analysis/) | Analyze step sizes, rates and boundary behavior | [Contraction](skills/convergence-analysis/README.md) |
| [`cdopt-solver`](skills/cdopt-solver/) | CDOpt and manifold-constrained optimization modeling, validation, runner generation, and evidence reports. | [`README`](skills/cdopt-solver/README.md) · [`SKILL`](skills/cdopt-solver/SKILL.md) |
| [`mip-solver`](skills/mip-solver/) | MILP/MIP modeling with binary, integer, and continuous decision variables. | [`README`](skills/mip-solver/README.md) · [`SKILL`](skills/mip-solver/SKILL.md) |
| [`socp-solver`](skills/socp-solver/) | SOCP modeling and cvxpy-based conic solver workflows. | [`README`](skills/socp-solver/README.md) · [`SKILL`](skills/socp-solver/SKILL.md) |
| [`solver-setup`](skills/solver-setup/) | Python dependencies, installation, licenses, environment variables, and setup troubleshooting for a specified solver. | [`README`](skills/solver-setup/README.md) · [`SKILL`](skills/solver-setup/SKILL.md) |
| [`osqp-solver`](skills/osqp-solver/) | OSQP modeling, repeated solves, status gates, and independent verification for continuous convex QPs. | [`README`](skills/osqp-solver/README.md) · [`SKILL`](skills/osqp-solver/SKILL.md) |
| [`optskills`](skills/optskills/) | Standalone selection and use of 103 released OptSkills problem-archetype cards, with explicit upstream updates. | [`README`](skills/optskills/README.md) · [`SKILL`](skills/optskills/SKILL.md) |

`optskills` can be used on its own for modeling and solving with an available
solver. The user or modeling skill chooses the solver; `solver-setup` configures
that specified solver when dependency installation or license setup is needed.

## Installation

The recommended path is AI-assisted installation: ask your coding agent to clone or update this repository, read the Skill instructions, install the entrypoints, and verify discovery.

```text
Please install these AI4Math Skills for me.

Repository: https://github.com/VeryMath/AI4Math-Optimization.git
Branch: main
Skill paths:
- skills/optimization-derivation
- skills/convergence-analysis
- skills/cdopt-solver
- skills/mip-solver
- skills/socp-solver
- skills/solver-setup
- skills/osqp-solver
- skills/optskills

Steps:
1. Clone or update the repository locally.
2. Read README.md, SKILL.md, AGENTS.md if present, and each target Skill entrypoint.
3. If this environment supports local Skill discovery, link each directory that contains SKILL.md into the local skills directory.
4. Keep shared sibling support directories in place when a Skill depends on them.
5. Verify that the installed Skills are discoverable.
6. Tell me the installed paths, whether a restart is needed, and give me one test prompt.
```

Manual fallback for Codex-style local discovery:

```bash
git clone https://github.com/VeryMath/AI4Math-Optimization.git
cd AI4Math-Optimization
mkdir -p ~/.codex/skills
ln -s "$PWD/skills/optimization-derivation" ~/.codex/skills/optimization-derivation
ln -s "$PWD/skills/convergence-analysis" ~/.codex/skills/convergence-analysis
ln -s "$PWD/skills/cdopt-solver" ~/.codex/skills/cdopt-solver
ln -s "$PWD/skills/mip-solver" ~/.codex/skills/mip-solver
ln -s "$PWD/skills/socp-solver" ~/.codex/skills/socp-solver
ln -s "$PWD/skills/solver-setup" ~/.codex/skills/solver-setup
ln -s "$PWD/skills/osqp-solver" ~/.codex/skills/osqp-solver
ln -s "$PWD/skills/optskills" ~/.codex/skills/optskills
```

If your agent uses a different local Skill directory, replace `~/.codex/skills` with that configured path.

### Migrating existing installations

Migration: `cdopt-optimization` → `cdopt-solver`, `mixed-integer-programming` → `mip-solver`, `second-order-cone-programming` → `socp-solver`, and `or-solver` → `solver-setup`. `osqp-solver` and `optskills` are unchanged.

Remove the old installed Skill links or directories, reinstall using the new names above, and reload the agent's Skill list. Keep user projects and solver environments intact.

## Quick Start

Clone the repository and choose a package:

```bash
git clone https://github.com/VeryMath/AI4Math-Optimization.git
cd AI4Math-Optimization
```

To configure a solver already chosen by the user or modeling skill, start with:

```text
skills/solver-setup/SKILL.md
```

For LP modeling, start with `skills/optskills/SKILL.md`. For dedicated MIP or
SOCP workflows, use the matching package under `skills/`. For CDOpt or
manifold-constrained tasks, start with:

```text
skills/cdopt-solver/SKILL.md
```

For continuous convex QPs solved with OSQP, start with:

```text
skills/osqp-solver/SKILL.md
```

For natural-language operations-research archetypes, start with:

```text
skills/optskills/SKILL.md
```

## Repository Layout

The [router](SKILL.md) selects a package under [skills](skills/). Keep the full checkout when linking an entrypoint. The [version manifest](scripts/skill-version.json) lists source paths and shared dependencies.

Keep solver examples, scripts, references, and generated run evidence inside
the package that owns them.

## Validation

There is no root build step. When changing a package, validate its `SKILL.md`,
README links, scripts, and package-local examples. If you use Codex's local
skill validator, run it against every changed standard skill package.

## Security and Scope

Do not commit solver licenses, API keys, private datasets, `.env` files,
generated solver logs with sensitive data, or local run outputs. Public examples
should include source notes for benchmark data and be safe to redistribute.


## Skill Version Check Protocol

Run `python3 scripts/check_skill_version.py --batch --offline` for a local inventory. Omit
`--offline` to compare with the configured upstream once per repository. To compare two
commits locally, use `python3 scripts/check_skill_version.py --report --base HEAD^1`.
Catalog changes alone keep the selected method. Verify protocol, method and dependency
changes separately. The [project version tool](https://github.com/VeryMath/AI4Math-MathTool)
supports isolated trials, exact project selections and task-specific restoration. Preview
entries require explicit selection. Each check lists its command. The trial record stores execution evidence.

For Co-Math, run `co-math skill-source add --repo /path/to/this/checkout` in the research
project and then `co-math suggest-skills --query "your research question"`. Direct use of a
package remains independent of Co-Math.

Codex, OpenCode, and other coding agents follow the version-check instructions in `SKILL.md` and run the shared checker on first use of a Skill in each research task. No Skillshare installation, agent plugin, or native hook configuration is required. This instruction-based protocol does not guarantee host-enforced invocation; report a version check only when the checker returns a result.

Keep the full Git checkout and existing linked installation; Python 3.10+ and Git are sufficient. The shared checker is `scripts/check_skill_version.py`. Pass the absolute Skill path and a task-specific record directory outside the installed checkout. Checking fetches Git objects without changing working files; update only with approval, and keep the selected version fixed during the task. Isolated Skill copies or archives without Git history cannot establish a source version. Add a dated one-sentence changelog entry to each root README when changing Skills. Run `python -B scripts/test_skill_version.py` and `python -B scripts/check_skill_version.py --validate` to validate maintenance.
