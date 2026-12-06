#!/usr/bin/env python3
"""Volume 14, Chapter 5 (exponential sums over primes): figure data."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import check, check_true, finish, primes_upto
import numpy as np

# --- Figure: |S(alpha)|/psi(N), N = 10^5, bars = max over windows of width 1/4000
N = 10**5
P = primes_upto(N)
ns, lam = [], []
for p in P:
    q = int(p)
    while q <= N:
        ns.append(q); lam.append(math.log(int(p))); q *= int(p)
ns = np.array(ns, dtype=float); lam = np.array(lam)
psi = lam.sum()
def peak(a, q):
    # bar containing a/q: window [k/4000, (k+1)/4000]
    k = math.floor(4000 * a / q - 1e-12) if a / q == 0.5 else math.floor(4000 * a / q)
    al = np.linspace(k / 4000, (k + 1) / 4000, 801)
    vals = np.abs(np.exp(2j * np.pi * np.outer(al, ns)) @ lam)
    return vals.max() / psi
for (a, q), v, tol in [((1, 2), 0.9998, 1e-4), ((1, 3), 0.499, 0.001), ((1, 6), 0.499, 0.001),
                       ((1, 5), 0.250, 0.001), ((2, 5), 0.250, 0.001), ((1, 10), 0.250, 0.001),
                       ((3, 10), 0.250, 0.001), ((1, 7), 0.168, 0.001), ((1, 11), 0.10, 0.005)]:
    check(f"peak at {a}/{q}", peak(a, q), v, tol)
for a, q in [(1, 4), (1, 8), (1, 9)]:
    check_true(f"no peak at {a}/{q} ({peak(a, q):.4f})", peak(a, q) < 0.02)

# --- Figure: Kloosterman sums for p = 100003 via one FFT
p = 100003
check_true("p prime", int(primes_upto(p)[-1]) == p)
b = np.arange(1, p)
inv = np.array([pow(int(x), p - 2, p) for x in b])
A = np.zeros(p, dtype=complex)
A[b] = np.exp(2j * np.pi * inv / p)          # A(b) = e(b^{-1}/p)
K = (np.fft.ifft(A) * p).real[1:]            # K(n) = sum_b A(b) e(nb/p), n = 1..p-1
# spot check one value directly
n0 = 12345
direct = sum(math.cos(2 * math.pi * ((x + n0 * pow(x, p - 2, p)) % p) / p) for x in range(1, p))
check("K(12345) FFT vs direct", K[n0 - 1], direct, 1e-6)
check("number of sums", len(K), 100002, 0)
check("max K/(2 sqrt p)", np.abs(K).max() / (2 * math.sqrt(p)), 0.99988, 5e-6)
check("second moment", np.mean(K**2) / p, 1.0000, 5e-5)
check("fourth moment", np.mean(K**4) / p**2, 2.0000, 5e-5)

# --- New numbers printed in the rewrite (opening, examples, workshop, exercises)
import cmath, itertools
from collections import Counter
from fractions import Fraction
ee = lambda t: cmath.exp(2j * math.pi * t)
r2 = math.sqrt(2)
P100 = [int(p) for p in primes_upto(100)]
check("primes below 100", len(P100), 25, 0)
check("{2 sqrt2}", (2 * r2) % 1, 0.828, 5e-4); check("{3 sqrt2}", (3 * r2) % 1, 0.243, 5e-4)
check("{5 sqrt2}", (5 * r2) % 1, 0.071, 5e-4); check("{7 sqrt2}", (7 * r2) % 1, 0.899, 5e-4)
check("primes <100 in left half", sum((p * r2) % 1 < 0.5 for p in P100), 13, 0)
fr = (P * r2) % 1
h, _ = np.histogram(fr, bins=20, range=(0, 1))
check("pi(10^5)", len(P), 9592, 0); check("even share", len(P) / 20, 479.6, 1e-9)
check("fullest box", h.max(), 495, 0); check("emptiest box", h.min(), 456, 0)
check_true("all boxes within 5% of 479.6", abs(h - 479.6).max() / 479.6 < 0.05)
# Dirichlet example
boxes = [int(((j * r2) % 1) * 11) for j in range(11)]
check_true("box 0 holds j=0 and j=5 only", [j for j in range(11) if boxes[j] == 0] == [0, 5])
check_true("box 9 holds j=2 and j=7 only", [j for j in range(11) if boxes[j] == 9] == [2, 7])
check("5 sqrt2 - 7", 5 * r2 - 7, 0.0711, 5e-5); check("|sqrt2-7/5|", abs(r2 - 1.4), 0.0142, 5e-5)
# sums of minima
dist = lambda r, q: Fraction(min(r % q, q - r % q), q)
check_true("sum 1/||2m/7|| = 77/3", sum(1 / dist(2 * m, 7) for m in range(1, 7)) == Fraction(77, 3))
check_true("sum 1/||3m/11|| = 1507/30", sum(1 / dist(3 * m, 11) for m in range(1, 11)) == Fraction(1507, 30))
for q in (4, 6, 8, 10, 12):
    H = sum(Fraction(1, k) for k in range(1, q // 2))
    check_true(f"even q={q}: sum = 2qH+2", sum(1 / dist(m, q) for m in range(1, q)) == 2 * q * H + 2)
# S(alpha) at fractions, N = 10^5
def Sval(a, q): return (lam * np.exp(2j * np.pi * a * ns / q)).sum() / psi
check("psi(10^5)", psi, 100051.6, 0.05)
check("S(1/2)/psi", Sval(1, 2).real, -0.99978, 5e-6)
check("S(1/3)/psi", Sval(1, 3).real, -0.4998, 5e-5)
check("|S(1/4)|/psi", abs(Sval(1, 4)), 0.0010, 5e-5)
check("|S(1/9)|/psi", abs(Sval(1, 9)), 0.0011, 5e-5)
check("|S(1/15)|/psi", abs(Sval(1, 15)), 0.126, 5e-4)
# threshold of the log factor
from scipy.optimize import brentq
L0 = brentq(lambda x: x / 5 - 5 * math.log(x), 10, 1000)
check("crossover log N", L0, 119.6, 0.05); check("crossover N about 10^52 (exponent)", L0 / math.log(10), 52, 0.1)
check("(log 10^10)^5", math.log(1e10) ** 5, 6.5e6, 0.05e6)
for e10, L, lhs, rhs in [(50, 115.13, 23.73, 23.03), (53, 122.04, 24.02, 24.41)]:
    LL = e10 * math.log(10)
    check(f"log 10^{e10}", LL, L, 0.005); check(f"5 log L at 10^{e10}", 5 * math.log(LL), lhs, 0.005)
    check(f"L/5 at 10^{e10}", LL / 5, rhs, 0.005)
# Ramanujan sums
def cq(q): return sum(ee(r / q) for r in range(1, q + 1) if math.gcd(r, q) == 1).real
check("c_6(1)", cq(6), 1, 1e-12); check("c_12(1)", cq(12), 0, 1e-12); check("c_5(1)", cq(5), -1, 1e-12)
# mean value counts
def J(s, k, N):
    C = Counter(tuple(sum(x**j for x in xs) for j in range(1, k + 1)) for xs in itertools.product(range(1, N + 1), repeat=s))
    return sum(v * v for v in C.values())
check("J_{2,2}(3)", J(2, 2, 3), 15, 0)
check_true("J_{2,2}(N)=2N^2-N, N<=8", all(J(2, 2, N) == 2 * N * N - N for N in range(1, 9)))
check_true("J_{2,1}(N)=(2N^3+N)/3, N<=10", all(3 * J(2, 1, N) == 2 * N**3 + N for N in range(1, 11)))
check("J_{3,2}(20)", J(3, 2, 20), 56504, 0); check("J_{3,2}(20)/20^3", J(3, 2, 20) / 8000, 7.1, 0.05)
check_true("(1,5,6) vs (2,3,7)", (1 + 5 + 6, 1 + 25 + 36) == (2 + 3 + 7, 4 + 9 + 49) == (12, 62))
# Kloosterman sums mod 7
p7 = 7
K7 = [sum(ee((x + n * pow(x, 5, 7)) / 7) for x in range(1, 7)) for n in range(1, 7)]
for v, pr in zip(K7, [2.049, -2.357, -1.604, -2.692, 4.494, 1.110]):
    check("K(1,n;7)", v.real, pr, 5e-4); check_true("real", abs(v.imag) < 1e-12)
check("sum K^2 mod 7", sum(v.real**2 for v in K7), 41, 1e-9)
check("sum K^4 mod 7", sum(v.real**4 for v in K7), 517, 1e-8)
c1, c2, c3 = (2 * math.cos(2 * math.pi * j / 7) for j in (1, 2, 3))
check("c1", c1, 1.2470, 5e-5); check("c2", c2, -0.4450, 5e-5); check("c3", c3, -1.8019, 5e-5)
check("K(1)=2c1+c2", 2 * c1 + c2, K7[0].real, 1e-12); check("K(5)=2+2c1", 2 + 2 * c1, K7[4].real, 1e-12)
check("moment bound p=7", 2**0.25 * 7**0.75, 5.12, 0.005); check("Weil p=7", 2 * math.sqrt(7), 5.29, 0.005)
# Salie sum mod 5
leg = lambda x: 1 if pow(x, 2, 5) in (1, 4) and x % 5 else -1
S115 = sum((1 if x in (1, 4) else -1) * ee((x + pow(x, 3, 5)) / 5) for x in range(1, 5))
check("S(1,1;5)", S115.real, -(5 + math.sqrt(5)) / 2, 1e-12); check("S(1,1;5) decimal", S115.real, -3.618, 5e-4)
g5 = sum((1 if x in (1, 4) else -1) * ee(x / 5) for x in range(1, 5))
check("g_5", g5.real, math.sqrt(5), 1e-12)
# workshop: inverses in a box
def box(p, H): return sum(1 for x in range(1, H + 1) if pow(x, p - 2, p) <= H)
check("p=7, [1,3]", box(7, 3), 1, 0); check("p=101, [1,50]", box(101, 50), 27, 0)
check("p=101, [1,20]", box(101, 20), 5, 0); check("p=11, [1,5]", box(11, 5), 3, 0)
check("2500/101", 2500 / 101, 24.75, 0.005); check("400/101", 400 / 101, 3.96, 0.005)
check_true("inverses mod 11", [pow(x, 9, 11) for x in range(1, 11)] == [1, 6, 4, 3, 9, 2, 8, 7, 5, 10])
check("workshop bound p=11", 2**0.25 * 11**0.75 * (1 + math.log(11))**2, 83, 0.5)
finish()
