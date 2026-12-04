#!/usr/bin/env python3
"""Volume 7, Chapter 3: the 29 topologies on three points (9 up to relabelling), the map h of Exercise 3.8."""
from itertools import combinations, permutations
from common import check, check_true, finish
pts = (0, 1, 2)
subsets = [frozenset(c) for r in range(4) for c in combinations(pts, r)]
tops = []
for r in range(len(subsets) + 1):
    for fam in combinations(subsets, r):
        fam = set(fam)
        if frozenset() in fam and frozenset(pts) in fam and all(a | b in fam and a & b in fam for a in fam for b in fam):
            tops.append(frozenset(fam))
check("topologies on three points", len(tops), 29, 0)
classes = {min(tuple(sorted(tuple(sorted(tuple(sorted(p[i] for i in s)) for s in t)))) for p in permutations(pts)) for t in tops}
check("up to relabelling", len(classes), 9, 0)
h = lambda t: t / (1 + abs(t)); hinv = lambda s: s / (1 - abs(s))
check_true("h inverse", all(abs(hinv(h(t)) - t) < 1e-9 for t in (-50, -1, 0, 0.3, 7)))
import math
check_true("sin(1/x_n) = (-1)^n", all(abs(math.sin(n * math.pi + math.pi / 2) - (-1) ** n) < 1e-9 for n in range(1, 30)))

# --- rewrite additions ---
from fractions import Fraction as Fr
# opening: (0.6,0.6) inside unit disc, outside unit diamond; norm nesting
check("|(0.6,0.6)|_2", math.hypot(0.6, 0.6), 0.849, 5e-4)
check("|(0.6,0.6)|_1", 1.2, 1.2, 0)
import random
random.seed(1)
check_true("|x|_2 <= |x|_1 <= sqrt2 |x|_2", all(math.hypot(a, b) <= abs(a) + abs(b) + 1e-12 <= math.sqrt(2) * math.hypot(a, b) + 1e-9
           for a, b in ((random.uniform(-5, 5), random.uniform(-5, 5)) for _ in range(2000))))
# four topologies on two points
pts2 = (0, 1)
sub2 = [frozenset(c) for r in range(3) for c in combinations(pts2, r)]
t2 = [fam for r in range(5) for fam in combinations(sub2, r)
      if frozenset() in fam and frozenset(pts2) in fam and all(a | b in fam and a & b in fam for a in fam for b in fam)]
check("topologies on two points", len(t2), 4, 0)
# spikes: d(x^(n),0) = 2^-n min(1,2)
check_true("spike distances 2^-n", all(sum(2**-k * min(1, (2 if k == n else 0)) for k in range(1, 60)) == 2**-n for n in range(1, 20)))
# Cantor: 1/3 = 0.0222..., 2/3 = 0.2, 1/2 = 0.111... (base 3)
check_true("1/2 = sum 3^-m", abs(sum(3.0**-m for m in range(1, 60)) - 0.5) < 1e-15)
check_true("3/2*3^-j = 3^-j + sum_{m>j} 3^-m", all(abs(1.5 * 3.0**-j - 3.0**-j - sum(3.0**-m for m in range(j + 1, j + 60))) < 1e-15 for j in range(1, 8)))
# Urysohn function on the line
u = lambda x: Fr(abs(x)) / (abs(x) + abs(x - 1))
check_true("u(2)=2/3, u(3)=3/5, u(-1)=1/3", u(Fr(2)) == Fr(2, 3) and u(Fr(3)) == Fr(3, 5) and u(Fr(-1)) == Fr(1, 3))
check_true("u(x)=x on [0,1]", all(u(Fr(i, 20)) == Fr(i, 20) for i in range(21)))
check_true("u -> 1/2 far away", abs(float(u(Fr(10**6))) - 0.5) < 1e-6 and abs(float(u(Fr(-10**6))) - 0.5) < 1e-6)
# Tietze on two points: g_k = (2/3)^(k-1) g_1, sum = 2u-1, errors (2/3)^n
for x in (Fr(0), Fr(1), Fr(5, 2), Fr(-3)):
    g1 = Fr(2, 3) * u(x) - Fr(1, 3)
    S = sum(Fr(2, 3)**(k - 1) * g1 for k in range(1, 80))
    check_true(f"Tietze partial sums -> 2u-1 at {x}", abs(float(S - (2 * u(x) - 1))) < 1e-12)
f = {0: -1, 1: 1}
for n in range(1, 8):
    err0 = f[0] - sum(Fr(2, 3)**(k - 1) * (Fr(2, 3) * 0 - Fr(1, 3)) for k in range(1, n + 1))
    check_true(f"Tietze error after {n} steps", err0 == -Fr(2, 3)**n)
# exercise halfopen: |z_n - 1| = 2 sin(pi/n)
check("|z_6 - 1|", abs(complex(math.cos(-2*math.pi/6), math.sin(-2*math.pi/6)) - 1), 1.0, 1e-12)
check("|z_100 - 1|", abs(complex(math.cos(-2*math.pi/100), math.sin(-2*math.pi/100)) - 1), 0.0628, 5e-5)
finish()
