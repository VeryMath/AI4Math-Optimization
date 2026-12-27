<div align="center">

# AI4Math · 优化

面向数学优化建模、求解器配置、LP/MIP/SOCP workflow、连续凸 QP/OSQP
和流形约束优化的 AI4Math 技能集合。

[English](README.md) · [贡献者](CONTRIBUTORS.md) · [技能包](#技能包) · [安装](#安装) · [快速开始](#快速开始) · [安全边界](#安全边界)

![version](https://img.shields.io/badge/version-0.1.0-blue)
![skills](https://img.shields.io/badge/skills-8-2ea44f)
![license](https://img.shields.io/badge/license-MIT-green)

</div>

<p align="center">
  如果这个项目对你有帮助，欢迎为仓库点 Star ⭐
  <a href="https://github.com/VeryMath/AI4Math-Optimization"><img alt="GitHub Stars" src="https://img.shields.io/github/stars/VeryMath/AI4Math-Optimization?style=social"></a>
</p>

## 更新记录
- **2026-12-27** — 增加双语任务检索、独立预览版本、依赖变化报告和离线检查，详见[任务目录](scripts/skill-catalog.json)和[方法版本](scripts/skill-version.json)。
- **2026-12-21** — 新增对偶、近端映射和迭代收敛性分析及精确算例。

- **2026-12-10** — 增加统一的 Skill 版本检查规范，基于 Git Tree SHA 检查更新，保护本地修改并记录科研任务版本，提供 CI 验证。
- **2026-12-10** — 修正 SOCP 数学模型，补充经过验证的 MIP 示例，统一求解类 Skill 的目录与调用名称。 [#11](https://github.com/VeryMath/AI4Math-Optimization/pull/11) · [#12](https://github.com/VeryMath/AI4Math-Optimization/pull/12)

## 这个仓库是什么

这个仓库是 AI4Math 优化方向的技能入口，收集用于数学规划建模、求解器选择、环境检查、示例适配和优化运行证据报告的技能包。

根 README 负责说明地图；具体建模或求解时，请进入匹配问题类型的 `skills/` 子目录。

## 技能包

每个 Skill 的目录名与 `SKILL.md` 中的 `name` 一致；求解类统一使用 `-solver` 后缀，环境配置使用 `solver-setup`。

| Skill&nbsp;名称&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | 适用任务 | 入口 |
| --- | --- | --- |
| [optimization-derivation](skills/optimization-derivation/) | 推导对偶问题、KKT 条件和近端算子 | [二次规划](skills/optimization-derivation/README.zh-CN.md) |
| [convergence-analysis](skills/convergence-analysis/) | 分析步长、收敛速度和边界情形 | [收缩映射](skills/convergence-analysis/README.zh-CN.md) |
| [`cdopt-solver`](skills/cdopt-solver/) | CDOpt 和流形约束优化建模、验证、runner 生成和证据报告。 | [`README`](skills/cdopt-solver/README.md) · [`SKILL`](skills/cdopt-solver/SKILL.md) |
| [`mip-solver`](skills/mip-solver/) | 含 binary、integer 和 continuous 变量的 MILP/MIP 建模。 | [`README`](skills/mip-solver/README.md) · [`SKILL`](skills/mip-solver/SKILL.md) |
| [`socp-solver`](skills/socp-solver/) | SOCP 建模和基于 cvxpy 的锥优化求解流程。 | [`README`](skills/socp-solver/README.md) · [`SKILL`](skills/socp-solver/SKILL.md) |
| [`solver-setup`](skills/solver-setup/) | 为已指定的求解器检查 Python 依赖、安装软件包、配置许可证和环境变量，并排查配置错误。 | [`README`](skills/solver-setup/README.md) · [`SKILL`](skills/solver-setup/SKILL.md) |
| [`osqp-solver`](skills/osqp-solver/) | 面向连续凸 QP 的 OSQP 建模、重复求解、状态门槛与独立验证。 | [`README`](skills/osqp-solver/README.zh-CN.md) · [`SKILL`](skills/osqp-solver/SKILL.md) |
| [`optskills`](skills/optskills/) | 独立选择和使用 OptSkills 已发布的 103 个优化问题原型知识卡，并支持显式的上游更新。 | [`README`](skills/optskills/README.zh-CN.md) · [`SKILL`](skills/optskills/SKILL.md) |

`optskills` 可独立用于建模和求解。用户或建模任务选定求解器后，需要安装依赖或配置许可证时，由 `solver-setup` 配置这个指定目标。

## 安装

推荐方式是 AI 自动安装：让你的 coding agent 自己 clone 或更新仓库、读取 Skill 说明、安装入口并验证 discovery。

```text
请帮我安装这些 AI4Math Skills。

仓库：https://github.com/VeryMath/AI4Math-Optimization.git
分支：main
Skill 路径：
- skills/optimization-derivation
- skills/convergence-analysis
- skills/cdopt-solver
- skills/mip-solver
- skills/socp-solver
- skills/solver-setup
- skills/osqp-solver
- skills/optskills

请执行：
1. 本地 clone 或更新仓库。
2. 读取 README.md、SKILL.md、AGENTS.md（如果存在）以及每个目标 Skill 入口。
3. 如果当前环境支持本地 Skill discovery，把每个包含 SKILL.md 的目录链接到本地 skills 目录。
4. 如果某个 Skill 依赖相邻的共享支持目录，请保留这些 sibling 目录。
5. 验证安装后的 Skills 是否可被发现。
6. 告诉我安装路径、是否需要重启 agent，并给我一个测试 prompt。
```

Codex 风格本地 discovery 的手工 fallback：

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

如果你的 agent 使用别的本地 Skill 目录，把 `~/.codex/skills` 替换成对应配置路径。

### 旧版 Skill 迁移

旧名称与新名称：`cdopt-optimization` → `cdopt-solver`，`mixed-integer-programming` → `mip-solver`，`second-order-cone-programming` → `socp-solver`，`or-solver` → `solver-setup`。`osqp-solver` 和 `optskills` 保持不变。

已安装旧版 Skill 的用户，请移除旧版对应的安装链接或目录，再按上面的新名称重新安装，并重新加载 Agent 的 Skill 列表。不要删除用户项目或求解器环境。

## 快速开始

克隆仓库并选择技能包：

```bash
git clone https://github.com/VeryMath/AI4Math-Optimization.git
cd AI4Math-Optimization
```

用户或建模任务已经选定求解器后，环境配置从这里开始：

```text
skills/solver-setup/SKILL.md
```

LP 建模从 `skills/optskills/SKILL.md` 开始；MIP 和 SOCP 专项工作流请进入 `skills/` 下对应包。CDOpt 或流形约束优化从这里开始：

```text
skills/cdopt-solver/SKILL.md
```

连续凸 QP 与 OSQP workflow 从这里开始：

```text
skills/osqp-solver/SKILL.md
```

自然语言运筹优化问题原型从这里开始：

```text
skills/optskills/SKILL.md
```

## 仓库结构

[仓库入口](SKILL.md)按任务选择[技能包](skills/)。链接入口时保留完整仓库，在[版本清单](scripts/skill-version.json)中查看源文件和共享依赖。

求解器示例、脚本、references 和生成的运行证据应放在所属技能包内。

## 验证

这个仓库没有根级构建步骤。修改技能包后，请检查 `SKILL.md`、README 链接、脚本和包内示例；如果使用 Codex 本地 skill validator，请对每个变更过的标准技能包运行验证。

## 安全边界

不要提交求解器 license、API key、私有数据集、`.env` 文件、含敏感数据的 solver logs 或本地运行输出。公开示例应包含 benchmark 数据来源说明，并确认可以再分发。


## Skill 版本检查规范

运行 `python3 scripts/check_skill_version.py --batch --offline` 查看本地版本。去掉 `--offline` 后，每个仓库只查询一次上游。
用 `python3 scripts/check_skill_version.py --report --base HEAD^1` 比较本地提交。仅修改目录时沿用原方法。检查程序、方法和依赖发生变更时分别核对。
[项目版本工具](https://github.com/VeryMath/AI4Math-MathTool)支持独立试用、项目版本固定和任务恢复。预览版需要明确选择。清单中的检查指令与运行结果分别记录。

使用 Co-Math 时，可在研究项目中运行 `co-math skill-source add --repo /path/to/this/checkout` 登记当前仓库，再用 `co-math suggest-skills --query "研究问题"` 查找方法。单个 Skill 也可独立使用。

Codex、OpenCode 及其他 Coding Agent 统一按照 `SKILL.md` 中的版本检查指令，在科研任务首次使用对应 Skill 时运行公共检查程序。无需安装 Skillshare、Agent 插件或配置原生 Hook。该规范依赖 Agent 执行指令，无法保证宿主强制触发检查；应以检查程序的返回结果为准。

保留完整 Git 仓库并使用原有链接安装方式，Python 3.10+ 和 Git 即可运行检查，无需额外管理工具。版本检查由 `scripts/check_skill_version.py` 提供；使用绝对 Skill 路径与科研任务专用的版本记录目录（位于安装仓库之外）。检查只获取 Git 对象，不修改工作目录；用户批准后才更新，任务开始后保持选定版本。单独复制 Skill 或无 Git 历史的压缩包无法验证来源版本，请保留原始仓库。更新 Skill 时，在中英文 README 各增加一条日期和一句说明，CI 会检查。运行 `python -B scripts/test_skill_version.py` 和 `python -B scripts/check_skill_version.py --validate` 可验证维护机制。
