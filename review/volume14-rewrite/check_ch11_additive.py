#!/usr/bin/env python3
"""Volume 14, Chapter 11 (additive combinatorics): small examples."""
import sys, pathlib, random, math
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import check, check_true, finish
A = range(1, 101)
check("|A+A| for {1..100}", len({a + b for a in A for b in A}), 199, 0)
random.seed(1)
hits = 0
for _ in range(200):
    B = random.sample(range(1, 10**9), 100)
    hits += len({a + b for a in B for b in B}) == 5050
check_true(f"100 random numbers below 1e9: 5050 sums in {hits}/200 trials", hits >= 195)
A = [1, 2, 3, 4]
S = {a + b for a in A for b in A}; Pr = {a * b for a in A for b in A}
check("points of (A+A)x(AA)", len(S) * len(Pr), 63, 0)
pts = {(s, p) for s in S for p in Pr}
lines = {(a, b) for a in A for b in A}
check("lines", len(lines), 16, 0)
check_true("each line y=a(x-b) through at least 4 points",
           all(sum(1 for (x, y) in pts if y == a * (x - b)) >= 4 for a, b in lines))
# geometric progression: |A+A| = n(n+1)/2, |A.A| = 2n-1
for n in (8, 64, 512):
    G = [2**i for i in range(n)]
    check(f"GP n={n} |A+A|", len({a + b for a in G for b in G}), n * (n + 1) // 2, 0)
    check(f"GP n={n} |AA|", len({a * b for a in G for b in G}), 2 * n - 1, 0)
check("Rudnev-Stevens exponent", 4 / 3 + 2 / 1167, 1.33505, 1e-5)

# --- worked examples of the rewritten chapter ---
from collections import Counter
from itertools import combinations
Sm = lambda X, Y: {a + b for a in X for b in Y}
Df = lambda X, Y: {a - b for a in X for b in Y}
def En(X):
    return sum(v * v for v in Counter(a + b for a in X for b in X).values())
check("opening: |A+A| for {0..5}", len(Sm(range(6), range(6))), 11, 0)
G6 = [1, 2, 4, 8, 16, 32]
check("opening: |A+A| for six powers of 2", len(Sm(G6, G6)), 21, 0)
check("two sets of four: |{1,2,4,8}+itself|", len(Sm([1, 2, 4, 8], [1, 2, 4, 8])), 10, 0)
P = [l1 + 10 * l2 for l1 in range(4) for l2 in range(3)]
check("GAP P: |P+P|", len(Sm(P, P)), 35, 0)
check("energy of {1..6}", En(range(1, 7)), 146, 0)
check("energy of {1,2,4,8}", En([1, 2, 4, 8]), 28, 0)
check("|A+A| for {0,1,3}", len(Sm([0, 1, 3], [0, 1, 3])), 6, 0)
check("|A-A| for {0,1,3}", len(Df([0, 1, 3], [0, 1, 3])), 7, 0)
A4 = [0, 1, 2, 4]
check("|A+A| for {0,1,2,4}", len(Sm(A4, A4)), 8, 0)
check("|3A| for {0,1,2,4}", len(Sm(Sm(A4, A4), A4)), 12, 0)
check("Exercise: |2A-2A| for {0,1,2,4}", len(Df(Sm(A4, A4), Sm(A4, A4))), 17, 0)
Ap, Bp = [0, 1, 2, 3, 10], [0, 1, 2, 3]
ratios = {X: len(Sm(X, Bp)) / len(X) for r in range(1, 6) for X in combinations(Ap, r)}
m = min(ratios.values())
check_true("Petridis example: unique minimizer {0,1,2,3}, ratio 7/4",
           m == 1.75 and [X for X in ratios if ratios[X] == m] == [(0, 1, 2, 3)])
check("Petridis example: |X+2B|", len(Sm(Sm(Bp, Bp), Bp)), 10, 0)
I = list(range(1, 11)); Q = [2**k for k in range(11, 21)]; AQ = I + Q
check("BSG example: E(I)", En(I), 670, 0)
check("BSG example: E(A)", En(AQ), 1260, 0)
check("BSG example: |A+A|", len(Sm(AQ, AQ)), 174, 0)
check("|{1..8}.{1..8}|", len({a * b for a in range(1, 9) for b in range(1, 9)}), 30, 0)
C = [0, 2, 3, 4, 7, 11, 12, 14]
check("Conway: sums", len(Sm(C, C)), 26, 0)
check("Conway: differences", len(Df(C, C)), 25, 0)
check_true("Conway: missing sums 1,20,27", sorted(set(range(29)) - Sm(C, C)) == [1, 20, 27])
check_true("Conway: missing differences +-6,+-13", sorted(set(range(-14, 15)) - Df(C, C)) == [-13, -6, 6, 13])
C0 = [0, 2, 3, 7, 11, 12, 14]
check("Conway minus 4: sums", len(Sm(C0, C0)), 25, 0)
check("Conway minus 4: differences", len(Df(C0, C0)), 25, 0)
check_true("Hegarty: no MSTD subset of {0..14} with <= 7 elements containing 0",
           not any(len(Sm(X, X)) > len(Df(X, X)) for r in range(1, 8)
                   for X in ((0,) + c for c in combinations(range(1, 15), r - 1))))
W = [0, 1, 3, 7, 9, 10]
check_true("workshop mission: {0,1,3,7,9,10} has 19 sums and 19 differences",
           len(Sm(W, W)) == len(Df(W, W)) == 19)
B8 = [1, 2, 4, 5, 10, 11, 13, 14]
check_true("bridge: {1,2,4,5,10,11,13,14} has no 3-AP",
           not any(a + c == 2 * b for a in B8 for b in B8 for c in B8 if a < b < c))
# workshop: adding 4 to A0 creates exactly the one new sum 8 and no new difference
A0 = {0, 2, 3, 7, 11, 12, 14}; A1 = A0 | {4}
S0 = {a + b for a in A0 for b in A0}; S1 = {a + b for a in A1 for b in A1}
D0 = {a - b for a in A0 for b in A0}; D1 = {a - b for a in A1 for b in A1}
check_true("Conway: A0 symmetric, new sums = {8}, no new difference", {14 - a for a in A0} == A0 and S1 - S0 == {8} and D1 == D0)
# covering example and F_2^4 example
X = []
for x in range(12):
    if all(abs(x - y) >= 3 for y in X): X.append(x)
check_true("covering: kept X = {0,3,6,9}, B inside X+A-A", X == [0, 3, 6, 9] and all(any(abs(b - x) <= 2 for x in X) for b in range(12)))
V = [0, 4, 8, 12]; Af2 = V + [1, 2]   # bits: e1=1, e2=2, e3=4, e4=8
check("F_2^4 example: |A+A|", len({a ^ b for a in Af2 for b in Af2}), 13, 0)
check("Conway check: 26^2/8", 26**2 / 8, 84.5, 0); check("Conway check: 25^2/8", 25**2 / 8, 78.1, 0.05)
finish()
