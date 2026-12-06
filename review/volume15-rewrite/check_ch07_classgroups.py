#!/usr/bin/env python3
"""Recompute the printed numbers of Chapter 7 (ra-cohenlenstra.tex, ra-symmoments.tex, ch07-classgroups.tex)
and test the moment theorems by brute force on small cases."""
import math, itertools
import numpy as np
from common import check, check_true, finish

def cinf(p, N=200): return math.prod(1 - p ** -i for i in range(1, N))
for p, pr in [(2, 0.2888), (3, 0.5601), (5, 0.7603)]:
    check(f"c_inf({p})", cinf(p), pr, 5e-5)
c3 = cinf(3)
check("1-c_inf(3)", 1 - c3, 0.4399, 5e-5)
check("1-c_inf(5)", 1 - cinf(5), 0.2397, 5e-5)
check("1-c_inf(7)", 1 - cinf(7), 0.1632, 5e-5)
check("mu_CL(Z/3) = c/2 (28%)", c3 / 2, 0.28, 5e-3)
check("|GL_2(F_3)| = 48", (9 - 1) * (9 - 3), 48, 0)
check("|Aut Z/9| = 6", 6, 6, 0)
check("cyclic probability p=3", c3 * (1 + 3 / 4), 0.9802, 5e-5)
check("0.5601 x 1.75", 0.5601 * 1.75, 0.9802, 5e-5)
check("c p/(p-1) at p=3", c3 * 1.5, 0.840, 5e-4)
check("Z/3xZ/3 contribution c/(p(p-1))", c3 / 6, 0.093, 5e-4)
check("Z/3xZ/3 prob formula", c3 / (3 * 4 * 4), c3 / 48, 1e-15)
check("missing 0.160", 1 - c3 * 1.5, 0.160, 5e-4)
# sum over all groups of c/|Aut| = 1: enumerate partitions with parts <= 6 and at most 8 parts (p=3)
def aut_order(parts, p):
    parts = sorted(parts, reverse=True)
    r = lambda k: sum(1 for a in parts if a >= k)
    e = sum(r(k) ** 2 for k in range(1, (parts[0] if parts else 0) + 1))
    m = {}
    for a in parts: m[a] = m.get(a, 0) + 1
    return p ** e * math.prod(math.prod(1 - p ** -i for i in range(1, ma + 1)) for ma in m.values())
def partitions(n, maxpart):
    if n == 0: yield []; return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, k): yield [k] + rest
tot = sum(c3 / aut_order(pa, 3) for n in range(0, 25) for pa in partitions(n, n))
check("sum of Cohen-Lenstra weights (|G| <= 3^24)", tot, 1.0, 1e-6)
# rank law
for r in range(4):
    pr = sum(c3 / aut_order(pa, 3) for n in range(0, 25) for pa in partitions(n, n) if len(pa) == r)
    check(f"P(rank={r}) formula", pr, c3 * 3 ** (-r * r) / math.prod((1 - 3 ** -i) ** 2 for i in range(1, r + 1)), 1e-6)

