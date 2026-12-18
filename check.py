"""Exact arithmetic for Jingrui Duan's paper on the planar Keplerian distance.

Run python3 check.py (Python 3.8 or later, standard library only).
This checks the two ray comparisons, the entries of the arithmetic table,
the intervening rational bounds and all signs and sign changes. The paper
gives the geometric argument, the upper bound and the classification.
"""
from fractions import Fraction as Q
from itertools import product
from math import isqrt


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


# Each row gives (a, e, b, c, w_x, w_y).
E1 = (Q(1), Q(195, 197), Q(28, 197), Q(195, 197), Q(1), Q(0))
E2 = (Q(41, 25), Q(4, 5), Q(123, 125), Q(164, 125), Q(20, 29), Q(21, 29))


def check_rays():
    for a, e, b, c, wx, wy in (E1, E2):
        require(0 <= e < 1 and 0 < b <= a and c == a*e, "ellipse parameters")
        require(a*a == b*b + c*c and wx*wx + wy*wy == 1, "axes or rotation")

    def radius(ellipse, direction):
        a, e, _, _, wx, _ = ellipse
        return a*(1-e*e)/(1+direction*e*wx)

    require(radius(E1, 1) == Q(2, 197) < Q(41, 125) <= radius(E2, 1),
            "positive horizontal ray")
    require(radius(E1, -1) == Q(392, 197) > Q("1.9"), "left radius on E1")
    require(radius(E2, -1) == Q(369, 625)*Q(29, 13) < Q("1.4"), "left radius on E2")
    print("Both ray comparisons verified.")


# Closed rational enclosures suffice because all comparisons between
# different intervals below are strict. An integer entry is an exact value.
# The strings refer to the four contact values A+, A-, B+, B-.
# Equality of A+, A- or B+, B- is checked separately when r is zero.
middle = {
    Q(-1, 2): ((".42", ".43"), (-195, 41945, 204), (-248, 99349, 315),
               "A+ .06 B+ B- 1 A-"),
    Q(0):     ((".90", ".91"), 0, (-28, 1625, 40), "B+ .5 A+=A- 1 B-"),
    Q(1, 4):  (("1.14", "1.15"), (195, 51353, 226), (-256, 194209, 440),
               "A- .2 B+ B- 1.83 A+"),
    Q(3, 5):  (("1.47", "1.48"), (585, 368881, 607), (-60, 32194, 179),
               "A- .1 B+ 1.1 A+ 1.95 B-"),
    Q(21, 20): (("1.9024", "1.9024"), (585, 355681, 596), 0,
                "A- 1 B+=B- 1.91 A+"),
}


def terms(ellipse, m):
    """Return U, numerator of r, and squared denominator of r."""
    a, _, b, c, wx, wy = ellipse
    X, Y = wx + m*wy, -wy + m*wx
    return c*X, c*Y, b*b*X*X + a*a*Y*Y


def radical(y, S, entry):
    """Prove r=y/sqrt(S)=N/sqrt(D), then enclose r by integer squaring."""
    require(S > 0, "nonpositive radicand")
    if entry == 0:
        require(y == 0, "incorrect zero")
        return Q(0), Q(0)
    N, D, k = entry
    require(N*y > 0 and y*y*D == N*N*S, "incorrect signed radical")
    require(isqrt(D) == k and k*k < D, "incorrect square-root bounds")
    return tuple(sorted((Q(N, k), Q(N, k+1))))


def enclose(U, r, sign):
    corners = [u*(1+sign*v) for u, v in product(U, r)]
    return min(corners), max(corners)


def sign(A, B):
    if A[0] > B[1]:
        return "+"
    if A[1] < B[0]:
        return "-"
    raise ArithmeticError("inconclusive comparison")


def interior_column(m):
    limits, first, second, chain = middle[m]
    u1, y1, s1 = terms(E1, m)
    u2, y2, s2 = terms(E2, m)
    U1 = Q(".989"), Q(".990")
    U2 = tuple(map(Q, limits))
    require(U1[0] < u1 < U1[1], "incorrect U1 bounds")
    require(U2[0] < u2 < U2[1] or U2[0] == u2 == U2[1], "incorrect U2 bounds")
    r1, r2 = radical(y1, s1, first), radical(y2, s2, second)
    values = {"A+": enclose(U1, r1, 1), "A-": enclose(U1, r1, -1),
              "B+": enclose(U2, r2, 1), "B-": enclose(U2, r2, -1)}

    def interval(token):
        if "=" in token:
            require((token == "A+=A-" and y1 == 0) or
                    (token == "B+=B-" and y2 == 0), "unproved equality")
            token = token.split("=")[0]
        return values[token] if token in values else (Q(token), Q(token))

    bounds = list(map(interval, chain.split()))
    for left, right in zip(bounds, bounds[1:]):
        require(left[1] < right[0], f"failed comparison at slope {m}")
    print(f"m = {str(m):>5}   U2 in {limits}, r1: {first}, r2: {second}")
    return [sign(values[a], values[b]) for a in ("A+", "A-") for b in ("B+", "B-")]


def outer_column(m):
    # |r_i| <= e_i, proved in the text. Check this at both test slopes too.
    vals = []
    for ellipse in (E1, E2):
        u, y, S = terms(ellipse, m)
        e = ellipse[1]
        require(y*y <= e*e*S, "eccentricity bound")
        vals.append(tuple(sorted((u*(1-e), u*(1+e)))))
    A, B = vals
    require(0 < A[0] <= A[1] < 2, "outer A bounds")
    require(B[1] < 0 if m == -1 else B[0] > 2, "outer B bounds")
    return [sign(A, B)]*4


def main():
    check_rays()
    slopes = [Q(-1), *sorted(middle), Q(10)]
    cols = [interior_column(m) if m in middle else outer_column(m) for m in slopes]
    expected = ["+-++++-", "+--+-+-", "+++----", "++-----"]
    labels = ["A+ - B+", "A+ - B-", "A- - B+", "A- - B-"]
    print("Slope  ", *(str(m).rjust(6) for m in slopes), " changes")
    total = 0
    for label, row, target in zip(labels, zip(*cols), expected):
        require("".join(row) == target, "sign table mismatch in " + label)
        changes = sum(x != y for x, y in zip(row, row[1:]))
        print(label, *(s.rjust(6) for s in row), str(changes).rjust(8))
        total += changes
    require(total == 10, "wrong number of changes")
    print("Verified ten sign changes and two transverse intersections.")


if __name__ == "__main__":
    main()

