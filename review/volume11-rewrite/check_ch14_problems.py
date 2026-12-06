"""Number checks for Chapter 14 (Sums of Random Pieces), the problem chapter of Volume 11."""
import math
from fractions import Fraction as F
import numpy as np
from scipy import integrate, stats
from common import check, check_true, finish

# Lucky tickets (pb:lucky)
digits = np.zeros(28, dtype=np.int64)
for a in range(10):
    for b in range(10):
        for c in range(10):
            digits[a + b + c] += 1
L3 = int((digits ** 2).sum())
check_true("lucky six-digit tickets = 55252", L3 == 55252)
var_x = F(33, 4); m4 = F(1, 5) * sum((j + F(1, 2)) ** 4 for j in range(5))
check_true("E(X-9/2)^4 = 9669/80", m4 == F(9669, 80))
k4 = 2 * (m4 - 3 * var_x ** 2)
check_true("kappa_4 = -9999/60", k4 == F(-9999, 60))
coef = k4 / (8 * (2 * var_x) ** 2)
check_true("correction -101/1320", coef == F(-101, 1320))
main = 1e6 / math.sqrt(99 * math.pi)
check("main term m=3", main, 56703, 1)
corr = main * (1 - 101 / 3960)
check("corrected m=3", corr, 55257, 1)
check_true("corrected within 0.02%", abs(corr - 55252) / 55252 < 2e-4)
Lint = integrate.quad(lambda t: (math.sin(5 * t) / math.sin(t / 2)) ** 6 if t else 1e6, -math.pi, math.pi, limit=400)[0] / (2 * math.pi)
check("integral formula m=3", Lint, 55252, 0.5)

# Twelve uniforms (pb:twelve)
check("E cos W exact", (2 * math.sin(0.5)) ** 12, 0.603968, 5e-7)
check("e^{-1/2}", math.exp(-0.5), 0.606531, 5e-7)
check_true("Lindeberg bound 1/60 holds", abs((2 * math.sin(.5)) ** 12 - math.exp(-.5)) <= 1 / 60)
check("bound (9/5+3)/(24*12)", (9 / 5 + 3) / (24 * 12), 1 / 60, 1e-15)
p4 = 2 * (2 ** 12 - 12) / math.factorial(12)
check("P(|W|>4)", p4, 1.7e-5, 0.05e-5)
# exact: P(S>10) for S sum of 12 uniforms = (Irwin-Hall) sum_k (-1)^k C(12,k)(12-10-k)^12/12!
ih = sum((-1) ** k * math.comb(12, k) * max(0, 2 - k) ** 12 for k in range(13)) / math.factorial(12)
check("P(|W|>4) via Irwin-Hall", 2 * ih, p4, 1e-15)
check("P(|Z|>4)", 2 * stats.norm.sf(4), 6.3e-5, 0.05e-5)

# Fixed points (pb:fixedtv (b))
check("2(1-1/e)", 2 * (1 - math.exp(-1)), 1.26, 0.005)

# Minkowski question mark (pb:minkowski)
def qm(cf):
    s = 0; tot = 0
    for k, a in enumerate(cf, 1):
        s += a; tot += 2 * (-1) ** (k + 1) * 2.0 ** (-s)
    return tot
check("?((sqrt5-1)/2)", qm([1] * 60), 2 / 3, 1e-12)
check("?(sqrt2-1)", qm([2] * 40), 2 / 5, 1e-12)
check("(sqrt5-1)/2", (math.sqrt(5) - 1) / 2, 0.618, 0.0005)
check("sqrt2-1", math.sqrt(2) - 1, 0.414, 0.0005)

# Kac (pb:kaczeros): degree 100 has about three real roots on average
def rho(t, n):
    a = 1 / (1 - t * t) ** 2 - (n + 1) ** 2 * t ** (2 * n) / (1 - t ** (2 * n + 2)) ** 2
    return math.sqrt(max(a, 0)) / math.pi
EN = 4 * integrate.quad(rho, 0, 1, args=(100,), limit=400, points=[0.9, 0.99])[0]
check("E N_100 (Kac integral)", EN, 3.56, 0.005)
rng = np.random.default_rng(1)
cnt = [np.sum(np.abs(np.roots(rng.standard_normal(101)).imag) < 1e-9) for _ in range(2000)]
check("E N_100 (simulation, 2000 polys)", float(np.mean(cnt)), EN, 0.15)

