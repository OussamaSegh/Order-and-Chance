#!/usr/bin/env python3
"""Volume 7, Chapter 4: the variance identity of Bernstein's proof and the uniform bound of Exercise 4 (Bernstein)."""
from fractions import Fraction as F
from math import comb
from common import check, check_true, finish
for n in (1, 2, 5, 12):
    for x in (F(0), F(1, 3), F(1, 2), F(7, 9), F(1)):
        v = sum(comb(n, k) * x**k * (1 - x)**(n - k) * (F(k, n) - x)**2 for k in range(n + 1))
        check_true(f"variance identity n={n} x={x}", v == x * (1 - x) / n)
# x(1-x) <= 1/4, used in the bound
check_true("x(1-x) <= 1/4", all(F(i, 100) * (1 - F(i, 100)) <= F(1, 4) for i in range(101)))
# Bernstein polynomials of |x - 1/2| converge
f = lambda x: abs(x - 0.5)
def B(n, x): return sum(f(k / n) * comb(n, k) * x**k * (1 - x)**(n - k) for k in range(n + 1))
errs = [max(abs(B(n, i / 50) - f(i / 50)) for i in range(51)) for n in (10, 40, 160)]
check_true("Bernstein error decreases", errs[0] > errs[1] > errs[2] and errs[2] < 0.04)

# --- rewrite additions ---
import math
check_true("1/11 < 1/10 (opening cover)", F(1, 11) < F(1, 10))
def leb(cover, N=240000):
    best = 9.0
    for i in range(N + 1):
        x = i / N; m = 0.0
        for a, b in cover:
            if a < x < b:
                m = max(m, min(x - a if a >= 0 else 9, b - x if b <= 1 else 9))
        best = min(best, m)
    return best
check("Lebesgue number of U1,U2,U3", leb([(-1/8, 1/2), (1/3, 3/4), (2/3, 9/8)]), 1/24, 1e-5)
check("Lebesgue number, exercise", leb([(-1/4, 1/2), (1/3, 5/4)]), 1/12, 1e-5)
check("x^2: y^2-x^2 at x=n,y=n+1/n minus 2", float((F(7) + F(1, 7))**2 - 49 - 2), 1/49, 1e-12)
check("MVT c for x^3 on [0,2]", 2 / math.sqrt(3), 1.1547, 5e-5)
check("delta needed by x^10", 1 - 2**(-1/10), 0.0670, 5e-5)
check("delta needed by x^100", 1 - 2**(-1/100), 0.00691, 5e-6)
p = F(0); vals = []
for n in range(4):
    p = p + (1 - p * p) / 2; vals.append(p)
check_true("p_n(1) = 1/2, 7/8, 127/128, 32767/32768", vals == [F(1, 2), F(7, 8), F(127, 128), F(32767, 32768)])
t = F(1, 10); p = F(0); errs = []
for n in range(4):
    p = p + (t * t - p * p) / 2; errs.append(float(t - p))
check_true("errors at t=1/10 about .095 .090 .085 .080", all(abs(e - v) < 6e-4 for e, v in zip(errs, (0.095, 0.090, 0.085, 0.080))))
ts = [i / 20000 for i in range(20001)]; p = [0.0] * len(ts)
for n in range(1, 4):
    p = [q + 0.5 * (x * x - q * q) for q, x in zip(p, ts)]
check("worst error after 3 steps", max(x - q for x, q in zip(ts, p)), 0.176, 5e-4)
check("2/(3e)", 2 / (3 * math.e), 0.245, 5e-4)
check("e^-1/2", math.exp(-0.5), 0.607, 5e-4)
check("2/e", 2 / math.e, 0.736, 5e-4)
check("Cantor balls at scale 1/8", 2**3, 8, 0)
for n, v in ((1, 0.25), (10, 0.350), (100, 0.366)):
    check(f"max g_{n}", (n / (n + 1))**(n + 1), v, 5e-4)
check_true("max g_n increases to 1/e", all((n/(n+1))**(n+1) < ((n+1)/(n+2))**(n+2) < 1/math.e for n in range(1, 500)))
check_true("max f_n <= 1/(n+1)", all((n/(n+1))**n/(n+1) <= 1/(n+1) for n in range(1, 200)))
check("44 mod 2pi", 44 - 14 * math.pi, 0.0177, 5e-5)
# Lebesgue number 1/24: the three ranges written out in the text
d = F(1, 24)
check_true("x<=5/12: x+1/24 <= 11/24 < 1/2", F(5,12) + d == F(11,24) and F(11,24) < F(1,2))
check_true("5/12<=x<=17/24: in U_2", F(5,12) - d == F(9,24) and F(9,24) > F(1,3) and F(17,24) + d == F(3,4))
check_true("x>=17/24: in U_3", F(17,24) - d == F(2,3))
finish()
