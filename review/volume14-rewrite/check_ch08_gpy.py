#!/usr/bin/env python3
"""Volume 14, Chapter 8 (small gaps): tuple counts, singular series, GPY ratios."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import check, check_true, finish, primes_upto
import numpy as np
from mpmath import mp, mpf, quad, li, matrix, eig
from scipy.linalg import eigh
from scipy.integrate import quad as squad

X = 10**8
isp = np.ones(X + 20, dtype=bool); isp[:2] = False
for p in range(2, int((X + 20)**0.5) + 1):
    if isp[p]: isp[p*p::p] = False
def count(H):
    m = np.ones(X + 1, dtype=bool)
    for h in H: m &= isp[h:X + 1 + h]
    m[0] = False
    return int(m.sum())
def sing(H):
    s = 1.0
    for p in primes_upto(10**6):
        p = int(p); nu = len({h % p for h in H}); k = len(H)
        s *= (1 - nu / p) / (1 - 1 / p) ** k
    return s
def pred(H):
    k = len(H)
    return sing(H) * squad(lambda t: 1 / math.log(t) ** k, 2, X, limit=500)[0]
for H, c, S, r, tol in [((0, 2), 440312, 1.3203, 0.99987, 5e-5),
                        ((0, 2, 6), 55600, 2.8582, 1.002, 6e-4),
                        ((0, 4, 6), 55556, 2.8582, 1.001, 6e-4),
                        ((0, 2, 6, 8), 4768, 4.1512, 1.007, 6e-4)]:
    n = count(H)
    check(f"count {H} to 1e8", n, c, 0)
    check(f"singular series {H}", sing(H), S, 1e-4)
    check(f"ratio {H}", n / pred(H), r, tol)

def admissible(H):
    return all(len({h % p for h in H}) < p for p in primes_upto(len(H) + 1))
for H in [(0, 2, 6, 8, 12), (0, 4, 6, 10, 12, 16), (0, 2, 6, 8, 12, 18, 20)]:
    check_true(f"admissible {H}", admissible(H))

# GPY one-variable ratio: k * int Q^2 (1-x)^(k-2)/(k-2)! / int P^2 (1-x)^(k-1)/(k-1)!
def best_poly(k, deg=8):
    from math import factorial
    # basis P = x^i, Q = x^(i+1)/(i+1); Beta integrals int x^a (1-x)^b = a! b!/(a+b+1)!
    B = lambda a, b: math.exp(math.lgamma(a + 1) + math.lgamma(b + 1) - math.lgamma(a + b + 2))
    n = deg + 1
    I = np.array([[B(i + j, k - 1) / factorial(k - 1) for j in range(n)] for i in range(n)])
    J = np.array([[k * B(i + j + 2, k - 2) / factorial(k - 2) / ((i + 1) * (j + 1)) for j in range(n)] for i in range(n)])
    return eigh(J, I, eigvals_only=True)[-1]
def best_monomial(k):
    return max(2 * k * (2 * l + 1) / ((l + 1) * (k + 2 * l + 1)) for l in range(0, 200))
check("k=6 best polynomial", best_poly(6), 2.084, 5e-4)
check("k=6 best x^l", best_monomial(6), 2.000, 5e-4)
check("k=100 best polynomial", best_poly(100), 3.473, 5e-4)
check("k=100 best x^l", best_monomial(100), 3.303, 5e-4)
check("k=7, l=1 ratio", 2 * 7 * 3 / (2 * 10), 2.1, 1e-12)
check("level for k=6", 2 / best_poly(6), 0.96, 0.0005)

# ---- numbers printed in the rewritten chapter text ----
import itertools, sympy
from math import gcd, log, ceil, sqrt
from fractions import Fraction as Fr
P1 = list(sympy.primerange(1000, 1100))
check_true("primes 1000..1100", P1 == [1009,1013,1019,1021,1031,1033,1039,1049,1051,1061,1063,1069,1087,1091,1093,1097])
check_true("gaps 1000..1100", list(np.diff(P1)) == [4,6,2,10,2,6,10,2,10,2,6,18,4,2,4])
check("mean gap 1000..1100", (1097 - 1009) / 15, 5.87, 0.005); check("log 1000", math.log(1000), 6.91, 0.005)
pm = primes_upto(10**6); g = np.diff(pm)
check("pi(1e6)", len(pm), 78498, 0); check("mean gap below 1e6", g[1:].mean(), 12.7, 0.05)
check("gap 2 count", int((g == 2).sum()), 8169, 0); check("gap 4 count", int((g == 4).sum()), 8143, 0)
check("gap 6 count", int((g == 6).sum()), 13549, 0)
check("largest gap", int(g.max()), 114, 0); check("after", int(pm[np.argmax(g)]), 492113, 0)
check_true("5,11,17,23,29 prime", all(sympy.isprime(5 + 6 * i) for i in range(5)))
def fac(H, p):
    return Fr(p - len({h % p for h in H}), p) / Fr(p - 1, p) ** len(H)
check_true("factors {0,2}", [fac((0, 2), p) for p in (2, 3, 5, 7)] == [2, Fr(3, 4), Fr(15, 16), Fr(35, 36)])
check("partial {0,2}", float(np.prod([float(fac((0, 2), p)) for p in (2, 3, 5, 7)])), 1.367, 0.0005)
check_true("factors {0,2,6}", [fac((0, 2, 6), p) for p in (2, 3, 5, 7)] == [4, Fr(9, 8), Fr(25, 32), Fr(49, 54)])
check("partial {0,2,6}", float(np.prod([float(fac((0, 2, 6), p)) for p in (2, 3, 5, 7)])), 3.190, 0.0005)
check_true("factors {0,2,6,8}", [fac((0, 2, 6, 8), p) for p in (2, 3, 5, 7)] == [8, Fr(27, 16), Fr(125, 256), Fr(1029, 1296)])
check("partial {0,2,6,8}", float(Fr(42875, 8192)), 5.234, 0.0005)
check_true("42875/8192", Fr(8) * Fr(27, 16) * Fr(125, 256) * Fr(1029, 1296) == Fr(42875, 8192))
# twin sieve figure
ns = [n for n in range(1000, 1300) if gcd(n * (n + 2), 210) == 1]
both = sum(1 for n in ns if isp[n] and isp[n + 2]); one = sum(1 for n in ns if isp[n] != isp[n + 2])
check("survivors mod 210", len(ns), 23, 0); check("both prime", both, 9, 0); check("one prime", one, 10, 0)
check("twins in [1000,1300)", sum(1 for n in range(1000, 1300) if isp[n] and isp[n + 2]), 9, 0)
# w_n = 1 and weighted ratios for {0,2,6}, W=30, class 11, [1e6, 2e6)
H = (0, 2, 6); N = 10**6
nn = np.arange(N + ((11 - N) % 30), 2 * N, 30)
cnt = sum(isp[nn + h].astype(int) for h in H)
check("S1 (w=1)", len(nn), 33334, 0); check("S2 (w=1)", int(cnt.sum()), 26501, 0)
check("ratio w=1", cnt.sum() / len(nn), 0.795, 0.0005)
check("estimate 90/(8 log 1.5e6)", 90 / (8 * math.log(1.5e6)), 0.791, 0.0005)
phi = lambda x: int(sympy.totient(x)); mu = lambda x: int(sympy.mobius(x))
for R, v in [(10, 0.916), (30, 1.070), (100, 1.178), (300, 1.304)]:
    tuples = []
    for r in range(1, R):
        if gcd(r, 30) != 1 or mu(r) == 0: continue
        fs = list(sympy.factorint(r))
        for a in itertools.product(range(3), repeat=len(fs)):
            t = [1, 1, 1]
            for f, i in zip(fs, a): t[i] *= f
            tuples.append(tuple(t))
    tot = np.zeros(len(nn))
    for d in tuples:
        l = mu(d[0]) * d[0] * mu(d[1]) * d[1] * mu(d[2]) * d[2] * sum(
            1 / (phi(r[0]) * phi(r[1]) * phi(r[2])) for r in tuples if all(r[i] % d[i] == 0 for i in range(3)))
        ok = np.ones(len(nn), bool)
        for i in range(3): ok &= ((nn + H[i]) % d[i] == 0)
        tot += l * ok
    w = tot**2
    check(f"weighted ratio R={R}", (w * cnt).sum() / w.sum(), v, 0.0005)
check("1.5 log10/log1e6", 1.5 * math.log(10) / math.log(1e6), 0.25, 1e-9)
check("N^(1/4)", 1e6**0.25, 32, 0.5)
# Selberg weights R=11
sf = [r for r in range(1, 11) if mu(r)]
lam = {d: mu(d) * d * sum(Fr(1, phi(r)) for r in sf if r % d == 0) for d in sf}
check_true("lambda R=11", lam == {1: Fr(11, 3), 2: Fr(-7, 2), 3: -3, 5: Fr(-5, 2), 6: 3, 7: Fr(-7, 6), 10: Fr(5, 2)})
ds = lambda n: sum(lam[d] for d in sf if n % d == 0)
check_true("divisor sums 7,2,35,210", [ds(7), ds(2), ds(35), ds(210)] == [Fr(5, 2), Fr(1, 6), 0, -1])
check_true("y_r = 1 for all r", all(mu(r) * phi(r) * sum(lam[d] / d for d in sf if d % r == 0) == 1 for r in sf))
check_true("weight values listed", {ds(n)**2 for n in range(1, 2311)} >= {0, Fr(1, 36), 1, Fr(25, 4), Fr(121, 9)})
# lambdas figure R=100
sf100 = [r for r in range(1, 100) if mu(r)]
check("lambda_1 R=100", sum(1 / phi(r) for r in sf100), 5.9105, 0.00005); check("squarefree d<100", len(sf100), 61, 0)
# musum example
check_true("sum u<10 = 41/12", sum(Fr(1, phi(u)) for u in range(1, 10) if mu(u)) == Fr(41, 12))
for x, v, dv in [(10, 3.417, 1.114), (100, 5.911, 1.305), (1000, 8.240, 1.332)]:
    s_ = sum(1 / phi(u) for u in range(1, x) if mu(u))
    check(f"musum {x}", s_, v, 0.0006); check(f"musum {x} - log", s_ - math.log(x), dv, 0.0006)
cst = 0.5772156649015329 + sum(math.log(p) / (p * (p - 1)) for p in primes_upto(10**6))
check("constant", cst, 1.3326, 0.00006)
s6 = sum(1 / phi(u) for u in range(1, 1000) if mu(u) and gcd(u, 6) == 1)
check("musum W=6 1000", s6, 2.983, 0.0006); check("W=6 constant ~0.68", s6 - math.log(1000) / 3, 0.68, 0.005)
# level example
x = 10**6; pi_x = len(pm); tot = 0; got = {}
for q in range(1, 10001):
    c = np.bincount(pm % q, minlength=q); a = np.nonzero(np.gcd(np.arange(q), q) == 1)[0]
    tot += np.max(np.abs(c[a] - pi_x / len(a)))
    if q in (10, 100, 1000, 10000): got[q] = tot
for q, v, t in [(10, 307, 0.6), (100, 3646, 0.6), (1000, 26400, 1), (10000, 143000, 1)]:
    check(f"level total Q={q}", got[q], v, t)
# k=2 example and GPY ratio
r = lambda k, l: Fr(2 * k * (2 * l + 1), (l + 1) * (k + 2 * l + 1))
check_true("k=2 ratios 6/5, 4/3", r(2, 1) == Fr(6, 5) and r(2, 0) == Fr(4, 3))
check_true("4 - r identity", all(4 - r(k, l) == Fr(2 * (k + (2 * l + 1) * (2 * l + 2)), (l + 1) * (k + 2 * l + 1)) for k in range(2, 60) for l in range(20)))
check_true("4 - r < 8/sqrt k + 12/k", all(4 - float(r(k, ceil(sqrt(k) / 2))) < 8 / sqrt(k) + 12 / k for k in range(2, 20000)))
# workshop: narrowest tuples
def adm(H): return all(len({h % p for h in H}) < p for p in sympy.primerange(2, len(H) + 1))
def exists(k, D):
    def dfs(cur, start):
        if len(cur) == k - 1: return adm(cur + [D])
        return any(adm(cur + [x]) and dfs(cur + [x], x + 2) for x in range(start, D, 2))
    return dfs([0], 2)
Hk = []
for k in range(2, 12):
    D = 2
    while not exists(k, D): D += 2
    Hk.append(D)
check_true("H(k), k=2..11", Hk == [2, 6, 8, 12, 16, 20, 26, 30, 32, 36])
Dk = [int(list(sympy.primerange(k + 1, 1000))[k - 1] - sympy.nextprime(k)) for k in range(2, 12)]
check_true("prime tuples diameters", Dk == [2, 6, 8, 12, 16, 20, 26, 30, 32, 40])
gr = [0]; x_ = 0
while len(gr) < 6:
    x_ += 2
    if adm(gr + [x_]): gr.append(x_)
check_true("greedy 6-tuple", gr == [0, 2, 6, 8, 12, 18])
check_true("{0,4,6,10,12,16} admissible", adm([0, 4, 6, 10, 12, 16]))
check_true("sieve [0,16]", [n for n in range(17) if n % 2 == 0 and n % 3 != 2 and n % 5 != 3] == [0, 4, 6, 10, 12, 16])
check_true("primes 11..31 - 11", [p - 11 for p in sympy.primerange(11, 32)] == [0, 2, 6, 8, 12, 18, 20])
check_true("n<100 with n,n+2,n+6 prime", [n for n in range(1, 100) if all(sympy.isprime(n + h) for h in (0, 2, 6))] == [5, 11, 17, 41])
check_true("{0,6,..,24} covers mod 5", len({h % 5 for h in range(0, 25, 6)}) == 5)
finish()
