#!/usr/bin/env python3
"""Recompute the printed numbers of Chapter 9 (ch09-gue.tex, moments-zeta.tex)."""
import math
import numpy as np
from scipy import integrate
from common import check, check_true, finish

# form factor: transform of sinc^2 is the triangle
for a in [0.0, 0.3, 0.7, 0.99, 1.3]:
    val = 2 * integrate.quad(lambda u: (np.sinc(u)) ** 2 * math.cos(2 * math.pi * a * u), 0, 400, limit=4000)[0]
    check(f"hat K({a})", val, max(0, 1 - a), 3e-3)
check("int_0^1 alpha = 1/2", integrate.quad(lambda a: a, 0, 1)[0], 0.5, 1e-12)
# surmises: densities, means, small-gap constants, Monte Carlo
p1 = lambda s: math.pi / 2 * s * math.exp(-math.pi * s * s / 4)
p2 = lambda s: 32 / math.pi ** 2 * s * s * math.exp(-4 * s * s / math.pi)
for name, f in [("p1", p1), ("p2", p2)]:
    check(f"{name} mass", integrate.quad(f, 0, np.inf)[0], 1, 1e-10)
    check(f"{name} mean", integrate.quad(lambda s: s * f(s), 0, np.inf)[0], 1, 1e-10)
e = 1e-3
check("int_0^e p1 ~ pi/4 e^2", integrate.quad(p1, 0, e)[0] / e ** 2, math.pi / 4, 1e-5)
check("int_0^e p2 ~ 32/(3pi^2) e^3", integrate.quad(p2, 0, e)[0] / e ** 3, 32 / (3 * math.pi ** 2), 1e-5)
rng = np.random.default_rng(3); M = 400000
a, c = rng.standard_normal(M), rng.standard_normal(M)
b = rng.normal(0, math.sqrt(.5), M)
D = np.sqrt((a - c) ** 2 + 4 * b * b); S = D / D.mean()
check("GOE 2x2: P(S<0.5) vs surmise", (S < .5).mean(), integrate.quad(p1, 0, .5)[0], 3e-3)
u, v = rng.normal(0, math.sqrt(.5), M), rng.normal(0, math.sqrt(.5), M)
D = np.sqrt((a - c) ** 2 + 4 * (u * u + v * v)); S = D / D.mean()
check("GUE 2x2: P(S<0.5) vs surmise", (S < .5).mean(), integrate.quad(p2, 0, .5)[0], 3e-3)
check("E R (GOE) = sqrt(pi/2)", integrate.quad(lambda r: r * r * math.exp(-r * r / 2), 0, np.inf)[0], math.sqrt(math.pi / 2), 1e-10)
check("E R (GUE) = 2 sqrt(2/pi)", math.sqrt(2 / math.pi) * integrate.quad(lambda r: r ** 3 * math.exp(-r * r / 2), 0, np.inf)[0], 2 * math.sqrt(2 / math.pi), 1e-10)
# Barnes G and Keating-Snaith
def G(n):  # G(n) for integer n >= 1
    return math.prod(math.factorial(j) for j in range(n - 1))
for k, pr in [(1, 1), (2, 1 / 12), (3, 42 / math.factorial(9)), (4, 24024 / math.factorial(16))]:
    check(f"G(k+1)^2/G(2k+1), k={k}", G(k + 1) ** 2 / G(2 * k + 1), pr, 1e-15 * max(pr, 1e-30) + 1e-25)
check_true("hint G values 1,1,1,2,12,288,34560", [G(n) for n in range(1, 8)] == [1, 1, 1, 2, 12, 288, 34560])
check_true("9! = 42*8640", math.factorial(9) == 42 * 8640)
check("Ingham: 6/pi^2 * 1/12 = 1/(2 pi^2)", 6 / math.pi ** 2 / 12, 1 / (2 * math.pi ** 2), 1e-15)
def ks(N, k): return math.prod((N + l + i) / (l + i) for l in range(k) for i in range(1, k + 1))
for k in range(1, 5):
    check(f"prod (l+i) = G(2k+1)/G(k+1)^2, k={k}", math.prod(l + i for l in range(k) for i in range(1, k + 1)), G(2 * k + 1) / G(k + 1) ** 2, 0)
    check(f"KS product N=1 is binom(2k,k), k={k}", ks(1, k), math.comb(2 * k, k), 1e-9)
    check(f"KS product ~ G-ratio N^k^2, k={k}", ks(10 ** 7, k) / 10 ** (7 * k * k), G(k + 1) ** 2 / G(2 * k + 1), 1e-5 * G(k + 1) ** 2 / G(2 * k + 1) * k * k)
