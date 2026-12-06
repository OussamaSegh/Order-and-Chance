"""Chapter 12 (permutations and Poisson-Dirichlet): check every printed number."""
import math, re, collections
import numpy as np
from scipy.integrate import quad
from common import check, check_true, finish

# Dickman rho on a grid by the delay equation u rho'(u) = -rho(u-1)
h = 1e-4
U = np.arange(0, 12 + h / 2, h)
rho = np.ones_like(U)
m = int(round(1 / h))
for i in range(m, len(U) - 1):
    # trapezoid on rho' = -rho(u-1)/u
    f0 = -rho[i - m] / U[i]
    f1 = -rho[i + 1 - m] / U[i + 1]
    rho[i + 1] = rho[i] + h / 2 * (f0 + f1)
r = lambda u: float(np.interp(u, U, rho))
check("rho(2)=1-log2", r(2), 1 - math.log(2), 1e-8)
check_true("rho(3)=0.04860... (%.7f)" % r(3), str(r(3)).startswith("0.04860"))
check("rho(3)~0.049", r(3), 0.049, 0.0005)
check("1-log2", 1 - math.log(2), 0.31, 0.005)
check("log 2", math.log(2), 0.69, 0.005)
lam = np.trapezoid((1 - rho[m:]) / U[m:] ** 2, U[m:]) + 1 / U[-1]  # tail: rho~0 beyond 12
check("Golomb-Dickman", lam, 0.6243299885, 2e-9)
check("100 lambda digits", 100 * lam, 62, 0.5)
# rho(u) <= 1/floor(u)!
check_true("rho(u) <= 1/floor(u)!", all(r(u) <= 1 / math.factorial(int(u)) + 1e-12 for u in np.arange(0, 12, 0.01)))

# Simpson for int_2^3 log(t-1)/t
g = lambda t: math.log(t - 1) / t
vals = [g(2), g(2.25), g(2.5), g(2.75), g(3)]
for v, p in zip(vals[1:], [0.09917, 0.16219, 0.20350, 0.23105]):
    check("g", v, p, 5e-6)
simp = (vals[0] + 4 * vals[1] + 2 * vals[2] + 4 * vals[3] + vals[4]) / 12
check("Simpson", simp, 0.14718, 5e-6)
check("rho(3) by Simpson", 1 - math.log(3) + simp, 0.0486, 5e-5)
check("log 3", math.log(3), 1.09861, 5e-6)

# E sum V_i^2 = 1/2
check("E sum V^2", (1 / 3) / (1 - 1 / 3), 0.5, 1e-15)

# smooth integers n <= 1e7 with all prime factors <= x^{1/3}
N = 10 ** 7
lpf = np.ones(N + 1, dtype=np.int64)  # largest prime factor
for p in range(2, N + 1):
    if lpf[p] == 1:
        lpf[p::p] = p
y = N ** (1 / 3)
prop = np.count_nonzero(lpf[1:] <= y) / N
check("smooth proportion x=1e7, u=3", prop, 0.067, 0.0005)

# sticks figure
src = open("../../volume11-randomness/figures/ch12-sticks.tex").read()
rows = collections.defaultdict(list)
for x0, y0, x1, y1 in re.findall(r"\(([\d.]+),([\d.]+)\) rectangle \(([\d.]+),([\d.]+)\)", src):
    rows[y0].append((float(x1) - float(x0)) * 100)
top, mid, bot = rows["2.000"], rows["1.000"], rows["0.000"]
check("first cycle", top[0], 251, 0.01)
check("number of cycles", len(top), 9, 0)
check("total", sum(top), 1000, 0.05)
dev = max(abs(a - b) for a, b in zip(sorted(top, reverse=True) + [0] * 300, sorted(bot, reverse=True))) / 1000
check_true("sorted cycles within 0.0015 of the stick (%.5f)" % dev, dev <= 0.0015 + 2e-5)

# ---- numbers added in the Volume 1 style rewrite ----
from fractions import Fraction as Fr
from math import factorial as fac, log as ln, ceil
import itertools
from scipy.integrate import quad as _quad

def perm_cycles(perm):
    n = len(perm); seen = [False] * n; out = []
    for i in range(n):
        if not seen[i]:
            j, L = i, 0
            while not seen[j]:
                seen[j] = True; j = perm[j]; L += 1
            out.append(L)
    return out

