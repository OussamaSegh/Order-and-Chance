#!/usr/bin/env python3
"""Volume 7, Chapter 1: the Calkin-Wilf numbers of Exercises 1.9 and 1.10, and the injection of Theorem 1.17."""
from fractions import Fraction as F
from math import floor
from itertools import product
from common import check_true, finish

def newman(q): return 1 / (2 * floor(q) + 1 - q)
q = [None, F(1)]
for n in range(1, 3000): q.append(newman(q[n]))
check_true("q_1..q_10 as printed", q[1:11] == [F(1), F(1, 2), F(2), F(1, 3), F(3, 2), F(2, 3), F(3), F(1, 4), F(4, 3), F(3, 5)])
check_true("q_43 = 13/5", q[43] == F(13, 5))
# children of q_n are q_2n and q_2n+1 (the tree numbering)
check_true("children", all(q[2 * n] == q[n] / (q[n] + 1) and q[2 * n + 1] == q[n] + 1 for n in range(1, 1400)))
check_true("no repetition among the first 3000", len(set(q[1:])) == len(q) - 1)
# Theorem 1.17: A -> sum 2*3^(-n-1) separates subsets; brute force on subsets of {0..11}
vals = {}
for bits in product([0, 1], repeat=12):
    vals.setdefault(sum(F(2 * b, 3 ** (n + 1)) for n, b in enumerate(bits)), bits)
check_true("the ternary map is injective on 4096 subsets", len(vals) == 4096)
# Exercise 1.1: phi(q) = (2q+2)/(q+2)
ok = True
for a in range(1, 40):
    for b in range(1, 40):
        x = F(a, b); y = (2 * x + 2) / (x + 2)
        ok &= (y * y - 2 == 2 * (x * x - 2) / (x + 2) ** 2) and ((y > x) == (x * x < 2))
check_true("phi improves approximations of sqrt 2", ok)
# Opening sequence x -> x/2 + 1/x and Example (newtoncauchy)
x = [None, F(1)]
for n in range(1, 6): x.append(x[n] / 2 + 1 / x[n])
check_true("x_1..x_4 = 1, 3/2, 17/12, 577/408", x[1:5] == [F(1), F(3, 2), F(17, 12), F(577, 408)])
check_true("x_n^2 - 2 = -1, 1/4, 1/144, 1/166464", [t * t - 2 for t in x[1:5]] == [-1, F(1, 4), F(1, 144), F(1, 166464)])
check_true("x_3 - x_4 = 1/408, x_4 - x_5 = 1/470832", x[3] - x[4] == F(1, 408) and x[4] - x[5] == F(1, 470832))
check_true("interval [816/577, 577/408] has length 1/235416", 2 / x[4] == F(816, 577) and x[4] - 2 / x[4] == F(1, 235416) and 408 * 577 == 235416)
check_true("x_5 - 1.4142 < 1/70000", 0 < x[5] - F(14142, 10000) < F(1, 70000))
# Example: 2+3, 2*3 trivially; pair product
mul = lambda p, q: (p[0] * q[0] + p[1] * q[1], p[0] * q[1] + p[1] * q[0])
check_true("(1,3)(4,1) = (7,13), (0,2)(3,0) = (0,6)", mul((1, 3), (4, 1)) == (7, 13) and mul((0, 2), (3, 0)) == (0, 6))
check_true("(1,3)(2,5) = (17,11), (0,2)(0,3) = (6,0)", mul((1, 3), (2, 5)) == (17, 11) and mul((0, 2), (0, 3)) == (6, 0))
# Small diagonal
f = {0: {0, 1}, 1: {2}, 2: {0, 1, 2, 3}, 3: set()}
D = {a for a in range(4) if a not in f[a]}
check_true("D = {1,3}, missed by f", D == {1, 3} and all(D != f[a] for a in f))
# Theorem continuum check: A={0}, B={1,2}
sa, sb = F(2, 3), F(2, 9) + F(2, 27)
check_true("sums 2/3 and 8/27, gap 10/27 >= 1/3", sb == F(8, 27) and sa - sb == F(10, 27) >= F(1, 3))
# Workshop: 0.190909... = 21/110; interleave (0.125, 0.5) -> 0.15205
check_true("0.1909090... = 21/110", F(1, 10) + F(9, 100) * F(100, 99) == F(21, 110))
check_true("interleave 0.125, 0.5 -> 0.15205", F(15205, 100000) == sum(F(d, 10 ** (i + 1)) for i, d in enumerate([1, 5, 2, 0, 5])))
# Exercise sbexplicit: C_n = {1/2 -+ 2^{-n-1}}, f(x) = x/2 + 1/4
g = lambda t: t / 2 + F(1, 4)
C = [{F(0), F(1)}]
for n in range(6): C.append({g(t) for t in C[-1]})
check_true("C_n = {1/2 -+ 2^(-n-1)}", all(C[n] == {F(1, 2) - F(1, 2 ** (n + 1)), F(1, 2) + F(1, 2 ** (n + 1))} for n in range(7)))
# Exercise newtonsqrt2: e_n <= (1/4) 32^-(n-2)
check_true("e_n <= 32^-(n-2)/4", all(x[n] ** 2 - 2 <= F(1, 4) / 32 ** (n - 2) for n in range(2, 6)))
# Bridge: 2, 7, 57 squares + 1
check_true("4+1, 49+1, 3249+1 = 5, 2*25, 26*125", (2 * 2 + 1, 7 * 7 + 1, 57 * 57 + 1) == (5, 50, 3250) and 3250 % 125 == 0)
finish()
