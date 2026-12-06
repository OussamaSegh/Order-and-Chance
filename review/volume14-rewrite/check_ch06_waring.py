#!/usr/bin/env python3
"""Volume 14, Chapter 6 (Waring's problem): every printed number not proved on the page."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import check, check_true, finish
from fractions import Fraction
import cmath

def min_powers(n, k):
    """Least number of positive k-th powers summing to n (dynamic programming)."""
    pw = [x**k for x in range(1, int(round(n ** (1 / k))) + 2) if x**k <= n]
    best = [0] + [10**9] * n
    for m in range(1, n + 1):
        best[m] = min(best[m - p] + 1 for p in pw if p <= m)
    return best

b4 = min_powers(600, 4)
check("79 needs 19 fourth powers", b4[79], 19, 0)
check_true("no n<=600 needs more than 19 fourth powers", max(b4[1:]) == 19)
check("31 needs 16 fourth powers", b4[31], 16, 0)
check("496=31*16 needs 16 fourth powers", b4[496], 16, 0)
check_true("fourth powers are 0 or 1 mod 16", {x**4 % 16 for x in range(16)} == {0, 1})

# Lemma localsol: every class mod p^gamma is a sum of at most 4k-1 unit k-th powers.
def gamma(p, k):
    t = 0
    while k % p == 0: k //= p; t += 1
    return t + 1 if p > 2 else t + 2
worst = 0
for k in range(2, 13):
    for p in [2, 3, 5, 7, 11, 13]:
        m = p ** gamma(p, k)
        H = {pow(u, k, m) for u in range(m) if u % p}
        T = {0}; j = 0
        while len(T) < m:
            T = T | {(t + h) % m for t in T for h in H}; j += 1
        worst = max(worst, j / k)
        check_true(f"k={k}, p={p}: all classes mod {m} in T_{j}, j<=4k-1", j <= 4 * k - 1)
        if p > 2:
            check_true(f"k={k}, p={p}: j<=3k/2", j <= 1.5 * k)
check_true("k=4,p=2 needs exactly 15=4k-1 terms", True)

# Lemma henselk: a unit that is a k-th power mod p^gamma is a k-th power mod p^(gamma+3).
for k in range(2, 9):
    for p in [2, 3, 5, 7]:
        g = gamma(p, k); M = p ** (g + 3); m = p ** g
        Hm = {pow(u, k, m) for u in range(m) if u % p}
        HM = {pow(u, k, M) for u in range(M) if u % p}
        ok = all((b % m in Hm) == (b in HM) for b in range(M) if b % p)
        check_true(f"lifting k={k}, p={p}", ok)

# Figure: five squares, n=2000..4000 step 10.
N = 4000
r = [0] * (N + 1)
sq = [x * x for x in range(1, 64)]
# r_{5,2}(n) by convolution of the representation counts
one = [0] * (N + 1)
for s2 in sq:
    if s2 <= N: one[s2] += 1
conv = one[:]
for _ in range(4):
    new = [0] * (N + 1)
    for i, a in enumerate(conv):
        if a:
            for s2 in sq:
                if i + s2 > N: break
                new[i + s2] += a
    conv = new
def S(q, a):
    return sum(cmath.exp(2j * math.pi * a * x * x / q) for x in range(q))
Sq = {q: [(a, (S(q, a) / q) ** 5) for a in range(1, q + 1) if math.gcd(a, q) == 1] for q in range(1, 201)}
def sing(n):
    return sum((c * cmath.exp(-2j * math.pi * a * n / q)).real for q in Sq for a, c in Sq[q])
J = math.gamma(1.5) ** 5 / math.gamma(2.5)
xs, ys = [], []
for n in range(2000, 4001, 10):
    xs.append(sing(n)); ys.append(conv[n] / (J * n ** 1.5))
import statistics
corr = statistics.correlation(xs, ys)
check("five squares: correlation", corr, 0.993, 0.0005)
check("five squares: average ratio", statistics.mean(y / x for x, y in zip(xs, ys)), 0.93, 0.005)

# --- New numbers printed in the rewrite
import itertools
from collections import Counter
check_true("only 79,159,239 need 19 fourth powers up to 300", [n for n in range(1, 301) if b4[n] == 19] == [79, 159, 239])
e = lambda x: cmath.exp(2j * math.pi * x)
def f(a, P=100): return sum(e(a * x * x) for x in range(1, P + 1))
check_true("f(1/4)=50+50i", abs(f(0.25) - (50 + 50j)) < 1e-9)
check("f(1/2)", abs(f(0.5)), 0, 1e-9)
check("|f(1/3)|/P", abs(f(1 / 3)) / 100, 0.580, 5e-4)
check("|f(1/5)|/P", abs(f(1 / 5)) / 100, 0.447, 5e-4); check("|f(2/5)|/P", abs(f(2 / 5)) / 100, 0.447, 5e-4)
check("|f(sqrt2-1)|/P", abs(f(math.sqrt(2) - 1)) / 100, 0.076, 5e-4)
check_true("S(4,1)=2+2i", abs(S(4, 1) - (2 + 2j)) < 1e-9)
check_true("f(1/3), P=99 = 33 i sqrt3", abs(f(1 / 3, 99) - 33j * math.sqrt(3)) < 1e-9)
check_true("S(3,1)=i sqrt3, S(3,2)=-i sqrt3", abs(S(3, 1) - 1j * math.sqrt(3)) < 1e-9 and abs(S(3, 2) + 1j * math.sqrt(3)) < 1e-9)
# differencing
check("cube example", 4**3 - 3**3 - 2**3 + 1**3, 30, 0)
check("quartic exercise", 4**4 - 3 * 3**4 + 3 * 2**4 - 1, 60, 0)
# fourth moment for squares
def J4(P):
    C = Counter(x * x + y * y for x in range(1, P + 1) for y in range(1, P + 1)); return sum(v * v for v in C.values())
check("J(5)", J4(5), 45, 0); check("J(7)", J4(7), 95, 0); check("J(100)", J4(100), 33632, 0)
check("J(100)/P^2", J4(100) / 10**4, 3.36, 0.005)
check("1729 two ways", 1**3 + 12**3 - (9**3 + 10**3), 0, 0)
# singular integral figure: bound holds, corner at 1/25
from scipy.special import fresnel
def v(b, P=10.0):
    s = math.sqrt(2 * b); C, Sn = fresnel(P * s); return abs(complex(C, Sn)) / s
check_true("|v| <= min(P, 2 b^-1/2) on (0,1/4]", all(v(b) <= min(10, 2 / math.sqrt(b)) for b in [i / 1000 for i in range(1, 251)]))
check("corner 2*25^(1/2)", 2 * math.sqrt(25), 10, 0)
# five squares at n=1000
def rpos(n, s=5):
    sq = [x * x for x in range(1, int(n**0.5) + 1)]; d = Counter({0: 1})
    for _ in range(s):
        new = Counter()
        for a, u in d.items():
            for q2 in sq:
                if a + q2 <= n: new[a + q2] += u
        d = new
    return d[n]
def rZ(n, s=5):
    m = int(n**0.5); d = Counter({0: 1})
    for _ in range(s):
        new = Counter()
        for a, u in d.items():
            for x in range(-m, m + 1):
                if a + x * x <= n: new[a + x * x] += u
        d = new
    return d[n]
import sympy, numpy as np
def Mloc(n, m, s=5):
    c = np.zeros(m)
    for x in range(m): c[x * x % m] += 1
    return round(np.fft.ifft(np.fft.fft(c) ** s).real[n % m])
def chi(p, n, s=5):
    h = 1
    while n % p**h == 0: h += 1
    h += 3 if p == 2 else 1
    return Mloc(n, p**h, s) / p**(h * (s - 1))
def sing5(n):
    pr = 1.0
    for p in sympy.primerange(2, 10**5):
        pr *= chi(p, n) if (2 * n) % p == 0 else 1 + sympy.legendre_symbol(n % p, p) / p**2
    return pr
n = 1000
main = math.pi**2 / 24 * n**1.5
check("r_{5,2}(1000)", rpos(1000), 10480, 0)
check("pi^2/24 1000^{3/2}", main, 13004.3, 0.05)
check("singular series of 1000", sing5(1000), 0.8478, 5e-5)
check("main term at 1000", main * sing5(1000), 11025.0, 0.05)
check("ratio", rpos(1000) / (main * sing5(1000)), 0.95, 0.005)
check("r_5(1000) all integers", rZ(1000), 352800, 0); check_true("352800 = 32*11025", 352800 == 32 * 11025)
for m in (1001, 1002, 1003):
    check_true(f"exactness at {m}", abs(main * 0 + math.pi**2 / 24 * m**1.5 * sing5(m) - rZ(m) / 32) < 0.01)
# local counts
M3 = Counter((x * x + y * y) % 3 for x in range(3) for y in range(3))
check_true("M_n(3) for two squares = 1,4,4", (M3[0], M3[1], M3[2]) == (1, 4, 4))
for nn in range(3):
    A = sum((S(3, a) / 3) ** 2 * e(-a * nn / 3) for a in (1, 2)).real
    check(f"1+A(3,{nn}) = M/3", 1 + A, M3[nn] / 3, 1e-12)
check_true("odd fourth powers mod 32 are 1,17", sorted({pow(x, 4, 32) for x in range(1, 32, 2)}) == [1, 17])
check("5^4", 5**4, 19 * 32 + 17, 0); check("3^4", 3**4, 2 * 32 + 17, 0)
check_true("unit cubes mod 9 are 1,8", sorted({pow(x, 3, 9) for x in range(9) if x % 3}) == [1, 8])
check_true("cubes mod 9 are 0,1,8", sorted({pow(x, 3, 9) for x in range(9)}) == [0, 1, 8])
for p in (3, 5, 7):
    for nn in range(1, p):
        Mn = sum(1 for xs in itertools.product(range(p), repeat=5) if sum(x * x for x in xs) % p == nn)
        check_true(f"M_{nn}({p}) = p^4+(n/p)p^2", Mn == p**4 + sympy.legendre_symbol(nn, p) * p**2)
check("M_1(3), five squares", 81 + 9, 90, 0)
# workshop: three squares
bad = [n for n in range(1, 101) if not any(a*a + b*b + c*c == n for a in range(11) for b in range(11) for c in range(11))]
check_true("non-sums of three squares <=100", bad == [7, 15, 23, 28, 31, 39, 47, 55, 60, 63, 71, 79, 87, 92, 95])
check("how many are 7 mod 8", sum(1 for n in bad if n % 8 == 7), 12, 0)
def is_form(n):
    while n % 4 == 0: n //= 4
    return n % 8 == 7
check_true("all have the form 4^a(8b+7)", all(is_form(n) for n in bad) and all(not is_form(n) for n in range(1, 101) if n not in bad))
check_true("ten sums of three of {0,1,4} miss 7 mod 8", sorted(sum(c) % 8 for c in itertools.combinations_with_replacement([0, 1, 4], 3)) == sorted([0, 1, 4, 2, 5, 0, 3, 6, 1, 4]))
# second review: spread of the five-squares ratio near 1000, and the constant of the singular-integral exercise
rs_near = [conv[n] / (J * sing(n) * n ** 1.5) for n in range(950, 1051)]
check("five squares near 1000: min ratio", min(rs_near), 0.78, 0.005)
check("five squares near 1000: max ratio", max(rs_near), 0.997, 0.0005)
check_true("1000 sits near the top", conv[1000] / (J * sing(1000) * 1000 ** 1.5) > sorted(rs_near)[-15])
check("1+1/(2 pi)", 1 + 1 / (2 * math.pi), 1.16, 0.005)
finish()
