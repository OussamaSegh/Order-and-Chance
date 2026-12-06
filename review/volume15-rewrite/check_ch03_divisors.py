#!/usr/bin/env python3
"""Recompute the printed numbers of Chapter 3: Landau's B(x), Selberg-Delange ratios, (-1)^omega, sigma(n)/n, and the examples, figures and exercises of the rewrite."""
import math, numpy as np
from scipy.integrate import quad
from scipy.special import gamma
from common import check, check_true, finish, primes_upto

X = 10**7
P = primes_upto(10**8)
p3 = P[P % 4 == 3].astype(float)
prod3 = math.exp(-0.5 * np.sum(np.log1p(-p3 ** -2)))
b = prod3 / math.sqrt(2)
check("Landau's b", b, 0.764223, 5e-6)
c3 = math.sqrt(2) / math.pi * prod3
check("c_3", c3, 0.48652, 5e-5)

# omega(n), Omega-free arrays, and sums of two squares up to 1e7
small = P[P <= X]
omega = np.zeros(X + 1, dtype=np.int8)
bad3 = np.zeros(X + 1, dtype=bool)       # some p=3 mod 4 to an odd power
only3 = np.ones(X + 1, dtype=bool)       # all prime factors are 3 mod 4
only3[0] = False
for p in small:
    omega[p::p] += 1
    if p % 4 != 3: only3[p::p] = False
    if p % 4 == 3:
        # parity of v_p
        par = np.zeros(X + 1, dtype=bool)
        pk = int(p)
        while pk <= X:
            par[pk::pk] ^= True
            pk *= int(p)
        bad3 |= par
B = int((~bad3[1:]).sum())
check("B(1e7)", B, 1985459, 0)
L = math.log(X)
check("Landau's formula at 1e7", b * X / math.sqrt(L), 1903547, 1)
ram = b * (quad(lambda t: 1 / math.sqrt(math.log(t)), 2, X, limit=500)[0])
check("Ramanujan's formula at 1e7", ram, 1969213, 1)

# Selberg-Delange ratios at 1e7
def F(z):
    pp = P[P <= 10**7].astype(float)
    return math.exp(np.sum(np.log1p((z - 1) / pp) + (z - 1) * np.log1p(-1 / pp)))
om = omega[1:].astype(float)
for z, pr in [(0.5, 1.034), (2, 1.080), (3, 1.454)]:
    s = np.sum(z ** om)
    main = X * L ** (z - 1) * F(z) / gamma(z)
    check(f"SD ratio z={z}", s / main, pr, 2e-3)
check("(-1)^omega mean at 1e7", np.sum((-1.0) ** om) / X, -0.000165, 2e-6)
n3 = int(only3[1:].sum())   # n=1 has no prime factor: counted (empty condition)
check("only-3-mod-4 ratio at 1e7", n3 / (c3 * X / math.sqrt(L)), 1.026, 2e-3)

# sigma(n)/n up to 1e6
N = 10**6
sig = np.zeros(N + 1)
for d in range(1, N + 1): sig[d::d] += d
r = sig[1:] / np.arange(1, N + 1)
check("abundant share up to 1e6 (percent)", 100 * np.mean(r >= 2), 24.75, 0.006)
check("largest sigma(n)/n below 1e6", r.max(), 4.509, 5e-4)
check("argmax", int(np.argmax(r)) + 1, 720720, 0)
# ---- numbers added in the rewrite (opening, examples, workshop, figures, exercises) ----
from math import gcd, comb, log
from scipy.special import rgamma
from sympy import factorint, divisor_sigma
M = 10**6
om6 = omega[:M + 1].astype(np.int64)
w = om6[1001:1031]
check("window mean", w.mean(), 2.3, 1e-9)
check("window variance", w.var(), 0.61, 1e-9)
check_true("window tallies 5,12,12,1", list(np.bincount(w)[1:]) == [5, 12, 12, 1])
a = om6[1:1001]
check("mean omega n<=1000", a.mean(), 2.126, 5e-4)
check("variance omega n<=1000", a.var(), 0.548, 5e-4)
P1000 = P[P <= 1000].astype(float)
check("sum 1/p, p<=1000", np.sum(1 / P1000), 2.198, 5e-4)
check("sum 1/p(1-1/p), p<=1000", np.sum(1 / P1000 * (1 - 1 / P1000)), 1.746, 5e-4)
check("loglog 1000", log(log(1000)), 1.93, 5e-3)
check("coprime to 30 up to 1000", sum(1 for n in range(1, 1001) if gcd(n, 30) == 1), 266, 0)
check("TK sum of squares x=1000", float(np.sum((a - np.sum(1 / P1000)) ** 2)), 553.3, 0.05)
check("TK ratio x=1000", float(np.sum((a - np.sum(1 / P1000)) ** 2)) / (1000 * np.sum(1 / P1000)), 0.252, 5e-4)
def sm5(n):
    m = 1
    for q in (2, 3, 5):
        while n % q == 0: n //= q; m *= q
    return m
