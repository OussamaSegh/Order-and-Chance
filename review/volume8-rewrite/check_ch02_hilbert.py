#!/usr/bin/env python3
"""Volume 8, Chapter 2 (also the worked examples, workshop and new exercises): Legendre norms, the best quadratic fit of |x| (ex:legendrefit), the Beta integral of the
Legendre proof, van der Corput's inequality on random data, Szego's kernel bound, kernel ridge regression."""
from fractions import Fraction as F
from math import factorial, sqrt, pi
import cmath, random
import numpy as np
from common import check, check_true, finish
# polynomials as coefficient lists with Fraction entries
def mul(a, b):
    c = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): c[i + j] += x * y
    return c
def der(a): return [i * a[i] for i in range(1, len(a))] or [F(0)]
def integ(a, lo=-1, hi=1): return sum(c * (F(hi) ** (i + 1) - F(lo) ** (i + 1)) / (i + 1) for i, c in enumerate(a))
def legendre(n):
    u = [F(1)]
    for _ in range(n): u = mul(u, [F(-1), F(0), F(1)])
    for _ in range(n): u = der(u)
    return [c / (2 ** n * factorial(n)) for c in u]
P = [legendre(n) for n in range(7)]
check_true("P_2 = (3x^2-1)/2", P[2] == [F(-1, 2), 0, F(3, 2)])
check_true("P_3 = (5x^3-3x)/2", P[3] == [0, F(-3, 2), 0, F(5, 2)])
for n in range(7):
    check_true(f"int P_{n}^2 = 2/(2n+1)", integ(mul(P[n], P[n])) == F(2, 2 * n + 1))
    for m in range(n): check_true(f"P_{n} orthogonal to P_{m}", integ(mul(P[n], P[m])) == 0)
    # Beta integral: int (1-x^2)^n = 2^(2n+1) (n!)^2 / (2n+1)!
    u = [F(1)]
    for _ in range(n): u = mul(u, [F(1), F(0), F(-1)])
    check_true(f"Beta integral n={n}", integ(u) == F(2 ** (2 * n + 1) * factorial(n) ** 2, factorial(2 * n + 1)))
