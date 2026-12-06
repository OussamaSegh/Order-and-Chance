#!/usr/bin/env python3
"""Volume 14, Chapter 12 (Roth): r_3(N) for N <= 70, Behrend figure, constants of the proof."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import check, check_true, finish

# r_3(N): largest 3-AP-free subset of {1..N}, by the usual recursion
r = [0, 1]
sys.setrecursionlimit(10000)
def exists(N, k):
    """Is there a 3-AP-free subset of [1,N] of size k containing 1 and N?"""
    chosen = [1]
    bad = set()           # numbers that would complete a 3-AP
    def dfs(i, cnt, bad):
        if cnt == k - 1:
            return N not in bad and all(2 * a - N not in chosen for a in chosen) and ((1 + N) % 2 or (1 + N) // 2 not in chosen)
        if i >= N: return False
        # bound: elements still possible in [i, N-1] plus N
        if cnt + r[N - i] + 1 < k: return False
        if i not in bad:
            nb = set(bad)
            for a in chosen:
                nb.add(2 * i - a)
            chosen.append(i)
            if dfs(i + 1, cnt + 1, nb): return True
            chosen.pop()
        return dfs(i + 1, cnt, bad)
    return dfs(2, 1, bad)
for N in range(2, 71):
    k = r[-1] + 1
    r.append(k if exists(N, k) else k - 1)
check("r_3(70)", r[70], 20, 0)
# greedy set (ternary digits 0,1) shifted to start at 1
G = [n + 1 for n in range(70) if '2' not in __import__('numpy').base_repr(n, 3)]
check_true("greedy set 3-AP free", all(2 * b - a not in set(G) for a in G for b in G if b > a))
check_true("greedy optimal for N <= 4", all(len([g for g in G if g <= N]) == r[N] for N in range(1, 5)))
check_true("greedy falls behind at 70", len([g for g in G if g <= 70]) < r[70])
# Behrend, n=2, d=20
from collections import Counter
C = Counter(x * x + y * y for x in range(20) for y in range(20))
m = max(C.values())
best = [s for s, c in C.items() if c == m]
check_true(f"most populated circle is 325 only ({best})", best == [325])
check("points on it", m, 6, 0)
imgs = sorted(x + 40 * y for x in range(20) for y in range(20) if x * x + y * y == 325)
check_true(f"images {imgs}", imgs == [58, 257, 415, 610, 686, 721])
S = set(imgs)
check_true("no 3-AP in images", all(2 * b - a not in S for a in imgs for b in imgs if b > a))
# proof constants
check_true("log(1792*7225) < 17", math.log(1792 * 7225) < 17 and 1792 * 7225 < 1.3e7)
check_true("226 log 2 / 500 < 0.32", 226 * math.log(2) / 500 < 0.32)
check_true("log2(y)+1 <= 2y for y >= 1 (sampled)", all(math.log2(y) + 1 <= 2 * y for y in [1 + i / 10 for i in range(1000)]))
check("log2/log3", math.log(2) / math.log(3), 0.63, 0.005)

# --- numbers added in the rewritten chapter ---
import itertools, random
import numpy as np
def apfree(S):
    S = set(S); return not any(2 * b - a in S for a in S for b in S if b > a)
def r3_small(N):
    for k in range(N, 0, -1):
        if any(apfree(c) for c in itertools.combinations(range(1, N + 1), k)): return k
check("r_3(8)", r3_small(8), 4, 0)
check("r_3(9)", r3_small(9), 5, 0)
check_true("{1,2,4,5} and {1,2,4,8,9} are 3-AP free", apfree([1, 2, 4, 5]) and apfree([1, 2, 4, 8, 9]))
check_true("3-AP-free 3-subsets of {1,2,3,4} are {1,2,4},{1,3,4}",
           [c for c in itertools.combinations(range(1, 5), 3) if apfree(c)] == [(1, 2, 4), (1, 3, 4)])
# greedy walk from 0
kept = []
for m in range(41):
    if all(2 * b - a != m for a in kept for b in kept if a < b): kept.append(m)
check_true(f"greedy below 41 = ternary digits 0,1 ({kept})",
           kept == [n for n in range(41) if '2' not in np.base_repr(n, 3)] ==
           [0, 1, 3, 4, 9, 10, 12, 13, 27, 28, 30, 31, 36, 37, 39, 40])
check("greedy (shifted) elements up to 70", len([n for n in range(70) if '2' not in np.base_repr(n, 3)]), 16, 0)
# squares mod 7
M = 7; A = [1, 2, 4]
Lam = sum(1 for x in range(M) for d in range(M) if x in A and (x + d) % M in A and (x + 2 * d) % M in A)
check("squares mod 7: Lambda", Lam, 3, 0)
F = [sum(np.exp(-2j * np.pi * x * xi / M) for x in A) for xi in range(M)]
w = (-1 - 1j * 7 ** 0.5) / 2
check_true("squares mod 7: hat = w on {1,2,4}, conj(w) on {3,5,6}",
           all(abs(F[x] - w) < 1e-9 for x in (1, 2, 4)) and all(abs(F[x] - w.conjugate()) < 1e-9 for x in (3, 5, 6)))
check("squares mod 7: sum over xi != 0", (sum(F[-x % M] ** 2 * F[2 * x % M] for x in range(1, M))).real, -6, 1e-9)
# ternary set in Z/487 and a random set
M, N = 487, 243
T = [n for n in range(N) if '2' not in np.base_repr(n, 3)]
def fh(S):
    f = np.zeros(M); f[S] += 1; f[:N] -= len(S) / N; return np.abs(np.fft.fft(f))
FT = fh(T)
check("ternary: |A|", len(T), 32, 0)
check("ternary: max element", max(T), 121, 0)
check("lemma bound alpha^2 N/28", (32 / 243) ** 2 * 243 / 28, 0.15, 0.005)
check("ternary: |f^(1)|", FT[1], 19.2, 0.05)
check("ternary: |f^(54)|", FT[54], 15.0, 0.05)
check_true("ternary: largest coefficient at xi = +-1", int(np.argmax(FT)) in (1, M - 1))
check_true("ternary residues mod 9 are {0,1,3,4}", sorted({t % 9 for t in T}) == [0, 1, 3, 4])
random.seed(1); R = sorted(random.sample(range(N), 32))
check("random set (seed 1): 3-APs", sum(1 for a in R for b in R if b > a and 2 * b - a in set(R)), 31, 0)
FR = fh(R)
check("random set: largest |f^| for 0<|xi|<=60", max(FR[x] for x in range(-60, 61) if x), 9.8, 0.05)
# blocks of 27, 9, 3
check_true("ternary on blocks of 27: blocks 1,2,4,5 hold 8 each",
           [sum(1 for t in T if 27 * b <= t < 27 * (b + 1)) for b in range(9)] == [8, 8, 0, 8, 8, 0, 0, 0, 0])
check_true("densities 4/9 and 2/3 on [0,9) and [0,3)",
           sum(1 for t in T if t < 9) == 4 and sum(1 for t in T if t < 3) == 2)
# Dirichlet example
pts = [(j * 109) % 487 / 487 for j in range(11)]
same = [(i, j) for i in range(11) for j in range(i + 1, 11) if int(pts[i] * 10) == int(pts[j] * 10)]
check_true(f"Dirichlet: the arcs shared are j=0,9 and j=1,10 ({same})", same == [(0, 9), (1, 10)])
check("9*109 mod 487", 9 * 109 % 487, 7, 0)
# decimal Behrend example
pts3 = [(a, b, c) for a in range(5) for b in range(5) for c in range(5)]
Ck = Counter(a * a + b * b + c * c for a, b, c in pts3)
check("decimal Behrend: number of spheres", len(Ck), 32, 0)
check_true("decimal Behrend: fullest sphere is k=17 with 9 points", Ck.most_common(1)[0] == (17, 9) and list(Ck.values()).count(9) == 1)
im = sorted(1 + a + 10 * b + 100 * c for a, b, c in pts3 if a * a + b * b + c * c == 17)
check_true(f"decimal Behrend images {im}", im == [15, 42, 105, 141, 224, 233, 323, 402, 411] and apfree(im))
# Roth at 10^6
check("loglog(1e6)", math.log(math.log(1e6)), 2.63, 0.005)
check("500/loglog(1e6)", 500 / math.log(math.log(1e6)), 190, 0.5)
# workshop: two colours
good = {n: [c for c in itertools.product('RB', repeat=n)
            if not any(c[x] == c[x + d] == c[x + 2 * d] for x in range(n) for d in range(1, n) if x + 2 * d < n)]
        for n in (8, 9)}
check("2-colourings of [8] without one-coloured 3-AP", len(good[8]), 6, 0)
check("2-colourings of [9] without one-coloured 3-AP", len(good[9]), 0, 0)
check_true("RRBBRRBB is one of them", tuple('RRBBRRBB') in good[8])
# exercise on quadratic residues
for p in (7, 11, 19, 23, 31, 43):
    Q = sorted({x * x % p for x in range(1, p)})
    FQ = [abs(sum(np.exp(-2j * np.pi * x * xi / p) for x in Q)) ** 2 for xi in range(1, p)]
    check_true(f"|hat 1_Q|^2 = (p+1)/4 for p={p}", max(abs(v - (p + 1) / 4) for v in FQ) < 1e-9)
crit = lambda p: math.sqrt((p + 1) / 4) < (p - 1) ** 2 / (4 * p) - 1
check_true("criterion fails at 7, 11; holds at 19", not crit(7) and not crit(11) and crit(19))
check_true("criterion holds for all p = 3 mod 4, 19 <= p < 10^4", all(crit(p) for p in range(19, 10**4) if p % 4 == 3))
check("8+sqrt(32)", 8 + math.sqrt(32), 13.7, 0.05)
check_true("{3,4,5} in the squares mod 11", {3, 4, 5} <= {x * x % 11 for x in range(1, 11)})
check("Gauss sum |sum e(x^2/101 - x xi/101)| = sqrt(101) (bridge text removed in second review; kept as sanity check)",
      max(abs(abs(sum(np.exp(2j * np.pi * (x * x - x * xi) / 101) for x in range(101))) - 101 ** 0.5) for xi in range(101)), 0, 1e-9)
check_true("x^2-3(x+d)^2+3(x+2d)^2-(x+3d)^2 = 0",
           all(x * x - 3 * (x + d) ** 2 + 3 * (x + 2 * d) ** 2 - (x + 3 * d) ** 2 == 0 for x in range(-5, 6) for d in range(-5, 6)))
check_true("5,11,17,23,29 are primes in progression", all(all(n % k for k in range(2, n)) for n in (5, 11, 17, 23, 29)))
finish()