check("E|det(1-U)|^2 = N+1 (N=5)", ks(5, 1), 6, 1e-12)
# CUE Monte Carlo for k=2, N=3 (Haar via QR)
def haar(n):
    Z = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / math.sqrt(2)
    Q, R = np.linalg.qr(Z); d = np.diag(R); return Q * (d / abs(d))
vals = [abs(np.linalg.det(np.eye(3) - haar(3))) ** 4 for _ in range(60000)]
check("CUE N=3, E|det|^4 Monte Carlo", np.mean(vals), ks(3, 2), 0.03 * ks(3, 2))
# Riemann-von Mangoldt: unfolding constant and mean spacing
F = lambda g: g / (2 * math.pi) * math.log(g / (2 * math.pi * math.e)) + 7 / 8
try:
    import mpmath
    zs = [float(mpmath.zetazero(n).imag) for n in range(1, 301)]
    check("N(T) vs F at T=gamma_300", 300 - F(zs[-1]), 0, 2.0)
    sp = np.diff([F(g) for g in zs])
    check("unfolded mean spacing (first 300 zeros)", sp.mean(), 1, 0.02)
    check_true("no unfolded spacing below 0.05 (repulsion)", sp.min() > 0.05)
except ImportError:
    print("   mpmath missing: zero checks skipped")

