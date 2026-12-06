#!/usr/bin/env python3
"""Volume 14, Chapter 3 (sieves): figure data and constants."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import check, check_true, finish, primes_upto
import numpy as np
from mpmath import mp, mpf, euler, log as mlog
mp.dps = 20
# --- Figure rough: Phi(x,z)/(x prod(1-1/p)) for x=10^7 and prime z <= sqrt x
x = 10**7
P = primes_upto(x)
spf = np.zeros(x + 1, dtype=np.int32)   # smallest prime factor
for p in P[P <= int(x**0.5)][::-1]:
    spf[p::p] = p
spf[spf == 0] = np.arange(x + 1)[spf == 0]   # primes (and 0,1)
s = spf[2:]
srt = np.sort(s)
pts = []
prod = 1.0
for z in P[P <= int(x**0.5)]:
    prod *= 1 - 1 / z
    phi = 1 + (len(srt) - np.searchsorted(srt, z, side='right'))  # n=1 plus n>=2 with spf > z
    pts.append((math.log(x) / math.log(z), phi / (x * prod)))
u2 = [pts[-1][1]]  # largest prime z <= sqrt x, u = 2.002
check("ratio at u=2", u2[0], 0.954, 0.0005)
dip = min(r for u, r in pts if 2 <= u <= 2.3)
check("dip near u=2.1", dip, 0.935, 0.0015)
check_true("dip location near 2.1", any(abs(u - 2.1) < 0.06 and r == dip for u, r in pts))
peak = max(r for u, r in pts if 2.5 <= u <= 3.5)
check("overshoot near u=3", peak, 1.005, 0.0015)
check_true("within 3e-4 of 1 from u=3.5", all(abs(r - 1) < 3e-4 for u, r in pts if u >= 3.5))
check("e^gamma/2", float(mp.e ** euler / 2), 0.89, 0.005)
# --- twin constant
C2 = 1.0
for p in P[1:200000]:
    C2 *= 1 - 1 / (p - 1) ** 2
check("C_2", C2, 0.6601618, 2e-7)
# --- Artin's constant and primitive root proportions at 10^7
A = 1.0
for p in P[:200000]:
    A *= 1 - 1 / (p * (p - 1))
check("Artin A", A, 0.3739558, 2e-7)
check("20/19 A", 20 / 19 * A, 0.39364, 1e-5)
def is_primroot(a, p, fac):
    return all(pow(a, (p - 1) // q, p) != 1 for q in fac)
cnt = {2: 0, 3: 0, 5: 0, 10: 0}; tot = {a: 0 for a in cnt}
for p in P:
    p = int(p)
    m = p - 1; fac = set()
    while m > 1:
        q = int(spf[m]); fac.add(q); m //= q
    for a in cnt:
        if p % a == 0 or (a == 10 and p in (2, 5)): continue
        tot[a] += 1
        if is_primroot(a, p, fac): cnt[a] += 1
for a, v in zip([2, 3, 5, 10], [0.37391, 0.37411, 0.39394, 0.37449]):
    check(f"primitive root {a} proportion at 1e7", cnt[a] / len(P), v, 6e-6)
# --- rewrite: numbers printed in the new examples, workshop, bridge and exercises
from itertools import combinations
from fractions import Fraction
def trunc(xx, ps, r):
    return sum((-1)**k * (xx // math.prod(c)) for k in range(r + 1) for c in combinations(ps, k))
check_true("Brun truncations x=100", [trunc(100, [2, 3, 5, 7], r) for r in range(5)] == [100, -17, 28, 22, 22])
check_true("Brun truncations x=1000", [trunc(1000, [2, 3, 5, 7], r) for r in range(5)] == [1000, -175, 303, 224, 228])
check_true("Bonferroni 210 partial sums", [sum((-1)**j * math.comb(4, j) for j in range(r + 1)) for r in range(5)] == [1, -3, 3, -1, 0])
tg = [sum(Fraction((-1)**k, math.prod(c)) for k in range(r + 1) for c in combinations([2, 3, 5, 7], k)) for r in range(5)]
check_true("averaged truncations", tg == [1, Fraction(-37, 210), Fraction(32, 105), Fraction(47, 210), Fraction(48, 210)])
for r, v in enumerate([1.176, 0.481, 0.081, 0.005]):
    check(f"next layer r={r}", float(sum(Fraction(1, math.prod(c)) for c in combinations([2, 3, 5, 7], r + 1))), v, 6e-4)
# rough numbers table at 10^6
xs = 10**6
srt6 = np.sort(spf[2:xs + 1])
for z, ph, pr, ra in [(7, 228571, 228571.4, 1.0000), (31, 152840, 152852.2, 0.9999), (101, 119564, 119126.0, 1.0037),
                      (211, 102159, 103402.2, 0.9880), (997, 78331, 80965.3, 0.9675)]:
    phi = 1 + len(srt6) - np.searchsorted(srt6, z, side='right')
    pp = xs * np.prod([1 - 1 / p for p in P[P <= z]])
    check_true(f"Phi(1e6,{z})", phi == ph); check(f"prediction z={z}", pp, pr, 0.06); check(f"ratio z={z}", phi / pp, ra, 6e-5)
# Moebius and Liouville sums
N6 = 10**6
mu = np.ones(N6 + 1, dtype=np.int8); lam = np.ones(N6 + 1, dtype=np.int8)
for p in P[P <= N6]:
    mu[p::p] *= -1; mu[p * p::p * p] = 0
    pk = p
    while pk <= N6:
        lam[pk::pk] *= -1; pk *= p
Mc = np.cumsum(mu[1:].astype(np.int64)); Lc = np.cumsum(lam[1:].astype(np.int64))
check_true("M(100)=1, L(100)=-2, L(50)=-6", (Mc[99], Lc[99], Lc[49]) == (1, -2, -6))
check_true("M(1e4)=-23, M(1e6)=212", (Mc[9999], Mc[N6 - 1]) == (-23, 212))
check_true("L(1e4)=-94, L(1e6)=-530", (Lc[9999], Lc[N6 - 1]) == (-94, -530))
check_true("L(y)<=0 for 2<=y<=1e4", Lc[1:10000].max() <= 0)
check_true("49 / 51 split", (int((lam[1:101] == 1).sum()), int((lam[1:101] == -1).sum())) == (49, 51))
check_true("multiples in A+", [int(((lam[1:101] == 1) & (np.arange(1, 101) % d == 0)).sum()) for d in (2, 3, 5, 7)] == [28, 19, 12, 8])
check_true("multiples in A-", [int(((lam[1:101] == -1) & (np.arange(1, 101) % d == 0)).sum()) for d in (2, 3, 5, 7)] == [22, 14, 8, 6])
check_true("L(100) via Moebius", sum(int(Mc[int(100 // m**2) - 1]) for m in range(1, 11)) == -2)
# primitive roots and Kummer examples
pr2 = [int(p) for p in P if 2 < p < 100 and all(pow(2, (int(p) - 1) // q, int(p)) != 1 for q in set(map(int, __import__('sympy').primefactors(int(p) - 1))))]
check_true("2 primitive root below 100", pr2 == [3, 5, 11, 13, 19, 29, 37, 53, 59, 61, 67, 83])
check_true("2 square mod p<50", [int(p) for p in P if 2 < p < 50 and pow(2, (int(p) - 1) // 2, int(p)) == 1] == [7, 17, 23, 31, 41, 47])
check_true("split in K_3 below 100", [int(p) for p in P if 3 < p < 100 and p % 3 == 1 and pow(2, (int(p) - 1) // 3, int(p)) == 1] == [31, 43])
a = 1.0; parts = []
for q in (2, 3, 5, 7):
    a *= 1 - 1 / (q * (q - 1)); parts.append(a)
for v, w in zip(parts[1:], [0.4167, 0.3958, 0.3864]): check("Artin partial product", v, w, 5e-5)
# workshop
from sympy import isprime, factorint
def surv(z, h, N=1000):
    ps = [int(p) for p in P if p <= z]
    return [n for n in range(1, N + 1) if all(n % p and (n + h) % p for p in ps)]
check_true("35 twin pairs below 1000", sum(1 for p in P if p <= 1000 and isprime(int(p) + 2)) == 35)
check_true("30 survivors at z=31", len(surv(31, 2)) == 30)
check("guess at z=31", 1000 * 0.5 * np.prod([1 - 2 / p for p in P[(P > 2) & (P <= 31)]]), 31.05, 0.005)
check_true("2*3^10", 2 * 3**10 == 118098)
s5 = surv(5, 2); tw = [n for n in s5 if isprime(n) and isprime(n + 2)]
one = [n for n in s5 if isprime(n) != isprime(n + 2) and sum(factorint(n).values()) + sum(factorint(n + 2).values()) == 3]
check_true("99 = 33 + 52 + 14", (len(s5), len(tw), len(one)) == (99, 33, 52))
check_true("n(n+4): 100 survivors", len(surv(5, 4)) == 100)
check_true("n(n+6): 200 survivors", len(surv(5, 6)) == 200)
check_true("74 and 35 below 1000", sum(1 for p in P if p <= 1000 and isprime(int(p) + 6)) == 74)
Pset = set(P[P < 10**6 + 7].tolist())
check_true("16386 and 8169 below 1e6", (sum(1 for p in P if p < 10**6 and int(p) + 6 in Pset), sum(1 for p in P if p < 10**6 and int(p) + 2 in Pset)) == (16386, 8169))
# bridge: sum over q <= sqrt(1e7) of max |theta(x;q,a) - x/phi(q)|
w = np.log(P.astype(float)); tot = 0.0; triv = 0.0
for q in range(1, int(x**0.5) + 1):
    c = np.bincount(P % q, weights=w, minlength=q)
    units = np.array([b for b in range(q) if math.gcd(b, q) == 1]); ph = len(units)
    tot += np.max(np.abs(c[units] - x / ph)); triv += x / ph
check_true("3162 moduli", int(x**0.5) == 3162)
check("BV sum at 1e7", tot / x, 0.26, 0.005); check("trivial sum at 1e7", triv / x, 15.6, 0.05)
finish()
