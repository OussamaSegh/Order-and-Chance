#!/usr/bin/env python3
"""Recompute the printed numbers of Chapter 11 (ch11-values.tex, ra-bohrjessen.tex, ra-selberg.tex)."""
import math, numpy as np, mpmath
from common import check, check_true, finish, primes_upto
from rs_zeta import Z
g = 0.5772156649015329
check("zeta(0.7) = -2.78", float(mpmath.zeta(0.7)), -2.78, 5e-3)
ps = primes_upto(10 ** 7)
var = 0.5 * sum(sum(1 / (k * k * p ** (1.4 * k)) for k in range(1, 30)) for p in ps[:2000]) + 0.5 * sum(p ** -1.4 for p in ps[2000:])
check("exact Bohr-Jessen variance at 0.7", var, 0.529, 2e-3)
# sample at 1e5 vs random Euler product (smaller samples)
rng = np.random.default_rng(4)
t = rng.uniform(1e5, 2e5, 2000)
vals = np.array([float(mpmath.log(abs(mpmath.zeta(mpmath.mpc(0.7, x))))) for x in t])
check("sample variance of log|zeta(0.7+it)| near 0.53", vals.var(), 0.53, 0.05)
P5 = np.array(primes_upto(10 ** 5), float)
X = rng.uniform(0, 2 * np.pi, (4000, len(P5)))
modl = -np.sum(np.log(np.abs(1 - np.exp(1j * X) * P5 ** -0.7)), axis=1)
check("random Euler product variance near 0.53", modl.var(), 0.53, 0.04)
# Selberg variances
check("1/2 loglog 1e6", 0.5 * math.log(math.log(1e6)), 1.31, 5e-3)
check("1/2 loglog 1e10", 0.5 * math.log(math.log(1e10)), 1.57, 5e-3)
check("RMT variance at 1.5e6", 0.5 * (math.log(math.log(1.5e6 / (2 * math.pi))) + g + 1), 2.05, 5e-3)
check("RMT variance at 1.5e10", 0.5 * (math.log(math.log(1.5e10 / (2 * math.pi))) + g + 1), 2.32, 5e-3)
t = rng.uniform(1e6, 2e6, 200000); z = np.log(np.abs(Z(t)))
check("sample variance at 1e6 about 2.0", z.var(), 2.0, 0.06)
t = rng.uniform(1e10, 2e10, 8000); z = np.log(np.abs(Z(t)))
check("sample variance at 1e10 about 2.2 (8000 points)", z.var(), 2.2, 0.12)
check("sample mean at 1e10 near 0", z.mean(), 0.0, 0.05)
# window figure
tt = np.linspace(1e6, 1e6 + 12, 120001); zz = Z(tt)
check("zeros in [1e6, 1e6+12]", int(np.sum(np.sign(zz[1:]) != np.sign(zz[:-1]))), 22, 0)
s0 = 0.5 + 1 / math.log(1e6)
check("sigma_0 = 0.572", s0, 0.572, 5e-4)
def P(tv, N):
    ns, w = [], []
    for p in primes_upto(N):
        q = p
        while q <= N: ns.append(q); w.append(math.log(p) / (q ** s0 * math.log(q))); q *= p
    ln, w = np.log(np.array(ns, float)), np.array(w)
    return np.array([np.sum(w * np.cos(x * ln)) for x in tv])
