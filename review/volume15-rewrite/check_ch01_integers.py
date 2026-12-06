#!/usr/bin/env python3
"""Recompute the printed numbers of Chapter 1 (ra-anatomy.tex): smooth numbers, divisors, multiplication table."""
import math, numpy as np
from scipy.optimize import minimize_scalar
from scipy.integrate import quad
from common import check, check_true, finish, primes_upto

# delta of Erdos's multiplication table theorem
d = 1 - (1 + math.log(math.log(2))) / math.log(2)
check("delta", d, 0.08607, 5e-6)
check("kappa", 1 / math.log(2), 1.4427, 5e-5)
check("kappa/2", 0.5 / math.log(2), 0.7213, 5e-5)
check("Q*(kappa)=delta", (1/math.log(2))*math.log(1/math.log(2)) - 1/math.log(2) + 1, d, 1e-12)

def D(N):
    seen = np.zeros(N * N + 1, dtype=bool)
    for a in range(1, N + 1): seen[a * np.arange(1, N + 1)] = True
    return int(seen.sum())
check("D(10)", D(10), 42, 0)
r = D(8192) / 8192**2
check("D(8192)/8192^2", r, 0.227, 5e-4)
# Ford's shape fitted at N=2^13, and where it reaches 0.1
f = lambda N: math.log(N) ** (-d) * math.log(math.log(N)) ** (-1.5)
c = r / f(8192)
check("fitted c", c, 0.89, 5e-3)
lo, hi = 1e5, 1e40
for _ in range(200):
    mid = math.sqrt(lo * hi)
    lo, hi = (mid, hi) if c * f(mid) > 0.1 else (lo, mid)
print("   N where Ford's curve reaches 0.1:", "%.2e" % lo)
check_true("Ford curve reaches 0.1 near 1e15 (within a factor 10)", 1e14 <= lo <= 1e16)
check_true("(log N)^-delta > 0.8 at 2^13", math.log(8192) ** (-d) > 0.8)

# arcsine numbers
F = lambda t: 2 / math.pi * math.asin(math.sqrt(t))
check("P(S<=0.1)", F(0.1), 0.205, 5e-4)
check("P(0.45<S<0.55)", F(0.55) - F(0.45), 0.064, 5e-4)

# random divisor of n<=1e6: atom at d=1 and the largest gap
X = 10**6
tau = np.zeros(X + 1, dtype=np.int64)
for k in range(1, X + 1): tau[k::k] += 1
atom = (1.0 / tau[1:]).mean()
check("P(d=1) at 1e6", atom, 0.151, 5e-4)
# the law of log d / log n at t = 0 (the atom) and at t = 0.005, the first plotted point
def cdf_at(t0):
    tot = 0.0
    for dd in range(1, X + 1):
        ns = np.arange(dd, X + 1, dd)
        if dd == 1: tot += (1.0 / tau[ns]).sum(); continue
        ok = math.log(dd) <= t0 * np.log(ns)
        tot += (1.0 / tau[ns][ok]).sum()
        if dd > X ** t0 + 1: break
    return tot / X
c5 = cdf_at(0.005)
check("gap at t=0.005", c5 - F(0.005), 0.11, 0.005)
# C of Exercise ex:invtau
ps = primes_upto(10**7).astype(float)
logprod = np.sum(0.5 * np.log1p(-1 / ps) + np.log(ps * np.log(ps / (ps - 1))))
# tail beyond 1e7: log term ~ -1/(24 p^2), negligible
prod = math.exp(logprod)
check("Euler product of ex:invtau", prod, 0.9692, 5e-4)
check("C of ex:invtau", prod / math.sqrt(math.pi), 0.5468, 5e-4)
check("prediction C/sqrt(log 1e6)", prod / math.sqrt(math.pi) / math.sqrt(math.log(1e6)), 0.147, 5e-4)

# Dickman rho(7) and 10-smooth numbers below 1e7
def rho_table(umax, h=1e-4):
    n = int(umax / h) + 1; u = np.arange(n) * h; r = np.ones(n)
    k = int(round(1 / h))
    for i in range(k + 1, n):  # rho'(u) = -rho(u-1)/u, trapezoid
        r[i] = r[i-1] - h * 0.5 * (r[i-1-k] / u[i-1] + r[i-k] / u[i])
    return u, r
u, rr = rho_table(8)
rho7 = rr[int(round(7 / 1e-4))]
check("1e7 rho(7)", 1e7 * rho7, 9, 1)
def psi(x, y):
    P = [p for p in range(2, y + 1) if all(p % q for q in range(2, int(p**.5) + 1))]
    def rec(i, m):
        if i == len(P): return 1
        s, mm = 0, m
        while mm <= x:
            s += rec(i + 1, mm); mm *= P[i]
        return s
    return rec(0, 1)
