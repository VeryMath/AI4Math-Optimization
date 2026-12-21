# convergence-analysis

[English](README.md) · [执行说明](SKILL.md)

> 对 (x²+4y²)/2 做梯度下降，求从任意初值收敛到零的步长范围。

误差矩阵为 diag(1−h,1−4h)，欧氏范数等于对角元绝对值的最大值。因此 0<h<1/2。取 h=1/2 和初值 (0,1) 得到二周期。SymPy 示例另给出欧氏范数检查失败、加权范数检查通过的矩阵。

在完整仓库的当前技能目录运行以下命令。

```bash
python3 scripts/metric.py
```