pts = rng.uniform(1e6, 2e6, 1500)
off = np.array([float(mpmath.log(abs(mpmath.zeta(mpmath.mpc(s0, x))))) for x in pts])
check("corr(charcoal, rust n<=1e3)", np.corrcoef(off, P(pts, 10 ** 3))[0, 1], 0.95, 0.01)
check("corr(charcoal, rust n<=1e5)", np.corrcoef(off, P(pts, 10 ** 5))[0, 1], 0.98, 0.01)
check("corr(grey, charcoal) about 0.9", np.corrcoef(np.log(np.abs(Z(pts))), off)[0, 1], 0.9, 0.03)
w = np.linspace(1e6, 1e6 + 12, 600)
offw = np.array([float(mpmath.log(abs(mpmath.zeta(mpmath.mpc(s0, x))))) for x in w])
check("rms difference on the window", np.sqrt(np.mean((offw - P(w, 10 ** 3)) ** 2)), 0.28, 0.01)
# ex:half
for k in range(2, 21, 2):
    check(f"ex:half k={k}", 2 ** -k * math.comb(k, k // 2) * math.factorial(k // 2), 2 ** (-k / 2) * math.prod(range(k - 1, 0, -2)), 1e-12)
# ex:jointbj: L(2 sigma, chi_4) < 1
for sg in [0.55, 0.7, 0.9]:
    Lv = float(mpmath.nsum(lambda n: (-1) ** n / (2 * n + 1) ** (2 * sg), [0, mpmath.inf]))
    check_true(f"L(2sigma,chi_4) < 1 - 3^-2s + 5^-2s < 1, sigma={sg}", Lv < 1 - 3 ** (-2 * sg) + 5 ** (-2 * sg) < 1)
# ---- numbers added in the Volume 1 style rewrite ----
from scipy.stats import norm
# opening table
for tv, a2, lh in [(1e6, 1.004, 1.03), (1.2e6, 0.783, 0.26), (1.4e6, 1.201, 0.94), (1.6e6, 0.822, 0.95), (1.8e6, 1.383, -1.00)]:
    check(f"|zeta(2+i{tv:g})|", float(abs(mpmath.zeta(mpmath.mpc(2, tv)))), a2, 5e-4)
    check(f"log|zeta(1/2+i{tv:g})|", float(mpmath.log(abs(mpmath.zeta(mpmath.mpc(0.5, tv))))), lh, 5e-3)
check("|zeta(1/2+i1e6)| = 2.81", math.exp(1.0318), 2.81, 5e-3)
check("|zeta(1/2+i1.8e6)| = 0.37", math.exp(-1.0033), 0.37, 5e-3)
check("pi^2/15", math.pi ** 2 / 15, 0.658, 5e-4); check("pi^2/6", math.pi ** 2 / 6, 1.645, 5e-4)
# figure twolines
z = np.log(np.abs(Z(1e6 + 50 * np.arange(2000))))
check("twolines variance", z.var(), 1.97, 5e-3); check("twolines below -5", int((z < -5).sum()), 7, 0); check("twolines min", z.min(), -7.8, 0.05)
# four primes at sigma = 2
def e4(X):
    r = 1
    for p, x in zip([2, 3, 5, 7], X): r *= 1 / (1 - x * p ** -2)
    return r
check("all X_p = 1", e4([1] * 4), 1.5951, 5e-5); check("all X_p = -1", e4([-1] * 4), 0.6785, 5e-5)
v = e4([1j, -1, 1, -1j]); check("die Re", v.real, 0.8865, 5e-5); check("die Im", v.imag, 0.2025, 5e-5); check("die modulus", abs(v), 0.909, 5e-4)
v = e4([p ** -10j for p in [2, 3, 5, 7]]); check("t=10 Re", v.real, 1.1915, 5e-5); check("t=10 Im", v.imag, -0.0873, 5e-5)
zz = complex(mpmath.zeta(mpmath.mpc(2, 10))); check("zeta(2+10i) Re", zz.real, 1.1980, 5e-5); check("zeta(2+10i) Im", zz.imag, -0.0792, 5e-5)
for p, a in zip([2, 3, 5, 7], [-0.648, 1.580, 2.755, -0.610]): check(f"angle of {p}^(-10i)", float(np.angle(p ** -10j)), a, 5e-4)
check("sum_p p^-2", float(mpmath.primezeta(2)), 0.452, 5e-4)
# one phase
L2 = math.log(2); v = (np.exp(-200j * L2) - np.exp(-100j * L2)) / (-100j * L2)
check("E_100 2^-it Re", v.real, 0.0027, 5e-5); check("E_100 2^-it Im", v.imag, -0.0008, 5e-5); check("modulus", abs(v), 0.0029, 5e-5); check("bound 2/(100 log 2)", 2 / (100 * L2), 0.029, 5e-4)
# mollifier example y=3
z14 = float(mpmath.zeta(1.4))
check("sum over (n,6)=1, n>1 of n^-1.4", z14 * (1 - 2 ** -1.4) * (1 - 3 ** -1.4) - 1, 0.514, 5e-4)
check("5^-1.4", 5 ** -1.4, 0.105, 5e-4); check("7^-1.4", 7 ** -1.4, 0.066, 5e-4); check("sum_{n>3} n^-1.4", z14 - 1 - 2 ** -1.4 - 3 ** -1.4, 1.512, 5e-4)
# circles and walk
for p, r in zip([2, 3, 5, 7], [0.616, 0.463, 0.324, 0.256]): check(f"radius {p}^-0.7", p ** -0.7, r, 5e-4)
pw = np.array(primes_upto(3000), float); check("primes below 3000", len(pw), 430, 0)
Xw = np.exp(2j * np.pi * np.random.default_rng(7).random(len(pw)))
check("walk first step (seed 7)", abs(np.log(1 - Xw[0] * 2 ** -0.7)), 0.50, 5e-3)
# Bohr--Jessen variances v(sigma)
def vs(sg):
    head = ps[:5000]
    return 0.5 * sum(sum(1 / (k * k * p ** (2 * k * sg)) for k in range(1, 40)) for p in head) + 0.5 * (float(mpmath.primezeta(2 * sg)) - sum(p ** (-2 * sg) for p in head))
for sg, val in [(0.7, 0.530), (0.6, 0.805), (0.55, 1.110), (0.51, 1.878)]: check(f"v({sg})", vs(sg), val, 5e-4)
# Selberg threshold at a = 1
V6 = 0.5 * math.log(math.log(1e6))
check("Phi(1)", norm.cdf(1), 0.841, 5e-4); check("sqrt V at 1e6", math.sqrt(V6), 1.146, 5e-4); check("e^1.146", math.exp(math.sqrt(V6)), 3.15, 5e-3)
rng1 = np.random.default_rng(1); t1 = rng1.uniform(1e6, 2e6, 200000); a1 = np.abs(Z(t1))
check("sample P(log|zeta| <= sqrt V)", (np.log(a1) <= math.sqrt(V6)).mean(), 0.80, 5e-3)
# cost of one zero
fz = lambda u: 0.5 * math.log(1 + 0.01 / u ** 2)
for u, val in [(1, 0.005), (0.1, 0.347), (0.01, 2.31)]: check(f"f at distance {u}", fz(u), val, 5e-3)
check("pi * 0.1", math.pi * 0.1, 0.314, 5e-4)
check("share within 0.1", 2 * float(mpmath.quad(fz, [0, 0.1])) / (math.pi * 0.1), 0.72, 5e-3)
NN = lambda u: u / (2 * math.pi) * math.log(u / (2 * math.pi * math.e)) + 7 / 8
check("zeros in [1e6,2e6] (millions)", (NN(2e6) - NN(1e6)) / 1e6, 1.97, 5e-3)
check("total cost / 1e5", (NN(2e6) - NN(1e6)) * math.pi * 0.1 / 1e5, 6.2, 0.05)
check("cost per height", 0.5 * 0.1 * math.log(1e6 / (2 * math.pi)), 0.6, 0.01)
# three primes, fourth moment
m2 = 0.5 * (1 / 2 + 1 / 3 + 1 / 5); sh = 3 / 8 * (1 / 4 + 1 / 9 + 1 / 25)
check("EY^2 three primes", m2, 0.5167, 5e-5); check("Gaussian fourth", 3 * m2 ** 2, 0.8008, 5e-5); check("shortfall", sh, 0.1504, 5e-5)
check("EY^4 three primes", 3 * m2 ** 2 - sh, 0.6504, 5e-5); check("ratio three primes", (3 * m2 ** 2 - sh) / (3 * m2 ** 2), 0.81, 5e-3)
th = np.random.default_rng(2).uniform(0, 2 * np.pi, (400000, 3)); Ys = (np.cos(th) / np.sqrt([2, 3, 5])).sum(axis=1)
check("Monte Carlo EY^4", (Ys ** 4).mean(), 0.6504, 0.01)
P1k = [p for p in ps if p <= 1000]; m2 = 0.5 * sum(1 / p for p in P1k); sh = 3 / 8 * sum(1 / p ** 2 for p in P1k)
check("EY^2 p<=1000", m2, 1.099, 5e-4); check("Gaussian fourth p<=1000", 3 * m2 ** 2, 3.624, 5e-4); check("shortfall p<=1000", sh, 0.170, 5e-4)
check("ratio p<=1000", 1 - sh / (3 * m2 ** 2), 0.95, 5e-3); check("3/8 * 0.4523", 3 / 8 * 0.4523, 0.170, 5e-4)
# mollifier with Y = 4
import sympy as sp
x = sp.symbols('x'); ser = sp.series(sp.exp(-x - x ** 2 / 2), x, 0, 5).removeO()
check_true("exp(-x-x^2/2) = 1 - x + x^3/3 - x^4/12 + ...", sp.expand(ser - (1 - x + x ** 3 / 3 - x ** 4 / 12)) == 0)
check("1/8 + 1/9", 1 / 8 + 1 / 9, 0.236, 5e-4)
# pole cancellation in the twisted second moment, T = 1e6
for sg, a, b, c in [(0.51, 50.58, -38.60, 11.98), (0.501, 500.58, -487.22, 13.35)]:
    ta = float(mpmath.zeta(2 * sg)); tb = float(mpmath.zeta(2 - 2 * sg)) * float(mpmath.quad(lambda u: (u / (2 * mpmath.pi)) ** (1 - 2 * sg), [1e6, 2e6])) / 1e6
    check(f"first term sigma={sg}", ta, a, 5e-3); check(f"second term sigma={sg}", tb, b, 5e-3); check(f"sum sigma={sg}", ta + tb, c, 5e-3)
check("limit 13.52", float(mpmath.quad(lambda u: mpmath.log(u / (2 * mpmath.pi)) + 2 * mpmath.euler, [1e6, 2e6])) / 1e6, 13.52, 5e-3)
# workshop
check("median |zeta|", np.median(a1), 1.15, 5e-3); check("P(|zeta|<=1)", (a1 <= 1).mean(), 0.46, 5e-3)
check("mean |zeta|^2", (a1 ** 2).mean(), 13.4, 0.05); check("Ingham prediction", 13.518, 13.5, 0.05); check("log 1e6", math.log(1e6), 13.8, 0.05)
check("P(|zeta|>4)", (a1 > 4).mean(), 0.146, 5e-4); check("share of mean square", (a1[a1 > 4] ** 2).sum() / (a1 ** 2).sum(), 0.84, 5e-3)
check("V at 1e6", V6, 1.31, 5e-3); check("model P(G>log 4)", norm.sf(math.log(4) / math.sqrt(V6)), 0.11, 5e-3)
check("model share", norm.sf((math.log(4) - 2 * V6) / math.sqrt(V6)), 0.86, 5e-3)
check("sample P(|zeta| >= log 1e6)", (a1 >= math.log(1e6)).mean(), 0.012, 5e-4); check("model 1-Phi(2 sqrt V)", norm.sf(2 * math.sqrt(V6)), 0.011, 5e-4)
check("2 sqrt V", 2 * math.sqrt(V6), 2.29, 5e-3)
# variance figure and exercise c11:ex:height
check("sample variance at 1e6 (variance figure)", np.log(a1).var(), 1.96, 0.01)
check("height where 1/2 loglog T = 1.96 (log10)", math.log10(math.exp(math.exp(2 * 1.963))), 22, 0.1)
check("1/2 loglog 1e100", 0.5 * math.log(100 * math.log(10)), 2.72, 5e-3); check("its sqrt", math.sqrt(0.5 * math.log(100 * math.log(10))), 1.65, 5e-3)
check("e^6", math.exp(6), 403.4, 0.05); check("e^6/log 10", math.exp(6) / math.log(10), 175.2, 0.05)
check("ch12 random count", 5050 * 25 * 24 * 23 / (101 * 100 * 99), 70, 0.5)
# exercise c11:ex:lognormal
check("share of E e^{2G} on G<=0", norm.cdf(-2 * math.sqrt(V6)), 0.011, 5e-4)
check("share of E e^{4G} on G<=0", norm.cdf(-4 * math.sqrt(V6)), 2e-6, 5e-7)
finish()
