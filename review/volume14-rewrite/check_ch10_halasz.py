#!/usr/bin/env python3
"""Volume 14, Chapter 10 (multiplicative functions): figure data."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import check, check_true, finish, primes_upto
import numpy as np

X = 10**7
P = primes_upto(X)
mu = np.ones(X + 1, dtype=np.int8)
lam = np.ones(X + 1, dtype=np.int8)
sq2 = np.zeros(X + 1, dtype=bool)         # n is a sum of two squares
for a in range(int(X**0.5) + 1):
    bmax = int((X - a * a) ** 0.5)
    b = np.arange(a, bmax + 1)
    sq2[a * a + b * b] = True
for p in P:
    p = int(p)
    mu[p::p] *= -1
    pk = p
    while pk <= X:
        lam[pk::pk] *= -1
        pk *= p
    if p * p <= X: mu[p*p::p*p] = 0
mu[0] = 0; lam[0] = 0; sq2[0] = False
check("sum mu to 1e7", int(mu[1:].astype(np.int64).sum()), 1037, 0)
check("sum lambda to 1e7", int(lam[1:].astype(np.int64).sum()), -842, 0)
check("squarefree density at 1e7", float((mu[1:] != 0).sum()) / X, 0.607929, 1e-6)
check("6/pi^2", 6 / math.pi**2, 0.607927, 1e-6)
check("sums of two squares density at 1e7", float(sq2[1:].sum()) / X, 0.1985, 1e-4)
# n^i and mu^2 n^i at 1e6
Y = 10**6
n = np.arange(1, Y + 1, dtype=float)
z = np.exp(1j * np.log(n))
check("|avg n^i| at 1e6", abs(z.sum()) / Y, 0.70711, 1e-5)
check("|avg mu^2 n^i| at 1e6", abs((z * (mu[1:Y + 1] != 0)).sum()) / Y, 0.42987, 1e-5)
check("1/|1+i|", 1 / math.sqrt(2), 0.7071, 1e-4)
check("6/pi^2/|1+i|", 6 / math.pi**2 / math.sqrt(2), 0.4299, 1e-4)

# ---- numbers added in the rewrite (Volume 1 style) ----
from fractions import Fraction
import mpmath as mp
from sympy import totient, isprime, factorint
musm = mu[1:].astype(np.int64)
check("M(30)", int(musm[:30].sum()), -3, 0)
check("M(100)", int(musm[:100].sum()), 1, 0)
check("squarefree <=100", int((musm[:100] != 0).sum()), 61, 0)
check("mu=+1 count <=100", int((musm[:100] == 1).sum()), 31, 0)
check("mu=-1 count <=100", int((musm[:100] == -1).sum()), 30, 0)
check("M(10^4)", int(musm[:10**4].sum()), -23, 0)
lamc = np.cumsum(lam[1:10**4 + 1].astype(np.int64))
check("L(100)", int(lamc[99]), -2, 0)
check("L(10^4)", int(lamc[-1]), -94, 0)
check("min L up to 10^4", int(lamc.min()), -128, 0)
check_true("L(x)<=0 for 2<=x<=10^4", bool((lamc[1:] <= 0).all()))
Mc = np.cumsum(musm[:10**4])
check_true("|M(x)|<=sqrt(x) for x<=10^4", bool((np.abs(Mc) <= np.sqrt(np.arange(1, 10**4 + 1))).all()))
P20 = [2, 3, 5, 7, 11, 13, 17, 19]
check("247/210", Fraction(1, 2) + Fraction(1, 3) + Fraction(1, 5) + Fraction(1, 7), Fraction(247, 210), 0)
check("2*247/210", 2 * 247 / 210, 2.352, 5e-4)
check("2(1/11+1/13+1/17+1/19)", 2 * (1/11 + 1/13 + 1/17 + 1/19), 0.559, 5e-4)
check("sum_{p<=20} 2/p", sum(2 / q for q in P20), 2.911, 5e-4)
Bmm = 0.2614972128476428
check("Meissel-Mertens B", Bmm, 0.2615, 5e-5)
check("2(loglog20+B)", 2 * (math.log(math.log(20)) + Bmm), 2.717, 5e-4)
check("2 loglog 20", 2 * math.log(math.log(20)), 2.19, 5e-3)
P6 = P[P <= 10**6].astype(float)
L6 = math.log(10**6)
check("log 10^6", L6, 13.8, 0.05)
check("sum_{p<=1e6} 1/p", float((1 / P6).sum()), 2.887, 5e-4)
check("2 sum_{p<=1e6} 1/p", float((2 / P6).sum()), 5.775, 5e-4)
D1 = lambda t: float(((1 - np.cos(t * np.log(P6))) / P6).sum())
check("1/log 1e6", 1 / L6, 0.0724, 5e-5)
check("D(1,n^it)^2, t=1/log x", D1(1 / L6), 0.233, 5e-4)
check("D(1,n^it)^2, t=10/log x", D1(10 / L6), 2.570, 5e-4)
check("D(1,n^it)^2, t=1", D1(1.0), 2.647, 5e-4)
check("loglog 1e6", math.log(L6), 2.63, 5e-3)
ts = np.linspace(-4, 4, 1601)
check("min_t D(mu,n^it)^2 on [-4,4] > 2.38", min(float(((1 + np.cos(t * np.log(P6))) / P6).sum()) for t in ts), 2.387, 5e-3)
check("1/|1+10i/log 1e6|", 1 / abs(1 + 10j / L6), 0.81, 5e-3)
check("10/log 1e6", 10 / L6, 0.724, 5e-4)
P7 = P.astype(float)
check("D(b,1;1e7)^2", float((1 / P7[P % 4 == 3]).sum()), 1.438, 5e-4)
check("(1/2) loglog 1e7", 0.5 * math.log(math.log(1e7)), 1.390, 5e-4)
check("b(n)=1 count <=100", int(sq2[1:101].sum()), 43, 0)
check("prod_{p<=7}(1-1/p^2)", float(np.prod([1 - 1 / q**2 for q in (2, 3, 5, 7)])), 0.627, 5e-4)
check("6/pi^2 (3 places)", 6 / math.pi**2, 0.608, 5e-4)
check("avg phi(n)/n to 100", sum(int(totient(n)) / n for n in range(1, 101)) / 100, 0.6083, 5e-5)
lx = math.log(1e7)
check("log 1e7", lx, 16.12, 5e-3)
check("loglog 1e7", math.log(lx), 2.78, 5e-3)
check("(loglog)^{5/4}", math.log(lx) ** 1.25, 3.59, 5e-3)
check("(log)^{1/4}", lx ** 0.25, 2.00, 5e-3)
check("corollary ratio at 1e7", math.log(lx) ** 1.25 / lx ** 0.25, 1.79, 5e-3)
Lthr = float(mp.findroot(lambda L: 5 * mp.log(mp.log(L)) - mp.log(L), 3e5))
check("threshold (loglog x)^5 = log x", Lthr, 3.3e5, 5e3)
check("Ci identity gamma+log10-Ci(10) (not printed; sanity)", float(mp.euler + mp.log(10) - mp.ci(10)), 2.925, 5e-4)
check("Landau K/sqrt(log 1e7)", 0.7642 / math.sqrt(lx), 0.1903, 5e-4)
# workshop: three completely multiplicative +-1 functions up to 2000
N = 2000
def walk(choose):
    f = [0] * (N + 1); f[1] = 1; S = [0] * (N + 1); S[1] = 1
    for n in range(2, N + 1):
        if isprime(n): f[n] = choose(n, S[n - 1])
        else:
            q = min(factorint(n)); f[n] = f[q] * f[n // q]
        S[n] = S[n - 1] + f[n]
    return f, S
_, Sl = walk(lambda q, s: -1)
fg, Sg = walk(lambda q, s: -1 if s >= 0 else 1)
f3, S3 = walk(lambda q, s: 1 if q == 3 else (1 if q % 3 == 1 else -1))
check("L(100) via walk", Sl[100], -2, 0)
check("max|L| <=2000", max(map(abs, Sl[1:])), 48, 0)
check_true("greedy first choices", [fg[q] for q in (2, 3, 5, 7, 11, 13)] == [-1, -1, -1, -1, -1, 1])
check("greedy max|S| <=100", max(map(abs, Sg[1:101])), 3, 0)
check("greedy max|S| <=1000", max(map(abs, Sg[1:1001])), 18, 0)
check("greedy max|S| <=2000", max(map(abs, Sg[1:2001])), 38, 0)
check_true("lambda_3 values 1..12", f3[1:13] == [1, -1, 1, 1, -1, -1, 1, -1, 1, 1, -1, 1])
check_true("lambda_3 sums 1..12", S3[1:13] == [1, 0, 1, 2, 1, 0, 1, 0, 1, 2, 1, 2])
def ones3(n):
    c = 0
    while n: c += (n % 3 == 1); n //= 3
    return c
check_true("S_{lambda_3}(n) = #digits 1 in base 3, n<=2000", all(S3[n] == ones3(n) for n in range(1, N + 1)))
check("first n with S=4", min(n for n in range(1, N + 1) if S3[n] == 4), 40, 0)
check("first n with S=5", min(n for n in range(1, N + 1) if S3[n] == 5), 121, 0)
check("first n with S=7", min(n for n in range(1, N + 1) if S3[n] == 7), 1093, 0)
check("max S_{lambda_3} <=2000", max(S3[1:]), 7, 0)
check("floor log_3(2*2000+1)", int(math.floor(math.log(4001, 3))), 7, 0)
check_true("S_{lambda_3} >= 0", min(S3[1:]) >= 0)
leg5 = lambda q: 1 if q % 5 in (1, 4) else -1
_, S5 = walk(lambda q, s: 1 if q == 5 else leg5(q))
m5 = max(map(abs, S5[1:201]))
check("max|S_{lambda_5}| <=200", m5, 4, 0)
check_true("argmax is 156 only", [n for n in range(1, 201) if abs(S5[n]) == m5] == [156] and S5[156] == 4)
check("(1111)_5", 1 + 5 + 25 + 125, 156, 0)
check("(3333)_5", 3 * 156, 468, 0)
check("(1300)_5", 125 + 3 * 25, 200, 0)
check("(110)_3", 9 + 3, 12, 0)

# bridge to Chapter 11 (second review): {1..10} and ten powers of two
A10 = range(1, 11); Q10 = [2 ** i for i in range(10)]
check("|A+A| for {1..10}", len({a + b for a in A10 for b in A10}), 19, 0)
check("|Q+Q| for 1,2,...,512", len({a + b for a in Q10 for b in Q10}), 55, 0)

finish()
