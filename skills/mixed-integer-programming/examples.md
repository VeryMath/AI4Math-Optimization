# 混合整数规划（MIP）示例

以下为自包含的小规模数学问题，用于验证建模、求解与独立检查。数据为明确给定的教学实例；不代表外部 benchmark 结果。

## 示例 1：0-1 背包

最大化 8x₁+6x₂+5x₃+4x₄，约束 4x₁+3x₂+2x₃+2x₄≤6，变量均为二进制。

安装依赖：`python -m pip install scipy numpy`。使用 SciPy MILP 接口及 HiGHS 求解器。SciPy 默认最小化，因此模型使用负目标；报告将目标和界转换回最大化方向。

```python
from time import perf_counter

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

values = np.array([8, 6, 5, 4], dtype=float)
weights = np.array([4, 3, 2, 2], dtype=float)
started = perf_counter()
result = milp(
    c=-values,
    integrality=np.ones(4),
    bounds=Bounds(np.zeros(4), np.ones(4)),
    constraints=LinearConstraint(weights[None, :], -np.inf, 6),
    options={"mip_rel_gap": 0.0},
)
elapsed_seconds = perf_counter() - started
if result.x is None:
    raise RuntimeError(result.message)
x = result.x
tol = 1e-7
integer_error = float(np.max(np.abs(x - np.rint(x))))
constraint_error = max(0.0, float(weights @ x - 6), float(-x.min()), float(x.max()-1))
objective = float(values @ x)
if integer_error > tol or constraint_error > tol:
    raise ValueError("Solution violates the original model")
if not np.isclose(objective, -result.fun, rtol=0, atol=tol):
    raise ValueError("Objective mismatch")
print({"status": result.status, "message": result.message, "objective": objective,
       "x": x.tolist(), "integer_error": integer_error, "constraint_error": constraint_error,
       "best_bound": -result.mip_dual_bound, "mip_gap": result.mip_gap, "elapsed_seconds": elapsed_seconds})
if result.status != 0 or not np.isclose(objective, 13.0, rtol=0, atol=tol):
    raise ValueError("Expected optimum 13 was not established")
```

独立数学依据：选择物品 1 和 3 可得 13；选 1 时剩余容量为 2，最多增加 5；不选 1 时容量 6 无法同时容纳物品 2、3、4，最多获得 11。故最大目标值为 13。

## 示例 2：指派问题

三名员工与三个任务的一对一指派，成本矩阵为

```text
4  1  3
2  0  5
3  2  2
```

二进制变量 x[i,j] 表示员工 i 是否承担任务 j，每行、每列的变量和均为 1。

```python
from time import perf_counter

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

cost = np.array([[4, 1, 3], [2, 0, 5], [3, 2, 2]], dtype=float)
n = len(cost)
rows = np.eye(n).repeat(n, axis=1)
cols = np.tile(np.eye(n), (1, n))
A = np.vstack([rows, cols])
started = perf_counter()
result = milp(c=cost.ravel(), integrality=np.ones(n*n),
              bounds=Bounds(0, 1), constraints=LinearConstraint(A, 1, 1),
              options={"mip_rel_gap": 0.0})
elapsed_seconds = perf_counter() - started
if result.x is None:
    raise RuntimeError(result.message)
x = result.x.reshape(n, n)
tol = 1e-7
integer_error = float(np.max(np.abs(x - np.rint(x))))
constraint_error = max(float(np.max(np.abs(x.sum(axis=0)-1))),
                       float(np.max(np.abs(x.sum(axis=1)-1))),
                       0.0, float(-x.min()), float(x.max()-1))
objective = float(np.sum(cost*x))
if integer_error > tol or constraint_error > tol:
    raise ValueError("Solution violates the original model")
if not np.isclose(objective, result.fun, rtol=0, atol=tol):
    raise ValueError("Objective mismatch")
print({"status": result.status, "message": result.message, "objective": objective,
       "x": x.tolist(), "integer_error": integer_error, "constraint_error": constraint_error,
       "best_bound": result.mip_dual_bound, "mip_gap": result.mip_gap, "elapsed_seconds": elapsed_seconds})
if result.status != 0 or not np.isclose(objective, 5.0, rtol=0, atol=tol):
    raise ValueError("Expected optimum 5 was not established")
```

独立数学依据：枚举三个任务的六种排列，成本分别为 6、11、5、9、7、6；最小值为 5。

## 结果验收

- 有可行解时，独立计算原目标、所有约束误差与整数误差；记录求解器状态、终止原因、最优界、MIP gap 和运行时间。
- 超时或达到资源限制时，保留已获得的可行解及最优界；无解时不读取变量值。
- 只有证据支持最优性时才报告最优解。不可行、无界和未知状态分别报告。