EN2 = lambda n: 4 * integrate.quad(rho, 0, 1, args=(n,), limit=800, points=[1 - 1 / n, 1 - 0.1 / n])[0]
check("E N_n - (2/pi)log n, n=10^5", EN2(10 ** 5) - 2 / math.pi * math.log(1e5), 0.6257, 0.002)
near = [np.mean(np.abs(np.abs(np.roots(rng.standard_normal(51))) - 1) < 0.1) for _ in range(2000)]
check("share of roots within 0.1 of unit circle, n=50", float(np.mean(near)), 0.81, 0.01)

# ---- New numbers of the rewrite (opening, worked examples, workshop, new problems) ----
import itertools
from collections import Counter
dice3 = Counter(sum(t) for t in itertools.product(range(1, 7), repeat=3))
check_true("three dice: 27 ways to make 10", dice3[10] == 27)
g = lambda k: math.exp(-(k - 10.5) ** 2 / (2 * 35 / 4)) / math.sqrt(2 * math.pi * 35 / 4)
check("Gaussian height at 10", g(10), 0.133, 0.0005)
check("Gaussian height at 3", g(3), 0.0054, 0.00005)
check("P(S=3)", 1 / 216, 0.0046, 0.00005)
# seven signs from three coins
T = Counter(sum(math.prod(e[i] for i in S) for r in (1, 2, 3) for S in itertools.combinations(range(3), r))
            for e in itertools.product((1, -1), repeat=3))
check_true("seven signs: T in {7,-1} with 1,7 outcomes", T == Counter({7: 1, -1: 7}))
# tilings of length 4
phi = (1 + 5 ** .5) / 2; q = phi ** -2
check("P(H_4)=5 phi^-4", 5 * phi ** -4, 0.7295, 0.00005)
check("P(H_4) formula", (1 + q ** 5) / (1 + q), 5 * phi ** -4, 1e-12)
# fixed points n=4 and the TV curve
def fixlaw(n):
    D = [1, 0]
    for r in range(2, n + 1): D.append((r - 1) * (D[-1] + D[-2]))
    return [F(math.comb(n, k) * D[n - k], math.factorial(n)) for k in range(n + 1)]
check_true("F_4 law 9,8,6,0,1 of 24", [x * 24 for x in fixlaw(4)] == [9, 8, 6, 0, 1])
tv = lambda n: sum(max(0, float(p) - math.exp(-1) / math.factorial(k)) for k, p in enumerate(fixlaw(n)))
check("TV n=4", tv(4), 0.0995, 0.0001)
check("bound n=4", 16 / 120, 0.133, 0.0005)
check_true("TV below 1e-6 at n=12", tv(12) < 1e-6)
check_true("TV below bound for n<=12", all(tv(n) <= 2 ** n / math.factorial(n + 1) for n in range(1, 13)))
# four signs, cosine
check("cos^4(1/2)", math.cos(.5) ** 4, 0.5931, 0.00005)
check("gap n=4", math.exp(-.5) - math.cos(.5) ** 4, 0.0134, 0.00005)
check("e^-1/2/48", math.exp(-.5) / 48, 0.0126, 0.00005)
check("2 sqrt e", 2 * math.sqrt(math.e), 3.30, 0.005)
check_true("cosine gap ~ e^-1/2/(12n) at n=100", abs((math.exp(-.5) - math.cos(.1) ** 100) * 1200 / math.exp(-.5) - 1) < 0.01)
# dice modulo 7
for n, val in ((2, F(1, 6)), (3, F(5, 36))):
    cnt = sum(1 for t in itertools.product(range(1, 7), repeat=n) if sum(t) % 7 == 0)
    check_true(f"P(7|S_{n})={val}", F(cnt, 6 ** n) == val == F(1, 7) + F(6, 7) * F(-1, 6) ** n)
# golden coincidences and the count D_n
def golden_values(n, lam):
    return Counter(round(sum(e * lam ** k for k, e in enumerate(es, 1)), 9) for es in itertools.product((1, -1), repeat=n))