check("Psi(1e7,10)", psi(10**7, 10), 2155, 0)
# Rankin's bound with the best sigma, ratio to Psi, for the figure's y values
ys = [2,3,4,6,7,10,13,18,24,32,42,56,75,100,133,178,237,316,422,562,750,1000,1334,1778,2371,3162,4217,5623,7499,10000]
x = 1e7; pr = primes_upto(10000)
ratios = []
for y in ys:
    py = pr[pr <= y].astype(float)
    g = lambda s: s * math.log(x) - np.sum(np.log1p(-py ** (-s)))
    res = minimize_scalar(g, bounds=(0.05, 1.0), method="bounded")
    if y <= 13: ps_ = psi(10**7, y)
    else: ps_ = None
    ratios.append((y, res.fun, ps_))
# exact Psi for larger y by sieve of largest prime factor
N = 10**7
lpf = np.zeros(N + 1, dtype=np.int32)
for p in primes_upto(N):
    lpf[p::p] = p
lpf[1] = 1
srt = np.sort(lpf[1:])
rs = []
for y, lb, _ in ratios:
    cnt = np.searchsorted(srt, y, side="right")
    rs.append(math.exp(lb) / cnt)
print("   Rankin/Psi ratios:", [round(v, 1) for v in rs])
check("smallest Rankin/Psi ratio", min(rs), 2.7, 0.05)
check("largest Rankin/Psi ratio", max(rs), 21, 0.5)
check("(64/9)^(1/3)", (64 / 9) ** (1 / 3), 1.92, 5e-3)
# squarefree windows of the opening
N = 2 * 10**6; sf = np.ones(N + 1, bool)
for dd in range(2, int(N**.5) + 1): sf[dd*dd::dd*dd] = False
cs = np.concatenate([[0], np.cumsum(sf[1:])])
starts = np.arange(10**6, 10**6 + 10**5)
wins = cs[starts + 100] - cs[starts]
check("6/pi^2", 6 / math.pi**2, 0.6079, 5e-5)
check("min squarefree in a window", wins.min(), 54, 0); check("max", wins.max(), 65, 0)
check("sd of the window count", wins.std(), 1.5, 0.05)
check("binomial sd", math.sqrt(100 * 6/math.pi**2 * (1 - 6/math.pi**2)), 4.9, 0.05)
# ---- numbers added in the Volume 1 style rewrite ----
from sympy import factorint, divisors as sdivisors
from collections import Counter
from scipy.stats import binom
Wn = range(10**6, 10**6 + 100)
isf = lambda n: all(e < 2 for e in factorint(n).values())
check("squarefree in [1e6,1e6+99]", sum(isf(n) for n in Wn), 61, 0)
check("multiples of 4 there", sum(n % 4 == 0 for n in Wn), 25, 0)
check("odd-square removals there", sum(n % 4 != 0 and not isf(n) for n in Wn), 14, 0)
check_true("1000017=9*111113 and 1000025=25*40001", 9*111113 == 1000017 and 25*40001 == 1000025)
pp = 6 / math.pi**2
check("binomial P(outside 54..65)", 1 - (binom.cdf(65, 100, pp) - binom.cdf(53, 100, pp)), 0.25, 0.02)
check("mean in a window", 100 * pp, 60.8, 0.05)
check("variance of window count", wins.var(), 2.2, 0.05)
check("binomial variance", 100 * pp * (1 - pp), 23.8, 0.05)
om = [len(factorint(n)) for n in range(10**6, 10**6 + 20)]
check_true("omega list", om == [2,2,3,1,3,4,3,2,5,2,4,2,3,3,3,2,2,3,2,2])
check("sum of omega", sum(om), 53, 0); check("average omega", sum(om) / 20, 2.65, 1e-9)
check("loglog 1e6", math.log(math.log(1e6)), 2.63, 5e-3)
def psi5(x):
    c = 0; a = 1
    while a <= x:
        b = a
        while b <= x:
            cc = b
            while cc <= x: c += 1; cc *= 5
            b *= 3
        a *= 2
    return c
for x, v in [(40, 21), (100, 34), (1000, 86), (10**4, 175), (10**6, 507), (10**9, 1530)]:
    check("Psi(%d,5)" % x, psi5(x), v, 0)
