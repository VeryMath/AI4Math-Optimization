# optimization-derivation

[English](README.md) · [执行说明](SKILL.md)

> 求约束 x+y=1 下 (x²+2y²)/2 的对偶问题，并求 v=τ 时 τ|·| 的近端映射。

取 L=f+λ(x+y−1)，对偶目标为 −3λ²/4−λ。λ=−2/3 时，原问题解为 (2/3,1/3)，原始与对偶目标值均为 1/3。近端映射在阈值处取零。另检验约束 x²≤0 下最小化 x，唯一可行点最优，驻点条件却无法满足。脚本需要 SymPy。

在完整仓库的当前技能目录运行以下命令。

```bash
python3 scripts/derive.py
```
