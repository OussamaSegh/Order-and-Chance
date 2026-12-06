#!/usr/bin/env python3
"""Volume 14, Chapter 14 (critical line): Hardy's identity, constants, zero counts."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import check, check_true, finish
from mpmath import mp, mpf, quad, zeta, gamma, pi, exp, cos, euler, nzeros, inf, jtheta, nsum
mp.dps = 25
def omega(u):
    return nsum(lambda n: exp(-pi * n * n * u), [1, inf])
def Xi(t):
    s = mpf(1) / 2 + 1j * t
    return (s * (s - 1) / 2 * pi ** (-s / 2) * gamma(s / 2) * zeta(s)).real
def rhs(x):
    return pi / 2 * (exp(-x / 2) - 2 * exp(x / 2) * omega(exp(2 * x)))
def lhs(x):
    f = lambda t: Xi(t) / (t * t + mpf(1) / 4) * cos(x * t)
    return quad(f, [0, 10, 20, 40, 80, 160])
check("Hardy identity RHS at 0", float(rhs(0)), 1.4350248428, 1e-10)
for x in (0, 0.5, 1):
    a, b = lhs(mpf(x)), rhs(mpf(x))
    check(f"Hardy identity at x={x}", float(a), float(b), 1e-15)
check("2 gamma - 1", float(2 * euler - 1), 0.1544, 1e-4)
check("N(5000)", int(nzeros(5000)), 4520, 0)
check_true("0.47 pi / 4 > 0.36", 0.47 * math.pi / 4 > 0.36)
# Montgomery's explicit formula, as an exact identity in the proof of lem:montexplicit, at x=10, t=100.
# The first 2000 zeros (computed with mpmath.zetazero, stored next to this script).
import numpy as np
from common import primes_upto
from mpmath import mpc
g = np.array([float(l) for l in open(pathlib.Path(__file__).parent / 'zeta_zeros_2000.txt')])
check("2000 zeros stored", len(g), 2000, 0)
check("zero 2000 (mpmath.zetazero)", float(__import__('mpmath').zetazero(2000).imag), g[-1], 1e-9)
x, t = 10.0, 100.0
G = np.concatenate([g, -g])
L = 2 * np.sum(np.exp(1j * G * math.log(x)) / (1 + (t - G) ** 2))
s1 = 0j; s2 = 0j; N = 10**7
for p in primes_upto(N):
    p = int(p); lp = math.log(p); q = p
    while q <= N:
        y = x / q
        if q <= x: s1 += lp * y ** complex(-0.5, t)
        else: s2 += lp * y ** complex(1.5, t)
        q *= p
s = mpc(0.5, t)
gw = lambda w: x ** (w - 0.5) / ((1 + w - s) * (1 + s - w))
w = mpc(-0.5, t)
exact = complex(2 * gw(1) - x ** complex(-1, t) * (zeta(w, derivative=1) / zeta(w)) - 2 * sum(gw(-2 * k) for k in range(1, 60))) - x**-0.5 * (s1 + s2)
main = -x**-0.5 * (s1 + s2) + x ** complex(-1, t) * math.log(abs(t) + 2)
for name, v in [("zero side", L), ("prime side, exact", exact)]:
    check(f"explicit formula {name} real", v.real, 0.8285, 6e-5)
    check(f"explicit formula {name} imag", v.imag, 1.3374, 6e-5)
check("difference to the lemma's main terms, real", (exact - main).real, 0.13, 0.005)
check("difference to the lemma's main terms, imag", (exact - main).imag, 0.17, 0.005)
# ---- Numbers added in the Volume-1-style rewrite ----
import mpmath
from mpmath import siegelz, siegeltheta, mpc as _mpc
mp.dps = 20
# Opening table: Z at integers and the ten zeros below 50.
Ztab = {14: -0.106, 15: 0.720, 21: 0.025, 22: -0.984, 25: -0.015, 26: 1.426, 30: 0.596, 31: -0.626,
        32: -0.867, 33: 0.091, 37: 1.154, 38: -0.752, 40: -1.309, 41: 0.120, 43: 0.534, 44: -1.399,
        48: -0.008, 49: 0.697, 50: -0.341, 20: 1.1478}
for tt, v in Ztab.items():
    check(f"Z({tt})", float(siegelz(tt)), v, 6e-4)
zs = [14.135, 21.022, 25.011, 30.425, 32.935, 37.586, 40.919, 43.327, 48.005, 49.774]
for k, z in enumerate(zs, 1):
    check(f"zero {k}", float(mpmath.zetazero(k).imag), z, 6e-4)
vals = [float(siegelz(x)) for x in range(0, 51)]
check("sign changes of Z at integers in [0,50]", sum(1 for a, b in zip(vals, vals[1:]) if a * b < 0), 10, 0)
check("N(50)", int(nzeros(50)), 10, 0)
# Example: Hardy's identity at x=0 via theta(1).
th1 = mpmath.jtheta(3, 0, exp(-pi))
check("theta(1) closed form", float(th1), float(pi ** 0.25 / gamma(0.75)), 1e-15)
check("theta(1)", float(th1), 1.0864348, 1e-7)
check("three terms of theta(1)", float(1 + 2 * exp(-pi) + 2 * exp(-4 * pi)), 1.0864348, 1e-7)
check("pi/2 (2 - theta(1))", float(pi / 2 * (2 - th1)), 1.4350248, 1e-7)
check("4 xi(1/2)", 4 * Xi(0), 1.9885, 1e-4)
# Example: theta at 0.1 and i+0.1.
d = mpf('0.1')
check("theta(0.1) = sqrt 10", float(mpmath.jtheta(3, 0, exp(-pi * d))), 3.1622777, 1e-7)
check("theta(10)-1", float(mpmath.jtheta(3, 0, exp(-10 * pi)) - 1) < 1e-13, True, 0)
alt = sum((-1) ** n * exp(-pi * n * n * d) for n in range(-40, 41))
check("theta(i+0.1)", float(alt), 0.0024552, 1e-7)
for n, v in [(1, 1.46081), (2, 0.56922), (3, 0.11833), (4, 0.01312), (5, 0.00078), (6, 0.00002)]:
    check(f"2e^(-0.1 pi {n}^2)", float(2 * exp(-pi * n * n * d)), v, 6e-6)
check("lemma formula at 0.1", float(2 * d ** -0.5 * exp(-pi / (4 * d))), 0.0024552, 1e-7)
d2 = mpf('0.05')
check("theta(i+0.05)", float(sum((-1) ** n * exp(-pi * n * n * d2) for n in range(-60, 61))), 1.3e-6, 5e-8)
check("theta(0.05)", float(mpmath.jtheta(3, 0, exp(-pi * d2))), 4.47, 5e-3)
# Example: zeta(1/2+10i) from 13 terms.
s = _mpc(0.5, 10)
ps = sum(mpf(n) ** (-s) for n in range(1, 14)); it = mpf(13) ** (1 - s) / (s - 1); zz = zeta(s)
for name, v, re_, im_ in [("partial sum", ps, 1.8491, 0.1048), ("integral term", it, -0.1933, -0.3038),
                          ("zeta(1/2+10i)", zz, 1.5449, -0.1153), ("sum+integral", ps + it, 1.6558, -0.1990)]:
    check(name + " re", float(v.real), re_, 6e-5); check(name + " im", float(v.imag), im_, 6e-5)
check("error of partial sum", float(abs(zz - ps)), 0.376, 6e-4)
check("error with integral", float(abs(zz - ps - it)), 0.139, 6e-4)
check("4/sqrt 13", 4 / math.sqrt(13), 1.109, 6e-4)
# Example: three terms.
c = [1 / (math.sqrt(2) * math.log(2)), 1 / (math.sqrt(3) * math.log(3)), 1 / (math.sqrt(6) * math.log(1.5))]
for v, w in zip(c, [1.020, 0.526, 1.007]):
    check("three-term coefficient", v, w, 6e-4)
check("three-term total", 2 * sum(c), 5.105, 6e-4)
T0 = 37.3
St = lambda u: abs(1 + 2 ** complex(-0.5, -u) + 3 ** complex(-0.5, -u)) ** 2
check("three-term mean square formula", float(quad(St, [0, T0])), 11 / 6 * T0 + 2 * sum(cc * math.sin(T0 * math.log(r)) for cc, r in zip(c, [2, 3, 1.5])), 1e-8)
# Hilbert's form: N=2, N=3, N=1000.
def hil(n):
    M = np.array([[0 if a == b else 1 / (a - b) for b in range(n)] for a in range(n)])
    return max(abs(np.linalg.eigvalsh(1j * M)))
check("Hilbert N=2", hil(2), 1.0, 1e-12); check("Hilbert N=3", hil(3), 1.5, 1e-12)
check("Hilbert N=1000", hil(1000), 3.13, 6e-3)
check_true("Hilbert N=2000 below pi", hil(2000) < math.pi)
# Example: Riemann-Siegel at t=20.
a = math.sqrt(20 / (2 * math.pi)); p = a - 1; q = p * p - p - 1 / 16
check("a", a, 1.7841, 1e-4); check("p^2-p-1/16", q, -0.2318, 1e-4)
check("theta(20)", float(siegeltheta(20)), 1.1869, 1e-4)
check("2cos theta(20)", 2 * math.cos(float(siegeltheta(20))), 0.7491, 1e-4)
check("cos 2pi q", math.cos(2 * math.pi * q), 0.1143, 1e-4); check("cos 2pi p", math.cos(2 * math.pi * p), 0.2128, 1e-4)
check("a^-1/2", a ** -0.5, 0.7487, 1e-4)
corr = a ** -0.5 * math.cos(2 * math.pi * q) / math.cos(2 * math.pi * p)
check("RS correction", corr, 0.4021, 1e-4); check("RS total", 2 * math.cos(float(siegeltheta(20))) + corr, 1.1512, 1e-4)
def rs(u):
    a = mpmath.sqrt(u / (2 * pi)); p = a - 1
    return 2 * mpmath.cos(siegeltheta(u)) + a ** -0.5 * mpmath.cos(2 * pi * (p * p - p - mpf(1) / 16)) / mpmath.cos(2 * pi * p)
check("RS root near 14", float(mpmath.findroot(rs, 14.1)), 14.1372, 1e-4)
for k, v in [(-1, 9.67), (0, 17.85), (1, 23.17)]:
    check(f"Gram point {k}", float(mpmath.grampoint(k)), v, 6e-3)
check("N(10^4)", int(nzeros(10 ** 4)), 10142, 0)
# Example: gaps of the first 2000 zeros.
u = g / (2 * math.pi) * np.log(g / (2 * math.pi * math.e)) + 7 / 8; sg = np.diff(u)
check("mean unfolded gap", sg.mean(), 1.0, 1e-3)
for v, w in zip(np.diff(u[:11]), [1.121, 0.823, 1.278, 0.646, 1.276, 0.972, 0.729, 1.476, 0.578, 1.069]):
    check("first gaps", v, w, 6e-4)
check("gaps < 1/2", int((sg < 0.5).sum()), 160, 0); check("gaps < 1/4", int((sg < 0.25).sum()), 16, 0)
check("gaps < 0.3", int((sg < 0.3).sum()), 28, 0)
check("Poisson 1-e^-1/2", 1 - math.exp(-0.5), 0.393, 6e-4)
check("Poisson count <1/2", 1999 * (1 - math.exp(-0.5)), 786, 0.6); check("Poisson count <1/4", 1999 * (1 - math.exp(-0.25)), 442, 0.6)
check("smallest gap", sg.min(), 0.089, 6e-4); j = int(np.argmin(sg))
check("smallest gap left", g[j], 1977.174, 6e-4); check("smallest gap right", g[j + 1], 1977.271, 6e-4)
# Figure of the two terms at T=e^4.
from scipy.optimize import brentq
check("crossing of alpha and 4e^-8alpha", brentq(lambda al: 4 * math.exp(-8 * al) - al, 0.01, 1), 0.32, 5e-3)
check("4e^-4", 4 * math.exp(-4), 0.07, 5e-3)
# Example and exercise on multiplicities.
check("double-zero bookkeeping", (8 * 1 + 2 * 4) / (8 + 2 * 2), 4 / 3, 1e-15)
for beta in (1, 2, 3, 7.5):
    I = 2 - 2 / (3 * beta) + (beta - 1) ** 2 / beta
    check(f"I/beta at beta={beta}", I / beta, 1 + 1 / (3 * beta * beta), 1e-12)
    num = float(quad(lambda al: 2 * (1 - al / beta) * min(al, 1), [0, 1, beta]))
    check(f"triangle integral beta={beta}", 1 + num, I, 1e-10)
check("beta=2 simple proportion", 1 - 1 / 12, 11 / 12, 1e-15)
for n, v in enumerate([2.9025, -0.7256, 0.1814, -0.0454]):
    check(f"limit n={n}", (-1) ** n * math.pi * math.cos(math.pi / 8) / 4 ** n, v, 6e-5)
# Workshop: counting with Backlund's test.
for T, val, mn, N_ in [(50, 9.42, None, 10), (52, 10.089, 1.04, 10), (28, 3.078, 1.36, 3)]:
    check(f"theta({T})/pi+1", float(siegeltheta(T) / pi + 1), val, 6e-3 if T == 50 else 6e-4)
    check(f"N({T})", int(nzeros(T)), N_, 0)
    if mn is not None:
        m = min(float(zeta(_mpc(sg_, T)).real) for sg_ in np.linspace(0.5, 2, 601))
        check_true(f"Re zeta(sigma+{T}i) >= {mn}", m >= mn)
check("theta(52)", float(siegeltheta(52)), 28.555, 6e-4); check("theta(28)", float(siegeltheta(28)), 6.5286, 6e-5)
check("Re zeta(1/2+50i)", float(zeta(_mpc(0.5, 50)).real), -0.082, 6e-4)
check("S(50)", 10 - float(siegeltheta(50) / pi + 1), 0.58, 6e-3)
for k, v in [(10, 49.77), (11, 52.97)]:
    check(f"zero {k}", float(mpmath.zetazero(k).imag), v, 6e-3)
check("N(200), Backlund 1914", int(nzeros(200)), 79, 0)
check("2 - pi^2/6", 2 - math.pi ** 2 / 6, 0.355, 6e-4)
# Exercise c14:ex:hilbertthree: characteristic polynomial of the 3x3 matrix.
A3 = np.array([[0, -1, -0.5], [1, 0, -1], [0.5, 1, 0]])
for c_, v in zip(np.poly(A3), [1.0, 0.0, 2.25, 0.0]):
    check("char poly N=3 coefficient", float(c_), v, 1e-12)
# Bridge: the gap after 436273009 and (log p)^2.
from sympy import nextprime
check("gap after 436273009", nextprime(436273009) - 436273009, 282, 0)
check("(log p)^2 at 436273009", math.log(436273009) ** 2, 396, 0.5)
# Lemma zetalengtht, last line (second review): 1+1/2+1/12+0.1 <= 1.7 and 1.7*2^sigma <= 4 for sigma <= 1
check_true("1+1/2+1/12+0.1 <= 1.7, 1.7*2 <= 4", 1 + 0.5 + 1 / 12 + 0.1 <= 1.7 and 1.7 * 2 <= 4)

# second review, part 2: Backlund test values in the workshop and its mission
import mpmath as _mp
_m52 = min(float(_mp.re(_mp.zeta(_mp.mpf(sg) + 52j))) for sg in [0.5 + 0.01 * k for k in range(151)])
_m28 = min(float(_mp.re(_mp.zeta(_mp.mpf(sg) + 28j))) for sg in [0.5 + 0.01 * k for k in range(151)])
check_true("Re zeta(sigma+52i) >= 1.04 on [1/2,2] (sampled)", _m52 >= 1.04)
check_true("Re zeta(sigma+28i) >= 1.36 on [1/2,2] (sampled)", _m28 >= 1.36)
# Proposition meansqpoly constants
check_true("k(u) <= u/20 on (0,1]", all(1 / u - 1 / (2 * math.sinh(u / 2)) <= u / 20 for u in [k / 1000 for k in range(1, 1001)]))
check_true("3 zeta(3)/(4 pi^2) <= 0.1", 3 * 1.2020569 / (4 * math.pi ** 2) <= 0.1)
check_true("4/log 2 <= 5.78 and 2(1/20+5.78) <= 12", 4 / math.log(2) <= 5.78 and 2 * (0.05 + 5.78) <= 12)
# Exercise meansqsigma: sigma = 1 excluded, |zeta(1+it)|^2 t^2 -> 1 as t -> 0
check("t^2 |zeta(1+it)|^2 at t=1e-4", float(abs(_mp.zeta(1 + 1e-4j)) ** 2 * 1e-8), 1.0, 1e-3)

finish()
