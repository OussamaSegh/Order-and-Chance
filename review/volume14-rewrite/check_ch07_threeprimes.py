#!/usr/bin/env python3
"""Volume 14, Chapter 7 (three primes): figure data and the explicit bound."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import check, check_true, finish, primes_upto
import numpy as np

M = 100000
lam = np.zeros(M + 1)
P = primes_upto(M)
for p in P:
    q = int(p)
    while q <= M:
        lam[q] = math.log(int(p)); q *= int(p)
L = 1 << 19
F = np.fft.rfft(lam, L)
R = np.fft.irfft(F**3, L)[:M + 1]     # R(N) for N <= M (no wrap: 3M < L)
# exact check of one value
N0 = 1001
direct = sum(lam[a] * lam[b] * lam[N0 - a - b] for a in range(1, N0) if lam[a] for b in range(1, N0 - a) if lam[b])
check("R(1001) FFT vs direct", R[N0], direct, 1e-6 * direct)
BIG = primes_upto(10**6)
tail = np.prod(1 + 1 / (BIG.astype(float) - 1)**3)
def sing(N):
    s = tail
    m = N
    for p in BIG:
        p = int(p)
        if p * p > m: break
        if m % p == 0:
            s *= (1 - 1 / (p - 1)**2) / (1 + 1 / (p - 1)**3)
            while m % p == 0: m //= p
    if m > 1:
        s *= (1 - 1 / (m - 1)**2) / (1 + 1 / (m - 1)**3)
    return s
ratio = lambda N: R[N] / (0.5 * sing(N) * N * N)
for N, v in [(1001, 0.945), (10001, 0.993), (99001, 0.998)]:
    check(f"ratio at N={N}", ratio(N), v, 0.0006)
S = [sing(N) for N in range(1001, 99002, 1000)]
check("min singular series", min(S), 1.47, 0.006)
check("max singular series", max(S), 2.3, 0.01)
check("sup over odd N (tail includes p=2)", tail, 2.30, 0.01)
# Borozdin's bound 3^(3^15): number of digits
check("digits of 3^(3^15) / 10^6", 3**15 * math.log10(3) / 1e6, 6.85, 0.01)

# ---- numbers printed in the rewritten chapter text ----
import cmath
from math import gcd
pr = set(int(p) for p in P)
def r3(N):
    return sum(1 for a in range(2, N) if a in pr for b in range(2, N - a) if b in pr and (N - a - b) in pr)
def r2(n):
    return sum(1 for a in range(2, n) if a in pr and (n - a) in pr)
for N, v in [(21, 19), (999, 4497), (1001, 6468), (1003, 6453), (1005, 4239), (23, 21), (25, 21)]:
    check(f"r_3({N})", r3(N), v, 0)
check("r_2(780)", r2(780), 88, 0); check("r_2(800)", r2(800), 42, 0)
check("88/42", 88 / 42, 2.10, 0.005); check("24/11", 24 / 11, 2.18, 0.005)
phi = lambda q: sum(1 for r in range(1, q + 1) if gcd(r, q) == 1)
vals = [(phi(q) / q**0.75, q) for q in range(1, 5000)]
check("min phi(q)/q^(3/4)", min(vals)[0], 0.5217, 0.00005); check_true("argmin is q=6", min(vals)[1] == 6)
check("2^(1/4)/2", 2**0.25 / 2, 0.595, 0.0005); check("3^(1/4)*2/3", 3**0.25 * 2 / 3, 0.877, 0.0005)
def mob(q):
    m, k = q, 0
    for p in range(2, q + 1):
        if m % p == 0:
            m //= p; k += 1
            if m % p == 0: return 0
    return (-1)**k
def cq(q, N): return round(sum(cmath.exp(2j * math.pi * r * N / q) for r in range(1, q + 1) if gcd(r, q) == 1).real)
check_true("c_6(N), N=0..5", [cq(6, N) for N in range(6)] == [2, 1, -1, -2, -1, 1])
ps = [sum(mob(q) * cq(q, 21) / phi(q)**3 for q in range(1, Q + 1)) for Q in (1, 2, 3, 5, 6, 7)]
for got, v in zip(ps, [1, 2, 1.75, 1.77, 1.52, 1.49]): check("partial sums of S(21)", got, v, 0.006)
check("S(21) to q=7", ps[-1], 1.4878, 0.00005)
check("S(21) to q<=42", sum(mob(q) * cq(q, 21) / phi(q)**3 for q in range(1, 43)), 1.4851, 0.00005)
check("S(21)", sing(21), 1.4845, 0.00005)
check("S(1001)", sing(1001), 2.1857, 0.00005)
check("half S(1001) 1001^2 /1e6", 0.5 * sing(1001) * 1001**2 / 1e6, 1.0950, 0.00005)
check("S(1005)", sing(1005), 1.4156, 0.00005)
check("ratio at N=1005", ratio(1005), 0.995, 0.0006)
for N, v in [(1, 2.301), (9, 1.534), (15, 1.416), (105, 1.370)]:
    check(f"S({N})", sing(N), v, 0.0006)
def Salpha(a, N=1000): return sum(lam[n] * cmath.exp(2j * math.pi * n * a) for n in range(1, N + 1))
check("psi(1000)", Salpha(0).real, 996.68, 0.005)
check("S(1/2)", Salpha(0.5).real, -984.20, 0.005)
for a, v in [(1/3, -488.45 - 6.20j), (1/4, 4.85 - 8.71j), (1/5, -258.26 + 28.69j)]:
    check(f"S({a:.3f})", abs(Salpha(a) - v), 0, 0.006)
check("r_3(1001)/main term in log^3", r3(1001) / (sing(1001) * 1001**2 / (2 * math.log(1001)**3)), 1.95, 0.006)
check("workshop: 64 N L^-9 at N=1e6", 64 * 1e6 * math.log(1e6)**-9, 0.0035, 0.0002)
bb = np.linspace(-6, 6, 2001) / 1000
side = [abs(Salpha(1/3 + x)) for x in bb if abs(x * 1000) > 1]
check("max |S(1/3+b)| for |N b|>1 (below 115)", max(side), 114.5, 0.5)
# second review: "about a third fewer" and "drops by about a third"
check("r3(999)/r3(1001)", 4497 / 6468, 2 / 3, 0.04)
check("r3(1005)/r3(1003)", 4239 / 6453, 2 / 3, 0.04)
check("S(1005)/S(1001)", sing(1005) / sing(1001), 2 / 3, 0.03)
check("phi(6)/6^(3/4) times 64 (more than 30)", 64 * 2 / 6 ** 0.75, 33.4, 0.05)
finish()