# ---- numbers added in the rewrite (opening, examples, workshop, bridge) ----
import os
from scipy import special
Kf = lambda u: (math.sin(math.pi * u) / (math.pi * u)) ** 2
check("1-K(1/2)", 1 - Kf(.5), 0.595, 5e-4)
check("1-K(3/2)", 1 - Kf(1.5), 0.955, 5e-4)
check("1-K(1/4)", 1 - Kf(.25), 0.189, 5e-4)
check("pi^2/48", math.pi ** 2 / 48, 0.206, 5e-4)
check("1-K(0.1) ~ 0.033", math.pi ** 2 * 0.01 / 3, 0.033, 5e-4)
check("mean gap at gamma_1", 2 * math.pi / math.log(14.1347 / (2 * math.pi)), 7.75, 6e-3)
check("mean gap at gamma_10", 2 * math.pi / math.log(49.7738 / (2 * math.pi)), 3.04, 6e-3)
check("Poisson P(S<1/2)", 1 - math.exp(-.5), 0.393, 5e-4)
T = 1e6
check("spike at alpha=0.1, T=1e6", T ** -0.2 * math.log(T), 0.87, 5e-3)
check("spike area on [0,inf)", integrate.quad(lambda a: T ** (-2 * a) * math.log(T), 0, 5)[0], 0.5, 1e-6)
check("diag P(|a-c|<0.1)", special.erf(0.05), 0.056, 5e-4)
check("GOE P(D<0.1)", 1 - math.exp(-0.01 / 4), 0.0025, 5e-5)
check("GUE P(D<0.1)", integrate.quad(lambda r: math.sqrt(2 / math.pi) * r * r * math.exp(-r * r / 2), 0, 0.1 / math.sqrt(2))[0], 0.000094, 1e-6)
check("GOE P(S<0.1)", 1 - math.exp(-math.pi * 0.01 / 4), 0.0078, 1e-4)
cdf = lambda x: special.erf(2 * x / math.sqrt(math.pi)) - 4 * x / math.pi * math.exp(-4 * x * x / math.pi)
check("surmise cdf closed form at 1/2", cdf(.5), integrate.quad(p2, 0, .5)[0], 1e-12)
check("surmise P(S<1/2)", cdf(.5), 0.112, 5e-4)
check("erf(1/sqrt pi)", special.erf(1 / math.sqrt(math.pi)), 0.5751, 5e-5)
check("(2/pi)e^{-1/pi}", 2 / math.pi * math.exp(-1 / math.pi), 0.4631, 5e-5)
check("erf(4/sqrt pi)", special.erf(4 / math.sqrt(math.pi)), 0.99858, 5e-6)
check("(8/pi)e^{-16/pi}", 8 / math.pi * math.exp(-16 / math.pi), 0.01563, 5e-6)
check("surmise P(S>2)", 1 - cdf(2), 0.017, 1e-4)
check("p2(1)", p2(1), 0.908, 5e-4)
phi = 1 + 2 * math.cos(2 * math.pi / 5)
check("1+2cos72 = 1.618", phi, 1.618, 5e-4)
check("average |det(1-zR)|^2", 2 + 2 * phi ** 2, 7.24, 5e-3)
c = np.poly(np.linalg.eigvals(np.array([[math.cos(1.2566370614359172), -math.sin(1.2566370614359172), 0], [math.sin(1.2566370614359172), math.cos(1.2566370614359172), 0], [0, 0, 1]])))
check("det(1-zR) coefficients sum of squares", float(np.sum(abs(c) ** 2)), 2 + 2 * phi ** 2, 1e-9)
check_true("binom(8,4) = 70", math.comb(8, 4) == 70)
try:
    import mpmath
    z10 = [float(mpmath.zetazero(n).imag) for n in range(1, 11)]
    u10 = [F(g) for g in z10]
    sp10 = [round(b - a, 2) for a, b in zip(u10, u10[1:])]
    check_true("ten unfolded spacings", sp10 == [1.12, 0.82, 1.28, 0.65, 1.28, 0.97, 0.73, 1.48, 0.58])
    check_true("ten raw gaps", [round(b - a, 2) for a, b in zip(z10, z10[1:])] == [6.89, 3.99, 5.41, 2.51, 4.65, 3.33, 2.41, 4.68, 1.77])
    d = sorted(round(abs(a - b), 2) for i, a in enumerate(u10) for b in u10[i + 1:] if abs(a - b) <= 3)
    check_true("21 pair differences <= 3", len(d) == 21 and d[0] == 0.58 and d[-1] == 2.98)
    check("unfold gamma_1", F(z10[0]), 0.449, 5e-4)
    check("unfold gamma_10", F(z10[-1]), 9.35, 5e-3)
    zz = [float(mpmath.zetazero(n).imag) for n in range(1, 1001)]
    sp = np.diff([F(g) for g in zz])
    check_true("first 1000 zeros: 73 spacings < 1/2, 8 > 2", (sp < .5).sum() == 73 and (sp > 2).sum() == 8)
    check_true("first 100 zeros: 6 spacings < 1/2", (sp[:99] < .5).sum() == 6)
    check("mean spacing near gamma_1000", 2 * math.pi / math.log(zz[-1] / (2 * math.pi)), 1.16, 5e-3)
    ms = lambda s, a, b: float(mpmath.quad(lambda t: abs(mpmath.zeta(s + 1j * t)) ** 2, mpmath.linspace(a, b, 40))) / (b - a)
    check("mean |zeta(1+it)|^2 on [30,60]", ms(1, 30, 60), 1.425, 5e-4)
    check("mean |zeta(1+it)|^2 on [100,200]", ms(1, 100, 200), 1.6447, 5e-5)
    check("mean |zeta(2+it)|^2 on [30,60]", ms(2, 30, 60), 1.036, 5e-4)
    check("mean |zeta(1/2+it)|^2 on [0,100]", ms(0.5, 0, 100), 2.96, 5e-3)
    if os.environ.get("FULL"):
        zh = [float(mpmath.zetazero(n).imag) for n in range(100001, 101002)]
        sh = np.diff([F(g) for g in zh])
        check_true("zeros 100001..101001: 96 spacings < 1/2, 14 > 2", (sh < .5).sum() == 96 and (sh > 2).sum() == 14)
        check("mean spacing near 75000", 2 * math.pi / math.log(zh[0] / (2 * math.pi)), 0.67, 5e-3)
    else:
        print("   set FULL=1 to recompute the workshop counts near the 100000th zero (about 8 minutes)")
except ImportError:
    print("   mpmath missing: zero checks skipped")
# exercise ex:v15-09-3: r*r*r
import mpmath as _mp
def _tent(t): return max(0.0, 1 - abs(t))
for _a, _v in [(0, 0.75), (0.5, 0.5), (1, 0.125), (1.6, 0.0)]:
    _pts = sorted({_a - 0.5, _a + 0.5} | {c for c in (-1, 0, 1) if _a - 0.5 < c < _a + 0.5})
    check(f"(r*r*r)({_a})", float(_mp.quad(_tent, _pts)), _v, 1e-9)
finish()