check_true("six golden signs: 33 values", len(golden_values(6, 1 / phi)) == 33)
check_true("six signs, lambda=1/2 and 1/3: 64 values", len(golden_values(6, .5)) == len(golden_values(6, 1 / 3)) == 64)
fib = [0, 1]
for _ in range(40): fib.append(fib[-1] + fib[-2])
def Dn(n):
    vs = {(0, 0)}
    for k in range(1, n + 1):
        m = n - k; a, b = (1, 0) if m == 0 else (fib[m - 1], fib[m])
        vs = {(x + e * a, y + e * b) for (x, y) in vs for e in (1, -1)}
    return len(vs)
check_true("D_20 = 28656", Dn(20) == 28656)
check("D_20/phi^20", Dn(20) / phi ** 20, 1.89, 0.005)
check_true("D_n < 24 phi^n", all(Dn(n) < 24 * phi ** n for n in range(1, 21)))
check("6(4phi/sqrt5+1)", 6 * (4 * phi / 5 ** .5 + 1), 23.4, 0.05)
# signed sums workshop
def signed(n):
    cnt = {0: 1}
    for k in range(1, n + 1):
        new = {}
        for s, c in cnt.items():
            new[s + k] = new.get(s + k, 0) + c; new[s - k] = new.get(s - k, 0) + c
        cnt = new
    return cnt
check_true("Z(3),Z(4),Z(7),Z(8),Z(11),Z(12)", [signed(n)[0] for n in (3, 4, 7, 8, 11, 12)] == [2, 2, 8, 14, 70, 124])
check_true("Z(24)=187692", signed(24)[0] == 187692)
one = lambda n: 2 ** n / math.sqrt(2 * math.pi * n * (n + 1) * (2 * n + 1) / 6)
check("one-peak guess n=12", one(12), 64.1, 0.05)
check("one-peak guess n=24", one(24), 95616, 1)
check("ratio n=24", 187692 / one(24), 1.96, 0.005)
check("doubled n=12", 2 * one(12), 128.2, 0.05)
check("doubled n=24", 2 * one(24), 191233, 1)
check("error n=12 (%)", 100 * (2 * one(12) / 124 - 1), 3.4, 0.05)
check("error n=24 (%)", 100 * (2 * one(24) / 187692 - 1), 1.9, 0.05)
check_true("mission: 40 choices give 1 for n=10", signed(10)[1] == 40)
check("mission prediction", 2 * 2 ** 10 / math.sqrt(2 * math.pi * 385) * math.exp(-1 / 770), 41.6, 0.05)
# digit differences, m=2 lucky
check_true("670 lucky strings of four digits", sum((10 - abs(j)) ** 2 for j in range(-9, 10)) == 670)
check("m=2 Edgeworth", 1e4 / math.sqrt(66 * math.pi) * (1 - 101 / 2640), 667.9, 0.05)
check_true("series tail: McDiarmid needs m>=1.06e5", 2 * math.exp(-106000 * 1e-4 / 2) <= 0.01 < 2 * math.exp(-105000 * 1e-4 / 2))
# Kac, degree 1 and 2
check("E N_1 (Kac)", 4 * integrate.quad(rho, 0, 1, args=(1,))[0], 1.0, 1e-6)
check("E N_2 (Kac)", 4 * integrate.quad(rho, 0, 1, args=(2,), limit=200)[0], 1.297, 0.0005)

# four residues from two (mod 3)
Zc = Counter(sum(1 for v in (x, y, (x + y) % 3, (x + 2 * y) % 3) if v == 0) for x in range(3) for y in range(3))
check_true("four residues: Z=1 eight times, Z=4 once", Zc == Counter({1: 8, 4: 1}))
pairs_ok = all(Counter(((f(x, y)), g(x, y)) for x in range(3) for y in range(3)) == Counter({(u, v): 1 for u in range(3) for v in range(3)})
               for f, g in itertools.combinations([lambda x, y: x, lambda x, y: y, lambda x, y: (x + y) % 3, lambda x, y: (x + 2 * y) % 3], 2))
check_true("four residues pairwise independent", pairs_ok)
EZ = F(8, 9) + F(4, 9); VZ = F(8, 9) + F(16, 9) - EZ ** 2
check_true("four residues: mean 4/3, variance 8/9 = binomial", EZ == F(4, 3) and VZ == F(8, 9) == 4 * F(1, 3) * F(2, 3))
check_true("binomial(4,1/3) law", [math.comb(4, k) * 2 ** (4 - k) for k in range(5)] == [16, 32, 24, 8, 1])

finish()
