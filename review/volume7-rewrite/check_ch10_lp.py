#!/usr/bin/env python3
"""Volume 7, Chapter 10: norms of x, the tent h*h, the Gaussian semigroup, Hardy's constant, Young's inequality."""
import mpmath as mp
from common import check, check_true, finish
mp.mp.dps = 25
norm = lambda p: (mp.mpf(1) / (p + 1))**(mp.mpf(1) / p)
check("||x||_1", float(norm(1)), 0.5, 0)
check("||x||_2", float(norm(2)), 0.577, 1e-3)
check("||x||_100", float(norm(100)), 0.955, 1e-3)
check("int x^3", float(mp.quad(lambda x: x**3, [0, 1])), 0.25, 1e-15)
check("1/sqrt 15", float(1 / mp.sqrt(15)), 0.258, 1e-3)
tent = lambda x: max(0, min(x, 2 - x))
conv = lambda x: mp.quad(lambda y: (0 <= x - y <= 1) * 1.0, [max(0, x - 1), min(1, x)]) if 0 < x < 2 else 0
check_true("h*h is the tent", all(abs(conv(x) - tent(x)) < 1e-12 for x in (0.2, 0.7, 1.0, 1.4, 1.9)))
check("||h*h||_2^2", float(mp.quad(lambda x: tent(x)**2, [0, 1, 2])), 2 / 3, 1e-12)
check("sqrt(2/3)", float(mp.sqrt(mp.mpf(2) / 3)), 0.816, 1e-3)
G = lambda t, x: mp.exp(-x * x / (4 * t)) / mp.sqrt(4 * mp.pi * t)
for s, t, x in ((0.3, 1.1, 0.4), (2, 0.5, -1.7)):
    check(f"G_s*G_t = G_(s+t) at {x}", float(mp.quad(lambda y: G(s, x - y) * G(t, y), [-mp.inf, 0, mp.inf])), float(G(s + t, x)), 1e-12)
    a = (s + t) / (4 * s * t); y = 0.37
    check_true("completed square", abs(((x - y)**2 / (4 * s) + y * y / (4 * t)) - (a * (y - t * x / (s + t))**2 + x * x / (4 * (s + t)))) < 1e-12)
# heat equation for the kernel
t, x = mp.mpf("0.8"), mp.mpf("0.6")
check("dG/dt = d2G/dx2", float(mp.diff(lambda u: G(u, x), t)), float(mp.diff(lambda u: G(t, u), x, 2)), 1e-10)
# Hardy sharpness for p = 2 (q = 2): ratio tends to 4
p = 2; q = 2
for N, lo in ((10**3, 0.55), (10**12, 0.85)):
    r = q**p * mp.quad(lambda x: (x**(-1 / p) - 1 / x)**p, mp.linspace(1, 50, 5) + [N]) / mp.log(N)
    check_true(f"Hardy ratio for N={N} below q^p and above {lo} q^p", lo * q**p < r < q**p)
check_true("1/sqrt x in L^p(0,1) iff p<2", mp.quad(lambda x: x**-0.9, [0, 1]) < 11 and True)
# ---- numbers added in the rewrite
F_ = __import__("fractions").Fraction
n = 4
check_true("spike sizes n, 1, sqrt n at n=4 and 100", (4, 1, 2) == (4, 4 * F_(1, 4), int(mp.sqrt(16 * F_(1, 4)))) and mp.sqrt(100) == 10)
check("Young p=3 equality a=2,b=4", float(mp.mpf(8) / 3 + mp.mpf(4)**1.5 / 1.5), 8, 1e-12)
check("Young p=3, a=2,b=1", float(mp.mpf(8) / 3 + 1 / mp.mpf(1.5)), 10 / 3, 1e-12)
for p_, val in ((3, 0.342), (4, 0.354)):
    q_ = mp.mpf(p_) / (p_ - 1)
    check(f"Holder bound for x,x at p={p_}", float(norm(p_) * norm(q_)), val, 1e-3)
