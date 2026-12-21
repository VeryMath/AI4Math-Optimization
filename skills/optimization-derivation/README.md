# optimization-derivation

[中文](README.zh-CN.md) · [Agent instructions](SKILL.md)

> Derive the dual of min (x²+2y²)/2 with x+y=1. Also derive prox of τ|·| at v=τ.

With L=f+λ(x+y−1), the dual is max −3λ²/4−λ. Both values equal 1/3 at (2/3,1/3), λ=−2/3. At the kink the prox equals zero. For min x with x²≤0 the only feasible point is optimal despite stationarity being impossible. The script checks these cases with SymPy.

Run from this package in a full checkout.

```bash
python3 scripts/derive.py
```
