"""Exact cubic certificate for the upper growth exponent of caterpillar values."""
from fractions import Fraction
from math import comb


POTENTIAL = (
    (501, 72, 12, 4),   # reduced pair modulo 2 equals (0,1)
    (733, 180, 26, 60), # (1,1)
    (592, 187, 30, 62), # (1,0)
)


def product(first, second):
    result = [0] * (len(first) + len(second) - 1)
    for i, x in enumerate(first):
        for j, y in enumerate(second):
            result[i+j] += x*y
    return result


def power(poly, k):
    result = [1]
    for _ in range(k):
        result = product(result, poly)
    return result


def homogeneous(row, numerator, denominator):
    """denominator^3 * f(numerator/denominator), as a polynomial."""
    result = [0]*4
    for k, coeff in enumerate(row):
        term = product(power(numerator,k),power(denominator,3-k))
        for i, value in enumerate(term):
            result[i] += coeff*value
    return result


def coefficients(state):
    d = [4,-1]
    first = product(power(d,4),POTENTIAL[state])
    cut = homogeneous(POTENTIAL[(state+1)%3],[4,-2],d)
    stay = homogeneous(POTENTIAL[2],[0,2],d) if state else [0]*4
    poly = [999 * value for value in first]
    for i in range(4):
        poly[i] -= 2000*(cut[i]+stay[i])
    # Coefficient of X^i Y^(11-i) in (X+Y)^11 * poly(X/(X+Y)).
    return [sum(v*comb(11-k,i-k) for k,v in enumerate(poly) if k<=i)
            for i in range(12)]


def verify():
    for state in range(3):
        values = coefficients(state)
        assert min(values) > 0
        print(f"state {state}, minimum homogeneous coefficient {min(values)}")
    assert all(500 < p[0] <= sum(p) < 1000 and min(p)>0 for p in POTENTIAL)
    ratio = Fraction(999,1000) + Fraction(2,2**13)
    assert 2 * ratio.numerator**1000 < ratio.denominator**1000
    branch_weight = Fraction(1,2**20)
    decorated = ratio + 8*branch_weight/(1-4*branch_weight)
    assert 2 * decorated.numerator**1000 < decorated.denominator**1000
    print("Certified weighted contraction and counting exponent 13999/14000.")
    print("Certified exponent 27999/28000 for trees close to a path and its leaves.")


if __name__ == "__main__":
    verify()