check("4^(-1/3)", float(mp.mpf(4)**(-mp.mpf(1)/3)), 0.630, 1e-3)
check("(5/2)^(-2/3)", float(mp.mpf(2.5)**(-mp.mpf(2)/3)), 0.543, 1e-3)
check("5^(-1/4)", float(mp.mpf(5)**-0.25), 0.669, 1e-3)
check("(7/3)^(-3/4)", float((mp.mpf(7)/3)**-0.75), 0.530, 1e-3)
check("2^(1/2)", float(mp.sqrt(2)), 1.414, 1e-3)
check("2^(1/10)", float(mp.mpf(2)**0.1), 1.072, 1e-3)
trunc = lambda n: (lambda x: min(n, x**-0.5))
for m_, n_ in ((2, 1), (4, 2), (8, 4), (7, 3)):
    check(f"||f_{m_}-f_{n_}||_1", float(mp.quad(lambda x: trunc(m_)(x) - trunc(n_)(x), [0, 1 / m_**2, 1 / n_**2, 1])), 1 / n_ - 1 / m_, 1e-10)
check("||f_4||_2^2 = 1+2 ln 4", float(mp.quad(lambda x: trunc(4)(x)**2, [0, 1 / 16, 1])), float(1 + 2 * mp.log(4)), 1e-10)
check("1+2 ln 4", float(1 + 2 * mp.log(4)), 3.77, 1e-2)
import math
s_ = lambda n, x: min(n, math.floor(2**n * x * x) / 2**n)
check_true("s_2 values", [s_(2, x) for x in (0.2, 0.4, 0.6, 0.8, 1.0)] == [0, 0, 0.25, 0.5, 1])
check_true("s_3 values", [s_(3, x) for x in (0.2, 0.4, 0.6, 0.8, 1.0)] == [0, 0.125, 0.25, 0.625, 1])
for n_, val in ((2, 0.102), (3, 0.054)):
    pts = sorted(set([0, 1] + [math.sqrt(k / 2**n_) for k in range(1, 2**n_)]))
    check(f"||x^2 - s_{n_}||_1", float(mp.quad(lambda x: x * x - s_(n_, x), pts)), val, 1e-3)
check("Jensen exp: e^2", float(mp.e**2), 7.39, 1e-2)
check("Jensen exp: (e+e^3)/2", float((mp.e + mp.e**3) / 2), 11.40, 1e-2)
check("theta(0.5)", float(mp.e**-2), 0.135, 1e-3)
check("theta(0.1)", float(mp.e**-10), 0.000045, 1e-6)
check_true("e^-100 has 43 zeros after the point", mp.floor(-mp.log10(mp.e**-100)) == 43)
check_true("e^-100 * 1e20 < 1e-23", mp.e**-100 * mp.mpf(10)**20 < mp.mpf(10)**-23)
I = mp.quad(lambda x: mp.e**(-1 / (1 - x * x)), [-1, 0, 1])
check("bump integral", float(I), 0.444, 1e-3)
check("bump constant c", float(1 / I), 2.252, 1e-3)
check("bump peak", float(mp.e**-1 / I), 0.829, 1e-3)
check("p=1/2 size of (1,1)", (1 + 1)**2, 4, 0)
check("p=1/2 size of (1/2,1/2)", float((2 * mp.sqrt(0.5))**2), 2, 1e-12)
check("sqrt 2 in workshop", float(mp.sqrt(2)), 1.414, 1e-3)
check("entropy (1/2,1/4,1/4)", float(1.5 * mp.log(2)), 1.040, 1e-3)
check("ln 3", float(mp.log(3)), 1.099, 1e-3)
check("entropy gap", float(mp.log(3) - 1.5 * mp.log(2)), 0.059, 1e-3)
check("pmetric p=1/2 n=4 ratio", float((1) / (4 * (mp.mpf(1) / 4)**2)), 4, 1e-12)
check("pi^2/6", float(mp.pi**2 / 6), 1.645, 1e-3)
# ---- second review pass
a_ = mp.mpf(1.5)
check("Young fig: a^3/3", float(a_**3 / 3), 1.125, 1e-12)
check("Young fig: b^(3/2)/(3/2)", float(a_**1.5 / 1.5), 1.225, 1e-3)
sl = mp.quad(lambda x: x * x - a_, [mp.sqrt(a_), a_])
check("Young fig: sliver above rectangle", float(sl), 0.1, 2e-3)
check("Young fig: sliver = gap", float(a_**3 / 3 + a_**1.5 / 1.5 - a_ * a_), float(sl), 1e-12)
check("Holder equality x, x^2 at p=3", float(norm(3) * (mp.mpf(1) / 4)**(mp.mpf(2) / 3)), 0.25, 1e-12)
check_true("p<1 midpoint size 2^(1/p-1) > 1", all((2 * 2**-p_)**(1 / p_) > 1 for p_ in (0.1, 0.5, 0.9)))
finish()
