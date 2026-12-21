# convergence-analysis

[中文](README.zh-CN.md) · [Agent instructions](SKILL.md)

> Determine when gradient descent on (x²+4y²)/2 converges from every initial point.

The error matrix is diag(1−h,1−4h). Its Euclidean norm is the maximum absolute diagonal entry, strictly below one exactly for 0<h<1/2. At h=1/2, (0,1) alternates forever. The SymPy check also shows that failure in the Euclidean metric can coexist with contraction in a weighted norm.

Run from this package in a full checkout.

```bash
python3 scripts/metric.py
```
