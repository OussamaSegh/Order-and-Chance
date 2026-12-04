#!/usr/bin/env python3
"""Volume 7, Chapter 7 (Measures): fat Cantor set, fourth-moment count, the digits of 1/5 and the dealt numbers, quantiles; and the rewrite's worked examples (rational cover, generated sigma-algebras, a three-point outer measure, boxes, a die, quantiles, the digits of sqrt 2 - 1, the digit 7)."""
from fractions import Fraction as F
from itertools import product
import math
from common import check, check_true, finish
check_true("removed length is 1/2", abs(sum(2**(n - 1) * 4.0**-n for n in range(1, 60)) - 0.5) < 1e-15)
l = F(1)
for n in range(1, 25):
    l2 = (l - F(1, 4**n)) / 2
    assert l > F(1, 4**n) and l2 < F(1, 2**n) and l2 > F(1, 2**(n + 1))
    l = l2
check_true("fat Cantor interval lengths between 2^-(n+1) and 2^-n", True)
# Lemma (fourth moment): exact count against the bound, small cases
for b, n in ((2, 8), (3, 6), (10, 3)):
    d = 0; tot = F(0)
    for w in product(range(b), repeat=n):
        tot += (sum(1 for c in w if c == d) - F(n, b))**4
    check_true(f"sum of fourth powers <= b^n (3n^2-2n), b={b}, n={n}", tot <= b**n * (3 * n * n - 2 * n))
    eps = F(1, 4)
    bad = sum(1 for w in product(range(b), repeat=n) if abs(sum(1 for c in w if c == d) - F(n, b)) >= n * eps)
    check_true(f"measure bound b={b}, n={n}", F(bad, b**n) <= 3 / (eps**4 * n * n))
# digits of 1/5
x = F(1, 5); D = [None]
for j in range(1, 2001):
    x *= 2; D.append(int(x >= 1)); x -= D[-1]
check_true("digits 0011 repeated", D[1:9] == [0, 0, 1, 1, 0, 0, 1, 1])
check_true("D_j = 1 iff j = 3, 0 mod 4", all(D[j] == (j % 4 in (3, 0)) for j in range(1, 2001)))
def U(k, J=9): return sum(F(D[2**(k - 1) * (2 * j - 1)], 2**j) for j in range(1, J))
check("U_1(1/5)", float(U(1)), 1 / 3, 2**-8)
check("U_2(1/5)", float(U(2)), 0, 0)
check("U_3(1/5)", float(U(3)), 1, 2**-8)
check("U_4(1/5)", float(U(4, 7)), 1, 2**-6)
check("X_1 = log 3/2", -math.log(1 - 1 / 3), 0.405, 1e-3)
check_true("C+C digits", all(t in (0 + 0, 1 + 0, 1 + 1) for t in (0, 1, 2)))

# ---- numbers added in the rewrite ----
from itertools import combinations
from math import comb, floor
# opening: the first rationals of [0,1] by denominator, and the cover of total length 0.4
qs = []
for q in range(1, 6):
    for p_ in range(0, q + 1):
        if math.gcd(p_, q) == 1 and F(p_, q) not in qs: qs.append(F(p_, q))
check_true("first eight rationals 0,1,1/2,1/3,2/3,1/4,3/4,1/5", qs[:8] == [F(0), F(1), F(1, 2), F(1, 3), F(2, 3), F(1, 4), F(3, 4), F(1, 5)])
check("cover lengths 0.2, 0.1, 0.05", 0.4 * 2**-1 + 0.4 * 2**-2 + 0.4 * 2**-3, 0.35, 1e-12)
check("total length of the cover", sum(0.4 * 2.0**-n for n in range(1, 80)), 0.4, 1e-12)
def sigma(E, C):
    fam = {frozenset(), frozenset(E)} | {frozenset(c) for c in C}
    while True:
        new = set(fam)
        for a in fam:
            new.add(frozenset(E) - a)
            for b in fam: new.add(a | b)
        if new == fam: return fam
        fam = new
