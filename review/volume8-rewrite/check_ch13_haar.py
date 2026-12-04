#!/usr/bin/env python3
"""Volume 8, Chapter 13 (and the exercise moved to Volume 13, Chapter 8): det of left multiplication on n x n matrices,
the Hausdorff rotations (exact integer recursion, 3 does not divide b, no reduced word up to length 10 fixes (1,0,0)),
the measure of the p-adic squares, the local zeta integral, the Gamma integral at infinity."""
from fractions import Fraction as Fr
from itertools import product
from math import pi, gamma, exp, sqrt
import numpy as np, sympy as sp
from scipy.integrate import quad
from common import check, check_true, finish
for n in (2, 3):
    A = sp.Matrix(n, n, lambda i, j: sp.Symbol(f"a{i}{j}"))
    X = sp.Matrix(n, n, lambda i, j: sp.Symbol(f"x{i}{j}")); v = list(X.T.reshape(n*n, 1))
    L = (A*X).T.reshape(n*n, 1).jacobian(v)
    check_true(f"det of X -> AX on {n}x{n} matrices is det(A)^{n}", sp.expand(L.det() - A.det()**n) == 0)
r2 = sp.sqrt(2)
phi = {1: sp.Matrix([[1, -2*r2, 0], [2*r2, 1, 0], [0, 0, 3]])/3, -1: sp.Matrix([[1, 2*r2, 0], [-2*r2, 1, 0], [0, 0, 3]])/3}
rho = {1: sp.Matrix([[3, 0, 0], [0, 1, -2*r2], [0, 2*r2, 1]])/3, -1: sp.Matrix([[3, 0, 0], [0, 1, 2*r2], [0, -2*r2, 1]])/3}
check_true("phi is the rotation by arccos(1/3) about z, phi^-1 its inverse", phi[1]*phi[-1] == sp.eye(3) and phi[1][0, 0] == sp.Rational(1, 3) and sp.simplify(phi[1].det()) == 1)
check_true("rho is the rotation by arccos(1/3) about x, rho^-1 its inverse", rho[1]*rho[-1] == sp.eye(3) and sp.simplify(rho[1].det()) == 1)
# integer recursion of the text
step = {("p", 1): lambda a, b, c: (a - 4*b, b + 2*a, 3*c), ("p", -1): lambda a, b, c: (a + 4*b, b - 2*a, 3*c),
        ("r", 1): lambda a, b, c: (3*a, b - 2*c, c + 4*b), ("r", -1): lambda a, b, c: (3*a, b + 2*c, c - 4*b)}
M = {("p", 1): phi[1], ("p", -1): phi[-1], ("r", 1): rho[1], ("r", -1): rho[-1]}
letters = list(step); ok_rec = ok_b = ok_fix = True; count = 0
def words(k):
    if k == 0: yield (); return
    for w in words(k - 1):
        for s in letters:
            if w and w[0][0] == s[0] and w[0][1] == -s[1]: continue
            yield (s,) + w          # leftmost letter applied last
for k in range(1, 11):
    for w in words(k):
        if w[-1][0] != "p": continue
        t = (1, 0, 0)
        for s in reversed(w): t = step[s](*t)
        ok_b &= t[1] % 3 != 0; ok_fix &= t != (3**k, 0, 0); count += 1
        if k <= 4:
            vec = sp.Matrix([1, 0, 0])
            for s in reversed(w): vec = M[s]*vec
            ok_rec &= sp.simplify(vec - sp.Matrix([t[0], t[1]*r2, t[2]])/3**k) == sp.zeros(3, 1)