from collections import Counter
cnt = Counter(sm5(n) for n in range(1, 1001))
for m_, c_ in zip([1, 2, 3, 4, 5, 6, 8, 9, 12, 30], [266, 134, 89, 66, 54, 44, 33, 30, 23, 9]):
    check(f"5-smooth part {m_}", cnt[m_], c_, 0)
    check_true(f"model within 1 at m={m_}", abs(c_ - 1000 * 4 / 15 / m_) < 1)
check("omega_31 = 0 share at 1e6", float(np.mean(np.array([all(n % q for q in (2,3,5,7,11,13,17,19,23,29,31)) for n in range(1, M + 1)]))), 0.1528, 5e-5)
check("prod_{p<=31}(1-1/p)", float(np.prod(1 - 1 / P[P <= 31].astype(float))), 0.1529, 5e-5)
d = np.array([1.0])
for q in P[P <= M].astype(float): d = np.convolve(d, [1 - 1 / q, 1 / q])[:12]
check("coins all p: P(0)", d[0], 0.041, 5e-4)
check("coins all p: P(3)", d[3], 0.245, 5e-4)
check("share omega=3 at 1e6", float(np.mean(om6[1:] == 3)), 0.380, 5e-4)
ab = [n for n in range(1, 101) if divisor_sigma(n) >= 2 * n]
check("abundant up to 100", len(ab), 24, 0)
check_true("all even", all(n % 2 == 0 for n in ab))
check("sigma(945)", int(divisor_sigma(945)), 1920, 0)
check_true("945 first odd abundant", all(divisor_sigma(n) <= 2 * n for n in range(1, 945, 2)))
check("sigma(360)", int(divisor_sigma(360)), 1170, 0)
check("tau_4(12)", comb(5, 3) * comb(4, 3), 40, 0)
s2 = lambda n: all(e % 2 == 0 for q, e in factorint(n).items() if q % 4 == 3)
check("B(50)", sum(1 for n in range(1, 51) if s2(n)), 24, 0)
check("B(1000)", sum(1 for n in range(1, 1001) if s2(n)), 330, 0)
check("Landau at 50", b * 50 / math.sqrt(math.log(50)), 19.3, 0.05)
check("Landau at 1000", b * 1000 / math.sqrt(math.log(1000)), 290.8, 0.05)
bc = np.bincount(om6[1:])
for k_, c_ in zip(range(8), [1, 78734, 288726, 379720, 208034, 42492, 2285, 8]):
    check(f"#omega={k_} up to 1e6", int(bc[k_]), c_, 0)
check("first omega=7", int(np.argmax(om6 == 7)), 510510, 0)
LL = log(log(M))
check("loglog 1e6", LL, 2.63, 5e-3)
check("sqrt loglog 1e6", math.sqrt(LL), 1.62, 5e-3)
check("mean omega 1e6", om6[1:].mean(), 2.85, 5e-3)
check("var omega 1e6", om6[1:].var(), 0.98, 5e-3)
check("Q*(2)", 2 * log(2) - 1, 0.386, 5e-4)
check("sum 2^omega to 1e6", int(np.sum(2 ** om6[1:])), 9185685, 0)
coins2 = M * float(np.prod(1 + 1 / P[P <= M].astype(float)))
check("coins prediction 2^omega", coins2, 14959496, 1)
check("SD main term 2^omega", 6 / math.pi ** 2 * M * log(M), 8398823, 1)
check("ratio coins/main", coins2 / (6 / math.pi ** 2 * M * log(M)), 1.781, 5e-4)
check("e^gamma", math.exp(0.5772156649015329), 1.781, 5e-4)
w2 = om6[2001:2021]
check("2001-2020 mean", w2.mean(), 2.45, 1e-9)
check("2001-2020 variance", w2.var(), 0.7475, 1e-9)
P2020 = P[P <= 2020].astype(float)
check("sum 1/p to 2020", np.sum(1 / P2020), 2.294, 5e-4)
check("sum 1/p(1-1/p) to 2020", np.sum(1 / P2020 * (1 - 1 / P2020)), 1.84, 5e-3)
check("loglog 2000", log(log(2000)), 2.03, 5e-3)
check("1/Gamma(1/2)", rgamma(0.5), 1 / math.sqrt(math.pi), 1e-12)
# Figure v15c03-omegalaw: coefficients of z^k in (log x)^{z-1} F(z)/Gamma(z) at x=1e6
PP = P[P <= M].astype(float)
Fc = lambda z: np.exp(np.sum(np.log1p((z - 1) / PP) + (z - 1) * np.log1p(-1 / PP)))
zs = np.exp(2j * np.pi * np.arange(64) / 64)
coef = np.fft.fft(np.array([log(M) ** (z - 1) * Fc(z) * rgamma(z) for z in zs])) / 64
for k_, v_ in zip(range(1, 6), [0.0724, 0.265, 0.3756, 0.2483, 0.0603]):
    check(f"omegalaw coefficient k={k_}", coef[k_].real, v_, 5e-4)
finish()