# ex:legendrefit: c_n = (2n+1)/2 * 2 * int_0^1 x P_n (even n)
c0 = F(1, 2) * 2 * integ(mul([0, 1], P[0]), 0, 1)
c2 = F(5, 2) * 2 * integ(mul([0, 1], P[2]), 0, 1)
check_true("c_0 = 1/2, c_2 = 5/8", (c0, c2) == (F(1, 2), F(5, 8)))
p = [c0 * a + c2 * b for a, b in zip(P[0] + [0, 0], P[2])]
check_true("p = 3/16 + 15/16 x^2", p == [F(3, 16), 0, F(15, 16)])
err = 2 * integ(mul([-p[0], 1, -p[2]], [-p[0], 1, -p[2]]), 0, 1)
check_true("minimum = 1/96", err == F(1, 96))
# van der Corput (a) on random complex data
random.seed(1)
for N, H in ((30, 1), (30, 7), (50, 50)):
    u = [complex(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(N)]
    g = lambda r: sum(u[m + r] * u[m].conjugate() for m in range(N) if 0 <= m + r < N)
    rhs = (N + H - 1) / H ** 2 * sum((H - abs(r)) * g(r) for r in range(-H + 1, H)).real
    check_true(f"van der Corput N={N} H={H}", abs(sum(u)) ** 2 <= rhs + 1e-9)
# n^2 sqrt(2) mod 1: Weyl sums are small
for k in (1, 2, 3):
    s = abs(sum(cmath.exp(2j * pi * k * n * n * sqrt(2)) for n in range(1, 20001))) / 20000
    check_true(f"Weyl sum of n^2 sqrt2, k={k}, is small ({s:.4f})", s < 0.02)
# Szego kernel: |f(w)| <= ||f|| (1-|w|^2)^(-1/2), equality for f = k_w
w = 0.3 + 0.4j
a = [w.conjugate() ** n for n in range(400)]
norm = sqrt(sum(abs(x) ** 2 for x in a)); val = abs(sum(x * w ** n for n, x in enumerate(a)))
check("Szego: f=k_w attains the bound", val, norm * (1 - abs(w) ** 2) ** -0.5, 1e-9)
# representer theorem: a = (G + lambda I)^{-1} y minimises J on the span
rng = np.random.default_rng(0)
x = rng.normal(size=6); y = rng.normal(size=6); lam = 0.3
G = np.exp(-(x[:, None] - x[None, :]) ** 2 / 2)
J = lambda a: np.sum((G @ a - y) ** 2) + lam * a @ G @ a
a0 = np.linalg.solve(G + lam * np.eye(6), y)
check_true("Gaussian Gram matrix is positive semi-definite", np.linalg.eigvalsh(G).min() > -1e-12)
check_true("kernel ridge solution minimises J", all(J(a0) <= J(a0 + 0.1 * rng.normal(size=6)) for _ in range(200)))

# --- numbers introduced in the rewrite ---
import sympy as sp
t, x = sp.symbols('t x', real=True)
check("angle between 1 and x on [0,1]: cos", (1 / 2) / (1 / sqrt(3)), sqrt(3) / 2, 1e-15)
check_true("best constant for |x| is 1/2, error 1/6, 2/3 = 1/2 + 1/6",
           (integ([0, 1], 0, 1) * 2 / 2, 2 * integ(mul([-F(1, 2), 1], [-F(1, 2), 1]), 0, 1)) == (F(1, 2), F(1, 6)) and F(2, 3) == F(1, 2) + F(1, 6))
check_true("box: (2,-1) -> (1,0), angle form c1-1-c2 <= 0 on a grid",
           all((c1 - 1) - c2 <= 0 for c1 in np.linspace(0, 1, 11) for c2 in np.linspace(0, 1, 11)))
check("||(2^-n)||_2^2 = 1/3", sum(4.0**-n for n in range(1, 60)), 1 / 3, 1e-15)
g2 = [F(-1, 3), 0, F(1)]
check_true("Gram-Schmidt: x^2-1/3 is orthogonal to 1 and x, norm^2 8/45",
           integ(g2) == 0 and integ(mul(g2, [0, 1])) == 0 and integ(mul(g2, g2)) == F(8, 45))
n = sp.symbols('n', integer=True, positive=True)
check_true("sawtooth: coefficient i(-1)^n/n", sp.simplify(sp.integrate(t * sp.exp(-sp.I * n * t), (t, -sp.pi, sp.pi)) / (2 * sp.pi) - sp.I * (-1)**n / n) == 0)
for N, v in ((1, 1.290), (3, 0.568), (10, 0.190)):
    check(f"sawtooth mean-square error N={N}", pi**2 / 3 - 2 * sum(1 / k**2 for k in range(1, N + 1)), v, 6e-4)
check("1/sin(1/2)", 1 / np.sin(0.5), 2.09, 5e-3)
for N, v in ((10, 0.200), (40, 0.048)):
    check(f"|average of rotation|, N={N}", abs(sum(np.exp(1j * k) for k in range(N))) / N, v, 6e-4)
a_, b_ = 3.0, 1.0
for N in (5, 7):
    xs = [(a_, b_) if k % 2 == 0 else (b_, a_) for k in range(N)]
    avg = np.mean(xs, axis=0)
    check_true(f"swap average, N={N}", np.allclose(avg, [(a_ + b_) / 2 + (a_ - b_) / (2 * N), (a_ + b_) / 2 - (a_ - b_) / (2 * N)]))
g = [F(2, 3), F(1, 2), F(0)]
check_true("RN on three points: h = g/(1-g) = (2,1,0)", [q / (1 - q) for q in g] == [2, 1, 0])
check_true("workshop: (1,2,2) solves x+2y+2z=9 with length 3", 1 + 4 + 4 == 9 and sqrt(1 + 4 + 4) == 3 and sqrt(18) > 4.24)
check("energy of sin(pi t)", float(sp.integrate((sp.pi * sp.cos(sp.pi * t))**2, (t, 0, 1))), pi**2 / 2, 1e-12)
check("pi^2/2", pi**2 / 2, 4.93, 5e-3)
Gm = np.array([[1 / 3, 1 / 3], [1 / 3, 2 / 3]]); ab = np.linalg.solve(Gm, [1, 1])
check_true("mission: alpha=3, beta=0, energy 3", np.allclose(ab, [3, 0]) and abs(ab @ Gm @ ab - 3) < 1e-12)
c2t = sp.simplify(sp.integrate(t**2 * sp.cos(n * t), (t, -sp.pi, sp.pi)) / (2 * sp.pi))
check_true("t^2 coefficients 2(-1)^n/n^2", sp.simplify(c2t - 2 * (-1)**n / n**2) == 0)
check("zeta(4) via Parseval", (pi**4 / 5 - pi**4 / 9) / 8, pi**4 / 90, 1e-12)
check("pi^4/90", pi**4 / 90, 1.0823, 5e-5); check("1+1/16+1/81", 1 + 1 / 16 + 1 / 81, 1.0748, 5e-5)
xx, yy, aa, bb = 0.3, 0.8, 1.7, -0.4
G2 = np.array([[xx, xx], [xx, yy]]); v = np.array([aa, bb])
check("two-point energy formula", v @ np.linalg.solve(G2, v), aa**2 / xx + (bb - aa)**2 / (yy - xx), 1e-12)
# round 2: workshop even-sharing attempt (9/5,9/5,9/5)
from math import sqrt as _sq
check("even sharing length 9 sqrt3/5", _sq(3) * 9 / 5, 3.12, 5e-3)
check_true("even sharing beats (3,3,0) but loses to (1,2,2)", 3 < _sq(3) * 9 / 5 < _sq(18))
finish()
