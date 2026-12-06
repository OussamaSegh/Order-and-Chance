#!/usr/bin/env python3
"""Volume 14, Chapter 13 (Gowers norms, Green-Tao): prime progressions up to 3*10^5."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import check, check_true, finish, primes_upto
import numpy as np

N = 3 * 10**5
isp = np.zeros(N + 1, dtype=bool); isp[primes_upto(N)] = True
il = np.zeros(N + 1); il[2:] = 1 / np.log(np.arange(2, N + 1))
def S(k):
    s = 1.0
    for p in primes_upto(10**6):
        p = int(p)
        s *= (p - 1) * (1 + max(p - k, 0)) / (p * p * (1 - 1 / p) ** k)
    return s
for k, cnt, rat in [(3, 19024997, 0.991), (4, 2352329, 0.988), (5, 219305, 0.978)]:
    c = 0; w = 0.0
    for d in range(1, (N - 2) // (k - 1) + 1):
        L = N - (k - 1) * d - 1          # x = 2 .. N-(k-1)d
        m = isp[2:2 + L].copy(); v = il[2:2 + L].copy()
        for i in range(1, k):
            m &= isp[2 + i * d:2 + i * d + L]; v *= il[2 + i * d:2 + i * d + L]
        c += int(m.sum()); w += float(v.sum())
    check(f"{k}-APs of primes up to 3e5", c, cnt, 0)
    check(f"ratio k={k}", c / (S(k) * w), rat, 0.0006)
check_true("Green 27 and Tao 28 on 9 April 2004", (2004 - 1977 - (0 if (4, 9) >= (2, 27) else 1)) == 27 and (2004 - 1975 - (0 if (4, 9) >= (7, 17) else 1)) == 28)
# ---- numbers added in the Volume 1 style rewrite ----
import itertools, cmath
from fractions import Fraction as Fr
def energy(A, n):
    return sum(1 for a, b, c, d in itertools.product(A, repeat=4) if (a + b - c - d) % n == 0)
def fhat(A, xi, n): return sum(cmath.exp(-2j * math.pi * a * xi / n) for a in A) / n
A7, B7 = [1, 2, 4], [0, 1, 2]
check("E({1,2,4}) mod 7", energy(A7, 7), 15, 0)
check("E({0,1,2}) mod 7", energy(B7, 7), 19, 0)
cube = lambda A: sum(1 for x, h1, h2 in itertools.product(range(7), repeat=3)
                     if {x % 7, (x + h1) % 7, (x + h2) % 7, (x + h1 + h2) % 7} <= set(A))
check("parallelograms in A", cube(A7), 15, 0); check("parallelograms in B", cube(B7), 19, 0)
check("flat parallelograms 9+9-3", 9 + 9 - 3, 15, 0)
check("15/343", 15 / 343, 0.044, 0.0005); check("19/343", 19 / 343, 0.055, 0.0005); check("81/2401", 81 / 2401, 0.034, 0.0005)
check("(15/343)^(1/4)", (15 / 343) ** 0.25, 0.457, 0.0005)
check_true("|hat 1_A(xi)| = sqrt2/7 for xi != 0", all(abs(abs(fhat(A7, x, 7)) - math.sqrt(2) / 7) < 1e-12 for x in range(1, 7)))
check("sqrt2/7", math.sqrt(2) / 7, 0.202, 0.0005)
check("sum |hat 1_A|^4 * 343", 343 * sum(abs(fhat(A7, x, 7)) ** 4 for x in range(7)), 15, 1e-9)
check("sum |hat 1_B|^4 * 343", 343 * sum(abs(fhat(B7, x, 7)) ** 4 for x in range(7)), 19, 1e-9)
check("|hat 1_B(1)|", abs(fhat(B7, 1, 7)), 0.321, 0.0005)
check("sin(3pi/7)/(7 sin(pi/7))", math.sin(3 * math.pi / 7) / (7 * math.sin(math.pi / 7)), 0.321, 0.0005)
check_true("differences a-b, a != b in {1,2,4} hit each nonzero residue once",
           sorted((a - b) % 7 for a in A7 for b in A7 if a != b) == [1, 2, 3, 4, 5, 6])
# level set mod 1009
M = 1009; xs = np.arange(M); r = (xs * xs) % M; r = np.where(r > M // 2, r - M, r)
L = (np.abs(r) <= 100).astype(np.int64); al = L.sum() / M
check("|A| level set", int(L.sum()), 221, 0); check("alpha", al, 0.219, 0.0005)
check("max Fourier coefficient", float((np.abs(np.fft.fft(L)) / M)[1:].max()), 0.037, 0.0005)
c3 = c4 = 0
for d in range(1, M):
    s3 = L * np.roll(L, -d) * np.roll(L, -2 * d); c3 += int(s3.sum()); c4 += int((s3 * np.roll(L, -3 * d)).sum())
check("3-APs in level set", c3, 11484, 0); check("4-APs in level set", c4, 4552, 0)
check("alpha^3 N(N-1)", al ** 3 * M * (M - 1), 10687, 0.5); check("alpha^4 N(N-1)", al ** 4 * M * (M - 1), 2341, 0.5)
rng = np.random.default_rng(1); Rset = np.zeros(M, dtype=np.int64); Rset[rng.choice(M, 221, replace=False)] = 1
check("random set of 221: max Fourier coefficient", float((np.abs(np.fft.fft(Rset)) / M)[1:].max()), 0.037, 0.0005)
# W-trick with W = 6 up to 10^6
X = 10**6; lam = np.zeros(X + 1)
for p in primes_upto(X):
    q = int(p)
    while q <= X: lam[q] += math.log(p); q *= int(p)
tot = lam.sum()
check("share n = 1 mod 6 (%)", 100 * lam[1::6].sum() / tot, 50.03, 0.005)
check("share n = 5 mod 6 (%)", 100 * lam[5::6].sum() / tot, 49.96, 0.005)
m = np.arange(1, (X - 1) // 6 + 1); W6 = lam[6 * m + 1] / 3; T6 = W6.sum()
check("m range", len(m), 166666, 0); check("mean of Lambda_{1,6}", T6 / len(m), 1.0003, 0.00005)
for pp, vals in [(2, [49.98, 50.02]), (3, [33.30, 33.39, 33.31])]:
    for c, v in enumerate(vals):
        check(f"share m = {c} mod {pp} (%)", 100 * W6[(m % pp) == c].sum() / T6, v, 0.005)
check_true("class m = 4 mod 5 holds only powers of 5 (25, 625, ...)", all(int(6 * mm + 1) in (5**2, 5**4, 5**6, 5**8) for mm in m[((m % 5) == 4) & (W6 > 0)]))
# Lambda_R with R = 10
from sympy import divisors, mobius, isprime
LR = lambda n, R=10: sum(int(mobius(d)) * math.log(R / d) for d in divisors(n) if d <= R)
check("Lambda_10(97)", LR(97), math.log(10), 1e-12); check("Lambda_10(121)", LR(121), math.log(10), 1e-12)
check("Lambda_10(91)", LR(91), math.log(7), 1e-12); check("Lambda_10(120)", LR(120), -math.log(2), 1e-12)
check("log 10", math.log(10), 2.303, 0.0005)
check("Lambda_10(128)^2/log 10", LR(128) ** 2 / math.log(10), 0.209, 0.0005)
check_true("figure c13-majorant: bar heights", all(abs(LR(n) ** 2 / math.log(10) * 0.9 - h) < 0.002 for n, h in
           [(91, 1.480), (92, 0.188), (95, 1.012), (97, 2.072), (98, 0.044), (105, 0.001), (121, 2.072)]))
# local factors and singular series
fac = lambda p, k: Fr((p - 1) * (1 + max(p - k, 0)), p * p) / Fr(p - 1, p) ** k
check_true("k=4 local factors 4, 9/8, 25/32", [fac(2, 4), fac(3, 4), fac(5, 4)] == [4, Fr(9, 8), Fr(25, 32)])
check_true("k=4 probabilities 1/4, 2/9, 8/25", [Fr(sum(1 for x in range(p) for d in range(p) if all((x + i * d) % p for i in range(4))), p * p)
           for p in (2, 3, 5)] == [Fr(1, 4), Fr(2, 9), Fr(8, 25)])
for k, v in [(3, 1.320), (4, 2.858), (5, 4.151)]:
    check(f"S_{k}", S(k), v, 0.0006)
# workshop
check_true("3,5,7 only prime triple with step 2 below 10^4", [p for p in range(2, 10**4) if isprime(p) and isprime(p + 2) and isprime(p + 4)] == [3])
def first_ap(k, lim):
    for last in range(2, lim):
        if isprime(last):
            for d in range(1, last // (k - 1) + 1):
                x = last - (k - 1) * d
                if x >= 2 and all(isprime(x + i * d) for i in range(k)): return (x, d)
check_true("first 6-AP of primes: 7 step 30", first_ap(6, 2000) == (7, 30))
check_true("first 7-AP of primes: 7 step 150", first_ap(7, 2000) == (7, 150))
check_true("7+150i mod 7", [(7 + 150 * i) % 7 for i in range(7)] == [0, 3, 6, 2, 5, 1, 4])
check("23 primorial", math.prod(int(p) for p in primes_upto(23)), 223092870, 0)
check_true("phi(W)/W for 6, 30, 210", [Fr(1, 3), Fr(4, 15), Fr(8, 35)] == [math.prod(Fr(p - 1, p) for p in ps) for ps in ([2, 3], [2, 3, 5], [2, 3, 5, 7])])
# cubic phase U^3 norm, brute force for N = 7
for n in (5, 7):
    tot3 = sum(cmath.exp(2j * math.pi * sum((-1) ** (a + b + c) * (x + a * h1 + b * h2 + c * h3) ** 3 for a in (0, 1) for b in (0, 1) for c in (0, 1)) / n)
               for x, h1, h2, h3 in itertools.product(range(n), repeat=4)) / n ** 4
    check(f"||e(x^3/{n})||_U3^8", tot3.real, (2 * n - 1) / n ** 2, 1e-9)
check("E(A) >= 81/7", 81 / 7, 11.6, 0.05)
# zeros checked up to height 3e12
T = 3e12
check_true("N(3e12) > 10^13", T / (2 * math.pi) * math.log(T / (2 * math.pi * math.e)) > 1e13)
finish()
