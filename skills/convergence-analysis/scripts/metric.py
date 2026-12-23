from sympy import Interval, Matrix, Rational, diag, eye, symbols, reduce_inequalities


def contraction(transition, metric):
    a, p = Matrix(transition), Matrix(metric)
    if not all(x.is_Rational for x in list(a) + list(p)):
        raise ValueError("Use exact rational matrices")
    if p != p.T or not p.is_positive_definite:
        raise ValueError("Metric must be symmetric positive definite")
    gap = p - a.T * p * a
    return gap.is_positive_definite, gap


if __name__ == "__main__":
    h = symbols("h", real=True)
    a = diag(1-h, 1-4*h)
    region = reduce_inequalities([v**2 < 1 for v in a.diagonal()], h)
    assert region.as_set() == Interval.open(0, Rational(1, 2))
    boundary = a.subs(h, Rational(1, 2))
    start = Matrix([0, 1])
    assert boundary * start == -start and boundary**2 * start == start
    shear = Matrix([[0, 2], [0, 0]])
    assert contraction(shear, eye(2))[0] is False
    assert contraction(shear, diag(1, 5))[0] is True
    print(region, "period 2 at upper endpoint, weighted contraction verified")