# opening: ten-card shuffle and 1234567890
sig = [4, 7, 8, 9, 3, 6, 10, 5, 2, 1]
check_true("ten-card cycles 6,3,1", perm_cycles([x - 1 for x in sig]) == [6, 3, 1])
check_true("1234567890 factorisation", 2 * 9 * 5 * 3607 * 3803 == 1234567890)
LX = ln(1234567890)
for v, pr in [(ln(2), 0.033), (2 * ln(3), 0.105), (ln(5), 0.077), (ln(3607), 0.391), (ln(3803), 0.394), (ln(3), 0.052)]:
    check("log piece", v / LX, pr, 0.0005)
check("P(piece>1/2) limit", ln(2), 0.693, 0.0005)

# Cauchy: type 2+3 among 5, four-element types
def cauchy(n, c):
    d = 1
    for j, cj in c.items():
        d *= j ** cj * fac(cj)
    return fac(n) // d
check("type 2+3", cauchy(5, {2: 1, 3: 1}), 20, 0)
cnt4 = [cauchy(4, {4: 1}), cauchy(4, {3: 1, 1: 1}), cauchy(4, {2: 2}), cauchy(4, {2: 1, 1: 2}), cauchy(4, {1: 4})]
check_true("four types 6,8,3,6,1", cnt4 == [6, 8, 3, 6, 1])

# Poisson n=3
H3 = 1 + 1 / 2 + 1 / 3
check("e^-H3", math.exp(-H3), 0.160, 0.0005)

# q_b(k)
def qb(b, k):
    tot = 0
    for p in itertools.permutations(range(k)):
        if min(perm_cycles(list(p)) or [b + 1]) > b:
            tot += 1
    return Fr(tot, fac(k))
check_true("q2(3..6)", [qb(2, k) for k in range(3, 7)] == [Fr(1, 3), Fr(1, 4), Fr(1, 5), Fr(2, 9)])
check("q2(6)", float(Fr(2, 9)), 0.2222, 5e-5)
check("e^-3/2", math.exp(-1.5), 0.2231, 5e-5)
check_true("type 3+3 count 40", cauchy(6, {3: 2}) == 40)

# ten-card swaps: exact law of C_2 for n=10
def c2_law(n):
    # count permutations by number of 2-cycles via Cauchy over partitions
    from sympy.utilities.iterables import partitions
    res = collections.Counter()
    for part in partitions(n):
        res[part.get(2, 0)] += cauchy(n, dict(part))
    return {k: Fr(v, fac(n)) for k, v in res.items()}
law = c2_law(10)
check("P(C2=0) n=10", float(law[0]), 0.60651, 5e-6)
check("P(C2=1) n=10", float(law[1]), 0.30339, 5e-6)
check("e^-1/2", math.exp(-0.5), 0.60653, 5e-6)
check("e^-1/2/2", math.exp(-0.5) / 2, 0.30327, 5e-6)

# cycle of 1 among 4: each length 1/4
from collections import Counter as _C
L1 = _C()
for p in itertools.permutations(range(4)):
    j, L = p[0], 1
    while j != 0:
        j = p[j]; L += 1
    L1[L] += 1
check_true("L1 uniform n=4", all(L1[k] == 6 for k in range(1, 5)))

# coupling example
U1, U2, U3 = 0.37, 0.81, 0.5
check("V2", U2 * (1 - U1), 0.5103, 1e-12)
check("V3", U3 * (1 - U1) * (1 - U2), 0.05985, 1e-12)
check("L1", ceil(10 * U1), 4, 0); check("L2", ceil(6 * U2), 5, 0); check("L3", ceil(1 * U3), 1, 0)
check("diff2", abs(0.5 - 0.5103), 0.0103, 1e-12)
check("diff3", abs(0.1 - 0.05985), 0.04015, 1e-12)

# delay example rho(2.5)
I25 = _quad(lambda v: ln(v - 1) / v, 2, 2.5)[0]
check("int_2^2.5", I25, 0.04661, 5e-6)
check("log 2.5", ln(2.5), 0.91629, 5e-6)
check("rho(2.5)", r(2.5), 0.13032, 5e-6)
area = np.trapezoid(rho[int(1.5 / h):int(2.5 / h) + 1], U[int(1.5 / h):int(2.5 / h) + 1])
check("window area", area, 0.32580, 5e-6)
check("2.5 rho(2.5)", 2.5 * r(2.5), 0.32580, 5e-6)
check("rho(2)", r(2), 0.307, 0.0005)