S8 = sigma({1, 2, 3, 4}, [{1}, {1, 2}])
check_true("sigma({1},{1,2}) on 4 points has 8 sets and omits {3}", len(S8) == 8 and frozenset({3}) not in S8)
S16 = sigma(set(range(1, 7)), [{1, 2}, {2, 3}])
check_true("exercise: sigma({1,2},{2,3}) on 6 points has 16 sets", len(S16) == 16)
check("mass of the even numbers", float(sum(F(1, 2**n) for n in range(2, 200, 2))), 1 / 3, 1e-12)
check("mass of the tail {5,6,...}", float(sum(F(1, 2**n) for n in range(5, 200))), 1 / 16, 1e-12)
mu = {1: F(1, 4), 2: F(1, 4), 3: F(1, 4), 4: F(1, 4)}; nu = {1: 0, 2: F(1, 2), 3: 0, 4: F(1, 2)}
m = lambda w, A: sum(w[i] for i in A)
check_true("mu, nu agree on {1,2},{2,3}, differ on {2}", m(mu, {1, 2}) == m(nu, {1, 2}) == F(1, 2) and m(mu, {2, 3}) == m(nu, {2, 3}) == F(1, 2) and m(mu, {2}) != m(nu, {2}))
# three-point outer measure: only the empty set and E are measurable
E3 = frozenset({1, 2, 3})
subsets = [frozenset(c) for r in range(4) for c in combinations(E3, r)]
ostar = lambda A: 0 if not A else (2 if A == E3 else 1)
check_true("three-point outer measure is monotone and subadditive", all(ostar(A) <= ostar(B) for A in subsets for B in subsets if A <= B) and all(ostar(A | B) <= ostar(A) + ostar(B) for A in subsets for B in subsets))
meas = [A for A in subsets if all(ostar(T) == ostar(T & A) + ostar(T - A) for T in subsets)]
check_true("only the empty set and E split every test set", sorted(map(len, meas)) == [0, 3])
# difference of two boxes
cols = [F(3, 2), F(3, 2), F(1)]; rows = [F(1)] * 3
areas = [c * r for i, c in enumerate(cols) for j, r in enumerate(rows) if not (i == 1 and j == 1)]
check_true("eight boxes of A minus B, total 21/2 = 12 - 3/2", len(areas) == 8 and sum(areas) == F(21, 2) == 12 - F(3, 2))
# a die
Fd = lambda t: 0 if t < 1 else (F(min(floor(t), 6), 6))
check_true("die: F(3)-F(1.5)=1/3, F(3.5)-F(3)=0, jump at 3 is 1/6", Fd(3) - Fd(1.5) == F(1, 3) and Fd(3.5) - Fd(3) == 0 and Fd(3) - Fd(2.99) == F(1, 6))
# quantile example
def Fq(t):
    if t < 0: return 0.0
    if t < 1: return t / 2
    if t < 2: return 0.75
    if t < 3: return 0.75 + (t - 2) / 4
    return 1.0
def Gq(u, Fn, lo=-1, hi=4, steps=200000):
    grid = [lo + (hi - lo) * i / steps for i in range(steps + 1)]
    return min(t for t in grid if Fn(t) >= u - 1e-12)
for u, g in ((0.2, 0.4), (0.5, 1), (0.6, 1), (0.75, 1), (0.9, 2.6)):
    check(f"G({u})", Gq(u, Fq), g, 1e-4)
check("G(0.49) < 1 (so {G=1} starts at 1/2)", Gq(0.49, Fq), 0.98, 1e-4)
check("exponential quantile at 1/2", -math.log(1 - 0.5), 0.693, 1e-3)
# exercise quantile
def Fe(t):
    if t < 0: return 0.0
    if t < 1: return (1 + t) / 4
    return 1.0
for u, g in ((0.1, 0), (0.3, 0.2), (0.5, 1), (0.9, 1)):
    check(f"exercise G({u})", Gq(u, Fe), g, 1e-4)
# digits of sqrt(2)-1 and the deal
from mpmath import mp, sqrt as msqrt, floor as mfloor
mp.prec = 13000
x = msqrt(2) - 1; dig = []
for _ in range(4000):
    x *= 2; b_ = int(mfloor(x)); dig.append(b_); x -= b_
check_true("sixteen digits 0110 1010 0000 1001", "".join(map(str, dig[:16])) == "0110101000001001")
Dg = [None] + dig
u1 = "".join(str(Dg[j]) for j in range(1, 16, 2)); u2 = "".join(str(Dg[j]) for j in (2, 6, 10, 14))
check_true("U_1 starts 0.01110010 = 114/256, U_2 starts 0.1000", u1 == "01110010" and int(u1, 2) == 114 and u2 == "1000")
check_true("U_3 starts 0.00, U_4 reads 0, U_5 reads 1", (Dg[4], Dg[12], Dg[8], Dg[16]) == (0, 0, 0, 1))
check_true("ones among first 100, 1000, 4000 digits: 53, 493, 1985", (sum(dig[:100]), sum(dig[:1000]), sum(dig[:4000])) == (53, 493, 1985))
props = [sum(dig[:n]) / n for n in range(2, 51)]
check_true("proportion between 1/3 and 2/3 for n = 2..50", min(props) >= 1 / 3 - 1e-12 and max(props) <= 2 / 3 + 1e-12)
# fourth power for four binary digits
tot = sum(comb(4, k) * (k - 2)**4 for k in range(5))
check_true("sum of fourth powers is 40, bound 640, unbalanced words 1/8", tot == 40 and 2**4 * (3 * 16 - 8) == 640 and F(2, 16) == F(1, 8))
check("numerical check of the lemma bound", 3 / ((0.5)**4 * 100), 0.48, 1e-12)
# workshop
check("0.9^7", 0.9**7, 0.478, 1e-3)
check_true("0.9^6 > 1/2 > 0.9^7; 81 two-digit words avoid 7", 0.9**6 > 0.5 > 0.9**7 and sum(1 for w in range(100) if '7' not in f"{w:02d}") == 81)
check("0.99^100", 0.99**100, 0.366, 1e-3)
check_true("0.99^1000 < 1e-4", 0.99**1000 < 1e-4)
finish()
