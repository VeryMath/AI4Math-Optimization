from sympy import Matrix, Rational, sign, symbols


def equality_qp(hessian, linear, constraints, rhs):
    # 最小化 xᵀHx/2 + cᵀx，约束 Ax=b。
    h, c, a, b = map(Matrix, (hessian, linear, constraints, rhs))
    if not all(v.is_Rational for m in (h, c, a, b) for v in m):
        raise ValueError("Use exact rational entries")
    if h != h.T or not h.is_positive_definite or a.rank() != a.rows:
        raise ValueError("Require a symmetric positive definite H and independent constraints")
    u = h.LUsolve(a.T)
    lam = (a * u).LUsolve(-b - a * h.LUsolve(c))
    z = c + a.T * lam
    x = -h.LUsolve(z)
    primal = x.dot(h * x) / 2 + c.dot(x)
    dual = -z.dot(h.LUsolve(z)) / 2 - lam.dot(b)
    if a*x != b or not (h*x + z).is_zero_matrix or primal != dual:
        raise ArithmeticError("KKT or dual value mismatch")
    return x, lam, primal


def prox_abs(v, tau):
    if tau <= 0:
        raise ValueError("Positive scale required")
    x = sign(v) * max(abs(v) - tau, 0)
    if (x == 0 and abs(v) > tau) or (x != 0 and x - v + tau * sign(x) != 0):
        raise ArithmeticError("Subgradient inclusion failed")
    return x


if __name__ == "__main__":
    result = equality_qp([[1, 0], [0, 2]], [0, 0], [[1, 1]], [1])
    assert result == (Matrix([2, 1])/3, Matrix([-2])/3, Rational(1, 3))
    assert [prox_abs(i, 1) for i in range(-2, 3)] == [-1, 0, 0, 0, 1]
    # x²≤0 的可行集为 {0}，约束梯度为零，无法抵消目标梯度 1。
    x, multiplier = symbols("x multiplier", real=True)
    assert (x + multiplier*x**2).diff(x).subs(x, 0) == 1
    print(result, "prox and constraint qualification checks passed")