# ---------- Friedman-Washington: exact finite-n formula against Monte Carlo, n=12 over Z/81 ----------
def snf_valuations(M, p, e):
    """p-adic valuations of the elementary divisors of M over Z/p^e (returns list, e for zero)."""
    M = [list(map(int, row)) for row in M]
    n = len(M); q = p ** e; vals = []
    def v(x):
        if x % q == 0: return e
        k = 0
        while x % p == 0: x //= p; k += 1
        return k
    rows = list(range(n)); cols = list(range(n))
    A = M
    for step in range(n):
        best = None
        for i in range(step, n):
            for j in range(step, n):
                vv = v(A[i][j])
                if best is None or vv < best[0]: best = (vv, i, j)
                if vv == 0: break
            if best and best[0] == 0: break
        vv, i, j = best
        vals.append(vv)
        if vv == e:
            vals += [e] * (n - step - 1); break
        A[step], A[i] = A[i], A[step]
        for row in A: row[step], row[j] = row[j], row[step]
        piv = A[step][step]; u = piv // p ** vv; uinv = pow(u, -1, q)
        for i2 in range(step + 1, n):
            if A[i2][step] % q:
                f = (A[i2][step] // p ** vv) * uinv % q
                A[i2] = [(a - f * b) % q for a, b in zip(A[i2], A[step])]
        for j2 in range(step + 1, n):
            if A[step][j2] % q:
                f = (A[step][j2] // p ** vv) * uinv % q
                for row in A: row[j2] = (row[j2] - f * row[step]) % q
    return sorted([x for x in vals if x > 0], reverse=True)
rng = np.random.default_rng(7)
n, e, p = 12, 4, 3
counts = {}
NS = 3000
for _ in range(NS):
    t = tuple(snf_valuations(rng.integers(0, p ** e, (n, n)), p, e))
    counts[t] = counts.get(t, 0) + 1
def fw(parts):
    r = len(parts)
    return math.prod(1 - p ** (i - n) for i in range(r)) * math.prod(1 - p ** -j for j in range(1, n + 1)) / aut_order(list(parts), p)
for G in [(), (1,), (2,), (1, 1)]:
    check(f"P(cok = {G}) MC (3000 samples) vs Friedman-Washington", counts.get(G, 0) / NS, fw(G), 0.025)
check("Z/9 vs Z/3xZ/3 weight ratio", fw((2,)) / fw((1, 1)), 8.0, 0.01)

# ---------- Theorem cokmoments and symmoments by brute force ----------
def sur_count_moment(n, k, G, symmetric):
    """E #Sur(cok M, G) for uniform (symmetric) n x n M over Z/p^k, p=2, G given by its cyclic orders (powers of 2)."""
    q = 2 ** k
    gens = list(itertools.product(*[range(o) for o in G]))   # elements of G
    # surjections F: R^n -> G given by images of basis vectors (must be well defined: o | q always)
    def generates(imgs):
        # subgroup generated: close under addition
        S = {tuple(0 for _ in G)}; frontier = list(S)
        while frontier:
            new = []
            for s in frontier:
                for g in imgs:
                    t = tuple((a + b) % o for a, b, o in zip(s, g, G))
                    if t not in S: S.add(t); new.append(t)
            frontier = new
        return len(S) == math.prod(G)
    Fs = [imgs for imgs in itertools.product(gens, repeat=n) if generates(imgs)]
    Farr = np.array(Fs)                       # (#F, n, len(G))
    if symmetric:
        idx = [(i, j) for i in range(n) for j in range(i, n)]
    else:
        idx = [(i, j) for i in range(n) for j in range(n)]
    total = 0; count = 0
    Gv = np.array(G)
    for vals in itertools.product(range(q), repeat=len(idx)):
        M = np.zeros((n, n), dtype=np.int64)
        for (i, j), v in zip(idx, vals):
            M[i, j] = v
            if symmetric: M[j, i] = v
        # F(M e_j) = sum_i M[i,j] F(e_i)
        img = np.einsum('ij,fil->fjl', M, Farr) % Gv
        total += int(np.sum(np.all(img == 0, axis=(1, 2)))); count += 1
    return total / count
def wedge(G):
    lam = [int(round(math.log2(o))) for o in G]
    return 2 ** sum(min(a, b) for a, b in itertools.combinations(lam, 2))
def sur_factor(n, G):
    r = len(G)
    return math.prod(1 - 2.0 ** (i - n) for i in range(r))
for n, k, G in [(3, 1, (2,)), (3, 1, (2, 2)), (2, 2, (4,)), (2, 2, (2, 4))]:
    val = sur_count_moment(n, k, G, symmetric=False)
    check(f"cokmoments n={n} k={k} G={G}", val, sur_factor(n, G), 1e-12)
for n, k, G in [(3, 1, (2,)), (3, 1, (2, 2)), (4, 1, (2, 2)), (3, 2, (4,)), (3, 2, (2, 4)), (3, 2, (4, 4))]:
    val = sur_count_moment(n, k, G, symmetric=True)
    check(f"symmoments n={n} k={k} G={G}", val, sur_factor(n, G) * wedge(G), 1e-12)

# ---------- Exercise clrank (a): number of n x n matrices of rank n-r over F_2, n=3 ----------
def rank_f2(M):
    M = [row[:] for row in M]; r = 0; n = len(M)
    for c in range(n):
        piv = next((i for i in range(r, n) if M[i][c]), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(n):
            if i != r and M[i][c]: M[i] = [a ^ b for a, b in zip(M[i], M[r])]
        r += 1
    return r
from collections import Counter
cnt = Counter(rank_f2([list(bits[3 * i:3 * i + 3]) for i in range(3)]) for bits in itertools.product([0, 1], repeat=9))
pp, nn = 2, 3
for r in range(4):
    k = nn - r
    num = math.prod((pp ** nn - pp ** i) ** 2 for i in range(k)); den = math.prod(pp ** k - pp ** i for i in range(k))
    check(f"rank {k} matrices over F_2, n=3", cnt[k], num / den, 0)
# ---------- numbers added in the Volume 1 style rewrite ----------
from fractions import Fraction as Fr
# symmetric 2x2 over F_3 (example in ra-symmoments): ranks 1/8/18, moments 8/9 and 16/9
def rank_mod(M, p):
    M = [r[:] for r in M]; r = 0; n = len(M); m = len(M[0])
    for c in range(m):
        piv = next((i for i in range(r, n) if M[i][c] % p), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]; inv = pow(M[r][c], -1, p)
        M[r] = [x * inv % p for x in M[r]]
        for i in range(n):
            if i != r and M[i][c] % p:
                f = M[i][c]; M[i] = [(x - f * y) % p for x, y in zip(M[i], M[r])]
        r += 1
    return r
def sym_moments(p):
    rk = Counter(rank_mod([[a, b], [b, c]], p) for a in range(p) for b in range(p) for c in range(p))
    gl2 = (p * p - 1) * (p * p - p)
    m1 = Fr(sum(v * (p ** (2 - k) - 1) for k, v in rk.items()), p ** 3)
    m2 = Fr(rk[0] * gl2, p ** 3)
    return rk, m1, m2
rk3, m1, m2 = sym_moments(3)
check_true("sym 2x2 F_3: rank counts 1, 8, 18", (rk3[0], rk3[1], rk3[2]) == (1, 8, 18))
check("sym 2x2 F_3: E Sur(cok, Z/3) = 8/9", float(m1), 8 / 9, 1e-15)
check("sym 2x2 F_3: E Sur(cok, (Z/3)^2) = 16/9", float(m2), 16 / 9, 1e-15)
check("all 2x2 F_3: E Sur(cok,(Z/3)^2) = 48/81", 48 / 81, 16 / 27, 1e-15)
check("symmoments formula n=2,p=3,G=(Z/3)^2", (1 - 1 / 9) * (1 - 1 / 3) * 3, 16 / 9, 1e-15)
rk2, m1, m2 = sym_moments(2)
check_true("sym 2x2 F_2: rank counts 1, 3, 4", (rk2[0], rk2[1], rk2[2]) == (1, 3, 4))
check("sym 2x2 F_2: E Sur(cok, Z/2) = 3/4", float(m1), 0.75, 1e-15)
check("sym 2x2 F_2: E Sur(cok, (Z/2)^2) = 3/4", float(m2), 0.75, 1e-15)
# exercise c07:ex:five
c5 = cinf(5)
check("mu_CL(Z/5) = c/4", c5 / 4, 0.1901, 5e-5)
check("|GL_2(F_5)| = 480", (25 - 1) * (25 - 5), 480, 0)
check("ratio Z/25 vs (Z/5)^2 = 24", 480 / 20, 24, 0)
# exercise c07:ex:singular
for p in (2, 3, 5, 7):
    for n in range(2, 12):
        q = 1 - math.prod(1 - p ** -j for j in range(1, n + 1))
        check_true(f"1/p < q_n < 1/p+1/p^2 (p={p}, n={n})", 1 / p < q < 1 / p + 1 / p ** 2)
check("p=3 upper bound 1/3+1/9", 1 / 3 + 1 / 9, 0.4444, 5e-5)
# workshop: singular 2x2 over F_3 = 33 of 81
sing = sum(1 for a, b, c, d in itertools.product(range(3), repeat=4) if (a * d - b * c) % 3 == 0)
check("singular 2x2 over F_3", sing, 33, 0)
check("11/27", 11 / 27, 0.407, 5e-4)
# workshop mission: P(3-rank >= 2) under mu_CL
pr0 = c3; pr1 = c3 / 3 / (2 / 3) ** 2
check("P(rank 1) p=3", pr1, 0.4201, 5e-5)
check("P(rank >= 2) p=3", 1 - pr0 - pr1, 0.0198, 5e-5)
# Friedman-Washington 1x1 over Z/9: law 6/9, 2/9, 1/9 and the six-group mass
check("FW n=1 trivial", 1 * (2 / 3), 6 / 9, 1e-15)
check("FW n=1 Z/3", 0.5 * (2 / 3) * (2 / 3), 2 / 9, 1e-15)
check("six smallest groups mass", c3 * (1 + 1 / 2 + 1 / 6 + 1 / 18 + 1 / 48 + 1 / 108), 0.9815, 5e-5)
# opening table: class numbers of the first 40 fundamental discriminants (reduced forms)
def h_forms(D):
    cnt = 0; a = 1
    while 3 * a * a <= D:
        for b in range(-a + 1, a + 1):
            if (b * b + D) % (4 * a): continue
            c = (b * b + D) // (4 * a)
            if c < a or ((c == a) and b < 0): continue
            cnt += 1
        a += 1
    return cnt
def sqfree(m): return all(m % (q * q) for q in range(2, int(m ** 0.5) + 1))
def fundamental(D):
    if D % 4 == 3: return sqfree(D)
    if D % 4 == 0: return (D // 4) % 4 in (1, 2) and sqfree(D // 4)
    return False
fd = [D for D in range(3, 200) if fundamental(D)][:40]
hs = [h_forms(D) for D in fd]
check_true("first 15 fundamental d", fd[:15] == [3, 4, 7, 8, 11, 15, 19, 20, 23, 24, 31, 35, 39, 40, 43])
check_true("first 15 class numbers", hs[:15] == [1, 1, 1, 1, 1, 2, 1, 2, 3, 2, 3, 2, 4, 2, 1])
check("40th fundamental d = 123", fd[-1], 123, 0)
check("multiples of 3 among first 40 h", sum(1 for x in hs if x % 3 == 0), 8, 0)
check("opening table average of #Cl[3]", (13 + 6) / 15, 1.27, 5e-3)
# data at d <= 10^6 (printed in the text and figures; recomputed from reduced forms with
# /tmp/c07/cl.py and grp.py when the pickles are present)
import os, pickle
tp = "/tmp/c07/t1000000.pkl"
if os.path.exists(tp):
    t = pickle.load(open(tp, "rb")); N = len(t); cc = Counter(t.values()); ds = sorted(t)
    check("fundamental d <= 10^6", N, 303968, 0)
    check("3-part trivial share", cc[()] / N, 0.600, 5e-4)
    check("3-part Z/3 share", cc[(1,)] / N, 0.264, 5e-4)
    check("3-part Z/9 share", cc[(2,)] / N, 0.087, 5e-4)
    check("Z/9 count", cc[(2,)], 26458, 0); check("Z/3xZ/3 count", cc[(1, 1)], 2020, 0)
    check("ratio 13.1", cc[(2,)] / cc[(1, 1)], 13.1, 5e-2)
    check("3 | h share", sum(1 for v in t.values() if v) / N, 0.400, 5e-4)
    check("3-rank >= 2 share", sum(1 for v in t.values() if len(v) >= 2) / N, 0.0105, 5e-5)
    for X, val in [(10 ** 3, 1.551), (10 ** 4, 1.698), (10 ** 5, 1.799), (10 ** 6, 1.863)]:
        sel = [3 ** len(t[d]) for d in ds if d <= X]
        check(f"average #Cl[3] up to {X}", sum(sel) / len(sel), val, 5e-4)
    hp = "/tmp/c07/h1000000.pkl"
    if os.path.exists(hp):
        H = pickle.load(open(hp, "rb"))
        for p, val in [(3, 0.4002), (5, 0.2295), (7, 0.1569)]:
            check(f"share p | h, d<=10^6, p={p}", sum(1 for d in ds if H[d] % p == 0) / N, val, 5e-5)

# pass 2: exercise ex:v15-07-1 (p = 2) and ex:v15-07-2 (groups of order 27)
_prod2 = 1.0
for _i in range(1, 7):
    _prod2 *= 1 - 2.0 ** -_i
check("prod_{i<=6}(1-2^-i)", _prod2, 0.29335, 5e-6)
check("lower bound 0.29335*63/64", _prod2 * 63 / 64, 0.28876, 5e-6)
_cinf2 = 1.0
for _i in range(1, 200):
    _cinf2 *= 1 - 2.0 ** -_i
check("c_infty(2)", _cinf2, 0.2888, 5e-5)
check_true("0.2887 <= c_infty(2) <= 0.2934", 0.2887 <= _cinf2 <= 0.2934)
check("|Aut Z/27|", 27 * 2 / 3, 18, 1e-9)
check("|Aut Z/9 x Z/3|", 3 ** 5 * (2 / 3) ** 2, 108, 1e-9)
check("|GL_3(F_3)|", (27 - 1) * (27 - 3) * (27 - 9), 11232, 0)
check("3^9 (2/3)(8/9)(26/27)", 3 ** 9 * (2 / 3) * (8 / 9) * (26 / 27), 11232, 1e-6)
check("11232/18", 11232 / 18, 624, 0)

finish()
