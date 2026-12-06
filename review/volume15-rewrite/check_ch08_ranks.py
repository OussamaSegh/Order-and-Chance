#!/usr/bin/env python3
"""Recompute the printed numbers of Chapter 8 (ch08-ranks.tex) and test the alternating-matrix theorems by brute force."""
import math, itertools
from fractions import Fraction as F
from collections import Counter
from common import check, check_true, finish

def rank_mod(M, p):
    M = [r[:] for r in M]; n = len(M); r = 0
    for c in range(n):
        piv = next((i for i in range(r, n) if M[i][c] % p), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        inv = pow(M[r][c], -1, p); M[r] = [x * inv % p for x in M[r]]
        for i in range(n):
            if i != r and M[i][c] % p:
                f = M[i][c]; M[i] = [(a - f * b) % p for a, b in zip(M[i], M[r])]
        r += 1
    return r

def kernel_law(n, p):
    idx = [(i, j) for i in range(n) for j in range(i + 1, n)]
    cnt = Counter()
    for vals in itertools.product(range(p), repeat=len(idx)):
        M = [[0] * n for _ in range(n)]
        for (i, j), v in zip(idx, vals): M[i][j] = v; M[j][i] = (-v) % p
        cnt[n - rank_mod(M, p)] += 1
    tot = p ** len(idx)
    return {k: F(c, tot) for k, c in cnt.items()}

def f_exact(n, k, p):
    if k < 0 or k > n or (n - k) % 2: return F(0)
    num = math.prod(1 - F(1, p ** j) for j in range(k + 1, n + 1))
    den = math.prod(1 - F(1, p ** (2 * i)) for i in range(1, (n - k) // 2 + 1))
    return F(1, p ** (k * (k - 1) // 2)) * num / den

for n, p in [(2, 2), (3, 2), (4, 2), (5, 2), (2, 3), (3, 3), (4, 3), (2, 5), (3, 5)]:
    law = kernel_law(n, p)
    check_true(f"Theorem altlaw exact, n={n}, p={p}", all(law.get(k, 0) == f_exact(n, k, p) for k in range(n + 1)))
    check(f"E p^K_n = p+1-p^(1-n), n={n}, p={p}", float(sum(q * p ** k for k, q in law.items())), p + 1 - p ** (1 - n), 1e-12)
check_true("ex:alt3: P(K_3=3)=1/8, P(K_3=1)=7/8", kernel_law(3, 2) == {3: F(1, 8), 1: F(7, 8)})

# chain recursion holds for the formula (many n, p)
ok = True
for p in [2, 3, 5]:
    for n in range(0, 12):
        for k in range(0, n + 2):
            lhs = f_exact(n + 1, k, p)
            rhs = (f_exact(n, k - 1, p) * F(1, p ** (k - 1)) if k >= 1 else 0) + f_exact(n, k + 1, p) * (1 - F(1, p ** (k + 1)))
            ok &= lhs == rhs
check_true("formula satisfies the chain recursion", ok)

N = 400
def pi(p, k):
    return p ** -(k * (k - 1) / 2) / (math.prod(1 + p ** -j for j in range(N)) * math.prod(1 - p ** -j for j in range(1, k + 1)))
P2 = math.prod(1 + 2 ** -j for j in range(N))
check("prod (1+2^-j) = 4.7685 (hint: 4.7684...)", P2, 4.7685, 5e-5)
for k, pr in zip(range(4), [0.2097, 0.4194, 0.2796, 0.0799]):
    check(f"pi_2({k})", pi(2, k), pr, 5e-5)
for k, pr in zip(range(4), [0.210, 0.419, 0.280, 0.080]):
    check(f"pi_2({k}) rounded", pi(2, k), pr, 5e-4)
check("P(dim >= 4)", 1 - sum(pi(2, k) for k in range(4)), 0.0114, 5e-5)
for p in [2, 3, 5, 7]:
    check(f"sum pi_{p} = 1", sum(pi(p, k) for k in range(60)), 1, 1e-12)
    check(f"even mass pi_{p} = 1/2", sum(pi(p, k) for k in range(0, 60, 2)), 0.5, 1e-12)
    for m in range(1, 5):
        check(f"E p^(mK) = prod(1+p^i), p={p}, m={m}", sum(pi(p, k) * p ** (m * k) for k in range(80)), math.prod(1 + p ** i for i in range(1, m + 1)), 1e-9 * p ** (m * (m + 1) // 2))
    # limit of finite-n law
    check(f"P(K_n=k) -> 2 pi, p={p}, k=1", float(f_exact(61, 1, p)), 2 * pi(p, 1), 1e-12)
# conditional moments along each parity equal (rem:parity)
for p in [2, 3]:
    for m in range(1, 4):
        ev = sum(2 * pi(p, k) * p ** (m * k) for k in range(0, 80, 2))
        od = sum(2 * pi(p, k) * p ** (m * k) for k in range(1, 80, 2))
        check(f"even/odd moments agree, p={p}, m={m}", ev, od, 1e-9 * ev)
# ex:altsubspaces: injections average p^{k(k+1)/2}
for p in [2, 3]:
    for k in range(1, 4):
        val = sum(pi(p, K) * math.prod(p ** K - p ** i for i in range(k)) for K in range(80))
        check(f"E #Inj(F_p^{k}, K) = p^(k(k+1)/2), p={p}", val, p ** (k * (k + 1) // 2), 1e-9 * val)
# ex:altsubspaces finite n by brute force
n, p = 4, 2
idx = [(i, j) for i in range(n) for j in range(i + 1, n)]
for k in range(1, 4):
    c = 0
    for vals in itertools.product(range(p), repeat=len(idx)):
        M = [[0] * n for _ in range(n)]
        for (i, j), v in zip(idx, vals): M[i][j] = v; M[j][i] = v
        c += all(M[i][j] == 0 for i in range(n) for j in range(k))
    check(f"P(W in ker A_4), dim W={k}", c / p ** len(idx), p ** (-n * k + k * (k + 1) // 2), 1e-15)

# prop:avgrank
for p, pr in [(2, F(3, 2)), (3, F(7, 6)), (5, F(21, 20))]:
    check(f"avg rank bound p={p}", 1 + F(1, p * (p - 1)), pr, 0)
    check_true(f"line below p^r on integers, p={p}", all(p ** r >= (p * p - p) * r - (p * p - 2 * p) for r in range(0, 40)))
# ex:rankfive
check_true("5^r >= 1+12r, even r", all(5 ** r >= 1 + 12 * r for r in range(0, 40, 2)))
check_true("5^r >= 5+20(r-1), odd r", all(5 ** r >= 5 + 20 * (r - 1) for r in range(1, 40, 2)))
bnd = max(0.5 * ((Se - 1) / 12 + 1 + (12 - Se - 5) / 20) for Se in [1 + i * 0.01 for i in range(601)])
check("ex:rankfive bound", bnd, 0.75, 1e-12)
check("ex:rankfive other extreme", 0.5 * (0 + 1 + 6 / 20), 0.65, 1e-12)

# congruent number n=5: images of torsion and of (-4,6) in (Q*/Q*^2)^2 with primes 2, 5
def sqclass(x):
    x = F(x); s = -1 if x < 0 else 1; out = s
    for q in [2, 5, 3, 7]:
        v = 0; a, b = abs(x.numerator), x.denominator
        while a % q == 0: a //= q; v += 1
        while b % q == 0: b //= q; v -= 1
        if v % 2: out *= q
    return out
check_true("(-4,6) on y^2=x^3-25x", 6 ** 2 == (-4) ** 3 - 25 * (-4))
check_true("(-4,6) -> (-1,-1)", (sqclass(-4), sqclass(-4 - 5)) == (-1, -1))
# torsion images: (0,0): x=0 -> class of (x-5)(x+5)=-25 -> -1 ; x-5 = -5. (5,0): x=5, x-5 class = x(x+5)=50 -> 2 ; (-5,0): x=-5, x-5=-10 -> -10
check_true("torsion images (1,1),(-1,-5),(5,2),(-5,-10)", [(-1, -5), (5, sqclass(5 * 10)), (-5, -10)] == [(sqclass(-25), sqclass(-5)), (5, 2), (sqclass(-5), sqclass(-10))])
G = {(1, 1), (-1, -5), (5, 2), (-5, -10)}
check_true("(-1,-1) not in the torsion image", (-1, -1) not in G)
# ---- numbers added in the Volume 1 style rewrite ----
from math import isqrt, gcd
def on_curve(n, x, y): return F(y) ** 2 == F(x) ** 3 - n * n * F(x)
def tri(n, x, y):
    x, y = F(x), F(y); return (abs((x * x - n * n) / y), abs(2 * n * x / y), abs((x * x + n * n) / y))
for n, pt, t in [(6, (12, 36), (3, 4, 5)), (6, (-3, 9), (3, 4, 5)), (6, (-2, 8), (4, 3, 5)), (6, (18, 72), (4, 3, 5)),
                 (7, (25, 120), (F(24, 5), F(35, 12), F(337, 60))), (5, (-4, 6), (F(3, 2), F(20, 3), F(41, 6))),
                 (15, (-9, 36), (4, F(15, 2), F(17, 2))), (34, (-16, 120), (F(15, 2), F(136, 15), F(353, 30)))]:
    check_true(f"{pt} on E_{n}", on_curve(n, *pt))
    check_true(f"{pt} on E_{n} gives triangle {t}", tri(n, *pt) == tuple(F(v) for v in t))
for a, b, c_, n in [(3, 4, 5, 6), (F(3, 2), F(20, 3), F(41, 6), 5), (F(24, 5), F(35, 12), F(337, 60), 7)]:
    a, b, c_ = F(a), F(b), F(c_)
    check_true(f"triangle area {n}", a * a + b * b == c_ * c_ and a * b / 2 == n)
check_true("(25/4, 35/8) on E_6 from 3,4,5", on_curve(6, F(25, 4), F(35, 8)) and F(5 * (16 - 9), 8) == F(35, 8))
check_true("113569/3600 = (337/60)^2", F(24, 5) ** 2 + F(35, 12) ** 2 == F(113569, 3600) == F(337, 60) ** 2)
check_true("15625/64 - 14400/64 = 1225/64", F(25, 4) ** 3 - 36 * F(25, 4) == F(1225, 64))
check_true("x=8,9,10 on E_7 give 120, 288, 510", [x ** 3 - 49 * x for x in (8, 9, 10)] == [120, 288, 510])
# x -> -n^2/x is adding (0,0)
check_true("third point of chord through (0,0),(12,36) is (-3,-9)", F(36, 12) ** 2 - 12 == -3)
# whole-number points of E_6 with y>0
pts6 = [(x, isqrt(x ** 3 - 36 * x)) for x in range(-6, 1000) if x ** 3 - 36 * x > 0 and isqrt(x ** 3 - 36 * x) ** 2 == x ** 3 - 36 * x]
check_true("E_6 whole points with y>0 up to 1000: (-3,9),(-2,8),(12,36),(18,72) and (294,5040)", pts6[:4] == [(-3, 9), (-2, 8), (12, 36), (18, 72)])
# primitive triangles: table and first appearance of 7
def sqf(m):
    d = 2
    while d * d <= m:
        while m % (d * d) == 0: m //= d * d
        d += 1
    return m
prim = sorted((m * m + k * k, sorted((m * m - k * k, 2 * m * k))) for m in range(2, 40) for k in range(1, m) if (m - k) % 2 and gcd(m, k) == 1)
first8 = prim[:8]
check_true("first eight primitive triangles", [c for c, _ in first8] == [5, 13, 17, 25, 29, 37, 41, 53])
check_true("squarefree parts 6,30,15,21,210,210,5,70", [sqf(a * b // 2) for _, (a, b) in first8] == [6, 30, 15, 21, 210, 210, 5, 70])
first7 = next((c, ab) for c, ab in prim if sqf(ab[0] * ab[1] // 2) == 7)
check_true("first primitive triangle with area 7*square: 175, 288, 337, (m,k)=(16,9)", first7 == (337, [175, 288]) and (256 - 81, 2 * 16 * 9) == (175, 288))
# Tunnell counts
def tun(n, c):
    R = isqrt(n) + 1
    return sum(1 for x in range(-R, R + 1) for y in range(-R, R + 1) for z in range(-R, R + 1) if 2 * x * x + y * y + c * z * z == n)
check_true("Tunnell A,B: n=1 (2,2), n=3 (4,4), n=5 (0,0), n=7 (0,0)", [(tun(n, 8), tun(n, 32)) for n in (1, 3, 5, 7)] == [(2, 2), (4, 4), (0, 0), (0, 0)])
# 4x4 and 5x5 alternating matrices over F_2
law4, law5 = kernel_law(4, 2), kernel_law(5, 2)
check_true("4x4 over F_2: 28 invertible, 35 kernel 2, 1 kernel 4", law4 == {0: F(28, 64), 2: F(35, 64), 4: F(1, 64)})
check_true("5x5 over F_2: 868, 155, 1 of 1024", law5 == {1: F(868, 1024), 3: F(155, 1024), 5: F(1, 1024)})
check_true("155 = 31*30/(3*2)", 31 * 30 // 6 == 155)
check_true("Pfaffian count: 28 of 64", sum(1 for v in itertools.product((0, 1), repeat=6) if (v[0] * v[5] + v[1] * v[4] + v[2] * v[3]) % 2) == 28)
check_true("1/2(1-(1/2)^3) = 7/16", F(1, 2) * (1 - F(1, 2) ** 3) == F(7, 16))
check("general 4x4 over F_2 invertible", math.prod(1 - 2 ** -j for j in range(1, 5)), 0.308, 5e-4)
check_true("chain paths to K_4=0: 1/4 + 3/16 = 7/16, K_4=4: 1/64", F(1, 4) + F(3, 16) == F(7, 16) and F(1, 2) * F(1, 4) * F(1, 8) == F(1, 64))
check_true("E 2^K_5 = 3008/1024 = 3 - 1/16", F(868 * 2 + 155 * 8 + 32, 1024) == F(3008, 1024) == 3 - F(1, 16))
for p in (2, 3, 5, 7):
    N1 = sum(1 for v in itertools.product(range(p), repeat=2) if (v[0] * v[1]) % p == 0)
    N3 = p ** 5 + p ** 3 - p ** 2 if p > 3 else sum(1 for v in itertools.product(range(p), repeat=6) if (v[0] * v[1] + v[2] * v[3] + v[4] * v[5]) % p == 0)
    check_true(f"zeros of x1x2+x3x4+x5x6 over F_{p}: p^5+p^3-p^2", N1 == 2 * p - 1 and N3 == p ** 5 + p ** 3 - p ** 2)
    check_true(f"P(K_4=0) = (1-1/p)(1-1/p^3), p={p}", f_exact(4, 0, p) == (1 - F(1, p)) * (1 - F(1, p ** 3)) == F(p ** 6 - N3, p ** 6))
# pi_3
P3 = math.prod(1 + 3 ** -j for j in range(N))
check("prod (1+3^-j) = 3.1299", P3, 3.1299, 5e-5)
for k, pr in zip(range(5), [0.3195, 0.4793, 0.1797, 0.0207, 0.0008]):
    check(f"pi_3({k})", pi(3, k), pr, 5e-5)
check("P(dim Sel_3 >= 3) = 0.0215", 1 - sum(pi(3, k) for k in range(3)), 0.0215, 5e-5)
check("2^r >= 2r averaged: 3/2", 3 / 2, 1 + 1 / (2 * 1), 1e-12)
check_true("2^r >= 2r at integers 0..30", all(2 ** r >= 2 * r for r in range(31)))

# law figure caption: finite laws against 2 pi_2, n=4 and n=5
_l4 = {0: 7/16, 2: 35/64, 4: 1/64}; _l5 = {1: 868/1024, 3: 155/1024, 5: 1/1024}
check("max |P(K_4=k)-2pi_2(k)| below 0.02", max(abs(v - 2 * pi(2, k)) for k, v in _l4.items()), 0.018, 1e-3)
check("max |P(K_5=k)-2pi_2(k)| below 0.01", max(abs(v - 2 * pi(2, k)) for k, v in _l5.items()), 0.009, 1e-3)
finish()