# six elements, 3-cycles
one3 = 20 * 2 * 4
check("one 3-cycle n=6", one3, 160, 0)
check("E C3 n=6", Fr(160 + 80, 720), Fr(1, 3), 0)
check("pairs of 3-cycles n=6", Fr(80, 720), Fr(1, 9), 0)

# workshop
def count_maxcycle(n, m):
    a = [1] + [0] * n
    for k in range(1, n + 1):
        a[k] = sum(fac(k - 1) // fac(k - j) * a[k - j] for j in range(1, min(m, k) + 1))
    return a[n]
check("n=9 count", count_maxcycle(9, 3), 31068, 0)
check("n=9 prob", Fr(31068, fac(9)), Fr(863, 10080), 0)
check("n=9 prob dec", 863 / 10080, 0.0856, 5e-5)
EN9 = sum(Fr(1, j) for j in range(4, 10))
check("EN n=9", EN9, Fr(2509, 2520), 0)
check("1-EN", float(1 - EN9), 0.0044, 5e-5)
check("1-log3", 1 - ln(3), -0.099, 0.0005)
EN2_9 = sum(Fr(1, j * k) for j in range(4, 10) for k in range(4, 10) if j + k <= 9)
check("E(N)_2 n=9", EN2_9, Fr(13, 80), 0)
check("identity n=9", 1 - EN9 + EN2_9 / 2, Fr(863, 10080), 0)
J3 = _quad(lambda t: ln(3 * (1 - t)) / t, 1 / 3, 2 / 3)[0]
check("pair integral", J3, 0.29444, 5e-6)
check("rho3 by pairs", 1 - ln(3) + J3 / 2, 0.04861, 5e-6)
check("half pair integral", J3 / 2, 0.14722, 5e-6)
check("rho(3) grid", r(3), 0.04861, 5e-6)
# mission n=12
check("n=12", Fr(count_maxcycle(12, 4), fac(12)), Fr(5261, 69300), 0)
EN12 = sum(Fr(1, j) for j in range(5, 13))
check("EN n=12", EN12, Fr(28271, 27720), 0)
EN2_12 = sum(Fr(1, j * k) for j in range(5, 13) for k in range(5, 13) if j + k <= 12)
check("E(N)_2 n=12", EN2_12, Fr(1207, 6300), 0)
check("E(N)_2 n=12 terms", Fr(1, 25) + Fr(2, 30) + Fr(2, 35) + Fr(1, 36), Fr(1207, 6300), 0)
check("identity n=12", 1 - EN12 + EN2_12 / 2, Fr(5261, 69300), 0)
check("n=12 dec", 5261 / 69300, 0.0759, 5e-5)
check_true("1-EN negative at 12", 1 - EN12 < 0)
# bridge
check("swaps 52", 0.5 * 52 * ln(52), 103, 0.5)

# exercises
check_true("fixed points n=4 total 24", 4 * 1 + 2 * 6 + 1 * 8 == 24)
check("gcd count 36", sum(1 for k in range(1, 37) if math.gcd(k, 6) == 1), 12, 0)
check("3^-10 1e4", 3 ** -10 * 1e4, 0.17, 0.005)
check_true("3^-20 1e4 < 3e-6", 3 ** -20 * 1e4 < 3e-6)
Hh = lambda n: sum(Fr(1, j) for j in range(1, n + 1))
check("long cycle n=4", Hh(4) - Hh(2), Fr(7, 12), 0)
check("long cycle n=100", float(Hh(100) - Hh(50)), 0.6882, 5e-5)
check("prisoners", 1 - float(Hh(100) - Hh(50)), 0.3118, 5e-5)
# cycle types of five elements
cnt = collections.Counter(tuple(sorted(perm_cycles(p))) for p in itertools.permutations(range(5)))
check_true("n=5: seven types, counts 24,30,20,20,15,10,1", len(cnt) == 7 and sorted(cnt.values()) == [1, 10, 15, 20, 20, 24, 30])
check("n=5: mean number of 2-cycles", sum(c * t.count(2) for t, c in cnt.items()) / 120, 0.5, 0)

finish()