g = [1 / (1 - q ** -0.5) for q in (2, 3, 5)]
check("geometric 2", g[0], 3.414, 5e-4); check("geometric 3", g[1], 2.366, 5e-4); check("geometric 5", g[2], 1.809, 5e-4)
check("product", np.prod(g), 14.61, 5e-3); check("Rankin at 1/2", 10 * np.prod(g), 146, 0.5)
Rk = lambda s_: 100 ** s_ * np.prod([1 / (1 - q ** -s_) for q in (2, 3, 5)])
check("Rankin at 1", Rk(1), 375, 1e-6)
res = minimize_scalar(Rk, bounds=(0.05, 1), method="bounded")
check("best sigma", res.x, 0.49, 5e-3); check("best Rankin value", res.fun, 146, 0.5)
check_true("1649 example", 41*41-1649 == 32 and 43*43-1649 == 200 and 41*43 % 1649 == 114 and math.gcd(34, 1649) == 17)
nn = 1000002
check_true("divisor positions of 1000002", sorted(round(math.log(d_) / math.log(nn), 2) for d_ in sdivisors(nn)) == [0, .05, .08, .13, .87, .92, .95, 1])
check("share of 166667", math.log(166667) / math.log(nn), 0.87, 5e-3)
check("tau(30030)", len(sdivisors(30030)), 64, 0)
X5 = 10**5; tau5 = np.zeros(X5 + 1)
for d_ in range(1, X5 + 1): tau5[d_::d_] += 1
check("P(d=1) at 1e5", (1 / tau5[1:]).mean(), 0.166, 5e-4)
check("2/pi", 2 / math.pi, 0.64, 5e-3)
check("D(6)", D(6), 18, 0); check("D(12)", D(12), 59, 0)
for Nt, cells, shaded in [(6, 21, 6), (12, 78, 35)]:
    ct = Counter(a * b for a in range(1, Nt + 1) for b in range(a, Nt + 1))
    check("triangle cells N=%d" % Nt, sum(ct.values()), cells, 0)
    check("shaded cells N=%d" % Nt, sum(v for v in ct.values() if v > 1), shaded, 0)
M = 10**6; Om = np.zeros(M + 1, dtype=np.int64)
for p in primes_upto(M):
    pk = p
    while pk <= M: Om[pk::pk] += 1; pk *= p
for Nt, v1, v2 in [(10, 3.00, 2.39), (1000, 5.75, 3.63)]:
    a_ = np.arange(1, Nt + 1)
    check("avg Omega(ab), N=%d" % Nt, (Om[a_][:, None] + Om[a_][None, :]).mean(), v1, 5e-3)
    check("avg Omega(m), m<=%d" % (Nt * Nt), Om[1:Nt * Nt + 1].mean(), v2, 5e-3)
L2, L3, L5 = math.log(2), math.log(3), math.log(5)
vol = lambda L: L**3 / (6 * L2 * L3 * L5)
check("u for (100,5)", math.log(100) / math.log(5), 2.86, 5e-3)
rho286 = 1 - math.log(2.8613531) + quad(lambda t: math.log(t - 1) / t, 2, 2.8613531)[0]
check("100 rho(2.86)", 100 * rho286, 6.5, 0.05)
check("vol T(log 100)", vol(math.log(100)), 13.3, 0.05)
check("vol T(log 100 + log 30)", vol(math.log(100) + math.log(30)), 69.8, 0.05)
for x, v in [(100, 34.1), (1e3, 86.7), (1e4, 176.6), (1e6, 508.0), (1e9, 1533.3)]:
    check("half-shift volume at %g" % x, vol(math.log(x) + 0.5 * math.log(30)), v, 0.05)
A2 = lambda L: L**2 / (2 * L2 * L3)
check("lattice: points 2^a3^b<=100", sum(1 for a in range(8) for b in range(5) if 2**a * 3**b <= 100), 20, 0)
check("triangle area", A2(math.log(100)), 13.9, 0.05)
check("shifted by log 6", A2(math.log(100) + math.log(6)), 26.9, 0.05)
check("shifted by half log 6", A2(math.log(100) + 0.5 * math.log(6)), 19.9, 0.05)
check("100/log 1e6", 100 / math.log(1e6), 7.2, 0.05)
# exercises
check_true("2041 values", [x*x - 2041 for x in range(46, 55)] == [75, 168, 263, 360, 459, 560, 663, 768, 875])
check_true("2041 factors", 46*53 % 2041 == 397 and math.gcd(157, 2041) == 157 and 51*54 % 2041 == 713 and math.gcd(13, 2041) == 13)
check("multiples of 9 in window", sum(n % 9 == 0 for n in Wn), 11, 0)
check("multiples of 36 in window", sum(n % 36 == 0 for n in Wn), 3, 0)
check("sum floor(30/p)", sum(30 // p for p in primes_upto(30)), 43, 0)
check("average omega to 30", 43 / 30, 1.43, 5e-3); check("loglog 30", math.log(math.log(30)), 1.22, 5e-3)
check("squarefree up to 100", sum(isf(n) for n in range(1, 101)), 61, 0)
check("600/pi^2", 600 / math.pi**2, 60.79, 5e-3); check("bound at 100", 10 + 100 / 9, 21.11, 5e-3)
# bridge to Chapter 2: the window of 190 integers after 1e6
from sympy import isprime as _isp
check("coins expect in ]1e6,1e6+190]", sum(1/math.log(n) for n in range(10**6+1, 10**6+191)), 13.75, 0.005)
check("primes in ]1e6,1e6+190]", sum(_isp(n) for n in range(10**6+1, 10**6+191)), 14, 0)

finish()