check_true("the integer recursion matches the matrices (words up to length 4)", ok_rec)
check_true(f"3 does not divide b for all {count} reduced words up to length 10 ending in phi^(+-1)", ok_b and ok_fix)
# p-adic squares: sample residues mod p^K
def sq_measure(p, K):
    tot = Fr(0)
    for x in range(1, p**K):
        v = 0; y = x
        while y % p == 0: y //= p; v += 1
        if v % 2: continue
        if p == 2:
            if v <= K - 3 and y % 8 == 1: tot += Fr(1, p**K)
        elif v < K and pow(y % p, (p - 1)//2, p) == 1: tot += Fr(1, p**K)
    return tot
for p, K in ((3, 7), (5, 5), (7, 4)):
    check(f"measure of squares in Z_{p} (residues mod {p}^{K})", float(sq_measure(p, K)), p/(2*(p + 1)), 2*p**(-K + 1))
check("measure of squares in Z_2 (residues mod 2^14)", float(sq_measure(2, 14)), 1/6, 1e-3)
# local zeta: sum_v p^{-v(s-1)} p^{-v}(1-1/p)
for p, s in ((2, 2.0), (3, 1.5), (5, 3.0)):
    check(f"local zeta integral at p = {p}, s = {s}", sum(p**(-v*(s - 1))*p**(-v)*(1 - 1/p) for v in range(200)), (1 - 1/p)/(1 - p**-s), 1e-12)
for s in (1.5, 2.0, 3.7):
    check(f"int e^(-pi x^2)|x|^(s-1) dx = pi^(-s/2) Gamma(s/2) at s = {s}", 2*quad(lambda x: exp(-pi*x*x)*x**(s - 1), 0, np.inf)[0], pi**(-s/2)*gamma(s/2), 1e-8)
# ---- numbers added in the rewrite (worked examples, workshop, new exercises, bridge)
from math import log
check("dx/x mass of [1,2]", quad(lambda x: 1/x, 1, 2)[0], log(2), 1e-12)
check("dx/x mass of [3,6]", quad(lambda x: 1/x, 3, 6)[0], log(2), 1e-12)
X = sp.Matrix(2, 2, sp.symbols("x0:4")); Ad = sp.diag(2, 1)
check("det of X -> diag(2,1) X on 2x2 matrices", (Ad*X).reshape(4, 1).jacobian(list(X.reshape(4, 1))).det(), 4, 0)
def reduced(k):
    out = [()]
    for _ in range(k):
        out = [w + (s,) for w in out for s in ("a", "A", "b", "B") if not w or {w[-1], s} not in ({"a", "A"}, {"b", "B"})]
    return out
B3 = [w for k in range(4) for w in reduced(k)]
check("reduced words of length <= 3", len(B3), 53, 0); check("|B_n| = 2*3^n - 1 at n = 3", 2*3**3 - 1, 53, 0)
check("words of length <= 3 starting with a", sum(1 for w in B3 if w and w[0] == "a"), 13, 0)
def red(w):
    out = []
    for s_ in w:
        if out and {out[-1], s_} in ({"a", "A"}, {"b", "B"}): out.pop()
        else: out.append(s_)
    return tuple(out)
img = {red(("a",) + w) for w in B3 if w and w[0] == "A"}
check_true("a W(a^-1) within B_3: e plus words of length <= 2 not starting with a (13 words)", len(img) == 13 and all(not w or (w[0] != "a" and len(w) <= 2) for w in img))
t = (1, 0, 0); seq = []
for s_ in ("p", "r", "p", "r"):
    t = step[(s_, 1)](*t); seq.append(t)
check_true("word example: (1,2,0),(3,2,8),(-5,8,24),(-15,-40,56)", seq == [(1, 2, 0), (3, 2, 8), (-5, 8, 24), (-15, -40, 56)])
check("word example: 15^2 + 2*40^2 + 56^2 = 81^2", 15**2 + 2*40**2 + 56**2, 81**2, 0)
check_true("word example: matrices give (1/81)(-15,-40 sqrt2,56)", sp.simplify(rho[1]*phi[1]*rho[1]*phi[1]*sp.Matrix([1, 0, 0]) - sp.Matrix([-15, -40*r2, 56])/81) == sp.zeros(3, 1))
check_true("word example: middle integers 2 mod 3", all(x[1] % 3 == 2 for x in seq))
check("Z_3 shells add up to 1", float(sum(Fr(2, 3)*Fr(1, 3**v) for v in range(60))), 1, 1e-20)
check("mass of 3Z_3^* is 2/9", Fr(1, 3)*Fr(2, 3), Fr(2, 9), 0)
check("7/12 = 1/4 + 1/3", Fr(1, 4) + Fr(1, 3), Fr(7, 12), 0)
check("product formula for 7/12", Fr(7, 12)*4*3*Fr(1, 7), 1, 0)
check("logs at the places of 7/12 add to zero", log(7/12) + log(4) + log(3) + log(1/7), 0, 1e-12)
check("5/18 = 1/2 - 2/9", Fr(1, 2) - Fr(2, 9), Fr(5, 18), 0)
check("{5/18}_2 + {5/18}_3 - 5/18", Fr(1, 2) + Fr(7, 9) - Fr(5, 18), 1, 0)
check("product formula for 5/18", Fr(5, 18)*2*9*Fr(1, 5), 1, 0)
for p_ in (2, 3, 5, 7):
    check(f"units transform Plancherel at p = {p_}", (1 - 1/p_)**2 + (p_ - 1)/p_**2, 1 - 1/p_, 1e-15)
    check_true(f"dx/|x| mass of every shell is 1-1/p at p = {p_}", all(abs(p_**v*p_**(-v)*(1 - 1/p_) - (1 - 1/p_)) < 1e-15 for v in range(-5, 6)))
for q in (2, 3, 5, 12):
    for A in ({0}, {0, 1}, {1, 3} & set(range(q))):
        A = {a % q for a in A}
        check_true(f"periodic set mod {q}: translates cover every integer |A| times", all(sum(1 for j in range(q) if (x - j) % q in A) == len(A) for x in range(-30, 30)))
dens = lambda N: sum(1 for k in range(12) for n in range(4**k, 2*4**k) if n <= N)/N
check("block set: density near 2/3 at N = 2*4^9 - 1", dens(2*4**9 - 1), 2/3, 1e-5)
check("block set: density near 1/3 at N = 4^10 - 1", dens(4**10 - 1), 1/3, 1e-5)
k = 30; sq = {n*n for n in range(100)}
check_true("squares: translates by 0..k-1 overlap only below k^2 + k", all(x < k*k + k for x in range(4*k*k) if sum(1 for i in range(k) if x - i in sq) > 1))
check("squares up to 10^4", sum(1 for n in range(1, 10001) if int(n**0.5)**2 == n), 100, 0)
s_ = sp.symbols("s"); xx = sp.symbols("x", positive=True)
check_true("residues of Gamma(s) x^-s at s = 0,-1,-2 are 1, -x, x^2/2",
           [sp.simplify(sp.residue(sp.gamma(s_)*xx**(-s_), s_, -n)) for n in range(3)] == [1, -xx, xx**2/2])
check("Mellin transform of e^-x at s = 2.5", quad(lambda x: exp(-x)*x**1.5, 0, np.inf)[0], gamma(2.5), 1e-9)
# round 2 additions
for k in (3, 5, 8):
    A = sum(4**j for j in range(k + 1))
    check(f"workshop density swing up to 2*4^{k}-1", A/(2*4**k - 1), 2/3, 0.01)
    check(f"workshop density swing up to 4^{k+1}-1", A/(4**(k + 1) - 1), 1/3, 0.01)
for k in range(2, 12):
    sq = {n*n for n in range(0, k + 2)}
    over = [x for x in range(0, (k + 1)**2) if sum(1 for i in range(k) if x - i in sq) > 1]
    check_true(f"squares mission: overlaps of S+i, i<{k}, lie below k^2+k", all(x < k*k + k for x in over))
check("squares up to 10000", sum(1 for n in range(1, 101) if n*n <= 10000), 100, 0)
finish()
