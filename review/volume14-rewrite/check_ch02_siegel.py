#!/usr/bin/env python3
"""Volume 14, Chapter 2 (Siegel): printed numbers.

Tatuzawa's constants (0.655, 1/11, e^{11.2}) are quoted from his 1951 paper (Sources).
The chapter's other numbers are proved on the page. This script checks the class-number
example h(-p) against L(1, chi_p) = pi h / sqrt p for small p = 3 mod 4, the identity the
chapter cites from Volume 13.
"""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import check, check_true, finish
def legendre(a, p):
    t = pow(a % p, (p - 1) // 2, p); return -1 if t == p - 1 else t
def h_forms(D):
    """Class number of the discriminant D<0 by counting reduced forms."""
    h = 0; a = 1
    while 3 * a * a <= -D:
        for b in range(-a + 1, a + 1):
            if (b * b - D) % (4 * a) == 0:
                c = (b * b - D) // (4 * a)
                if c >= a and math.gcd(math.gcd(a, abs(b)), c) == 1 and not (b < 0 and (a == c)):
                    h += 1
        a += 1
    return h
for p in [7, 11, 19, 23, 31, 43, 47, 59, 67, 71, 79, 83, 103, 107, 127, 131, 139, 151, 163]:
    # Dirichlet: for p = 3 mod 4, p > 3: h(-p) = -(1/p) sum_{n<p} n (n/p)
    h = -sum(n * legendre(n, p) for n in range(1, p)) // p
    check(f"h(-{p}) forms vs Dirichlet", h_forms(-p), h, 0)
check("Tatuzawa threshold e^{11.2}", math.exp(11.2), 73130.4, 0.1)
# --- numbers printed by the rewrite (opening, examples, workshop, bridge, figures)
import numpy as np, mpmath as mp
from common import primes_upto
def h_dir(p): return -sum(n * legendre(n, p) for n in range(1, p)) // p
check("h(-167)", h_dir(167), 11, 0)
ps = [int(p) for p in primes_upto(2000) if p % 4 == 3 and p > 3]
check_true("h(-p)=1 for p<2000, p=3 mod 4 exactly at 7,11,19,43,67,163", [p for p in ps if h_dir(p) == 1] == [7, 11, 19, 43, 67, 163])
check_true("largest h(-p), p<2000, is h(-1559)=51", max((h_dir(p), p) for p in ps) == (51, 1559))
check("L(1,chi_163)", math.pi / math.sqrt(163), 0.246, 5e-4)
check("L(1,chi_167)", 11 * math.pi / math.sqrt(167), 2.674, 5e-4)
check("L(1,chi_7)", math.pi / math.sqrt(7), 1.187, 5e-4)
check("2+log 7", 2 + math.log(7), 3.946, 5e-4)
check_true("chi_7 partial sums 1,2,1,2,1,0,0", list(np.cumsum([legendre(a, 7) for a in range(1, 8)])) == [1, 2, 1, 2, 1, 0, 0])
# Siegel's function for chi_{-4}, chi_{-3}
def c4(n): return [0, 1, 0, -1][n % 4]
def c3(n): return [0, 1, -1][n % 3]
M = 41
def conv(a, b):
    c = [0] * M
    for i in range(1, M):
        for j in range(1, (M - 1) // i + 1): c[i * j] += a[i] * b[j]
    return c
one = [0] + [1] * (M - 1)
Fco = conv(conv(conv(one, [0] + [c4(n) for n in range(1, M)]), [0] + [c3(n) for n in range(1, M)]), [0] + [c4(n) * c3(n) for n in range(1, M)])
check_true("a_n of F for n<=40", {n: Fco[n] for n in range(1, M) if Fco[n]} == {1: 1, 4: 1, 9: 1, 13: 4, 16: 1, 25: 2, 36: 1, 37: 4})
L4 = lambda s: mp.dirichlet(s, [0, 1, 0, -1]); L3 = lambda s: mp.dirichlet(s, [0, 1, -1])
L12 = lambda s: mp.dirichlet(s, [0, 1, 0, 0, 0, -1, 0, -1, 0, 0, 0, 1])
check("L(1,chi_-3)", float(L3(1)), 0.6046, 5e-5); check("L(1,chi_12)", float(L12(1)), 0.7603, 5e-5)
check("log(2+sqrt3)/sqrt3", math.log(2 + math.sqrt(3)) / math.sqrt(3), 0.7603, 5e-5)
check("lambda", float(L4(1) * L3(1) * L12(1)), 0.361, 5e-4)
for s0, v, tol in [(0.5, -0.234, 5e-4), (0.9, -3.03, 5e-3), (0.99, -35.5, 0.05)]:
    check(f"F({s0})", float(mp.zeta(s0) * L4(s0) * L3(s0) * L12(s0)), v, tol)
check("zeta(1/2)", float(mp.zeta(0.5)), -1.460, 5e-4); check("L(1/2,chi_-4)", float(L4(0.5)), 0.668, 5e-4)
check("G(1/2)", float(mp.zeta(0.5) * L4(0.5)), -0.975, 5e-4)
check_true("r(n) for chi_-4, n<=25", [sum(c4(d) for d in range(1, n + 1) if n % d == 0) for n in range(1, 26)] ==
           [1, 1, 0, 1, 2, 0, 0, 1, 1, 2, 0, 0, 2, 0, 0, 1, 2, 1, 0, 2, 0, 0, 0, 0, 3])
check("T(163)", sum(legendre(a, 163) for a in range(1, 82)), 3, 0)
check("7 log^2 163", 7 * math.log(163) ** 2, 181.6, 0.05)
check("pi/(7 sqrt163 log^2 163)", math.pi / (7 * math.sqrt(163) * math.log(163) ** 2), 0.00135, 1e-5)
b1 = 0.99865; check("x^b/b / x at x=1e7, b=0.99865", 1e7 ** b1 / b1 / 1e7, 0.98, 0.005)
for p0, v in zip([7, 11, 19, 43, 67, 163], [3.32, 4.64, 6.86, 12.0, 16.2, 28.8]):
    check(f"upper bound at p={p0}", math.sqrt(p0) / math.pi * (2 + math.log(p0)), v, 0.05)
check_true("0.76 < sum_{n<=19} chi_-4(n)/n < 0.77", 0.76 < sum(c4(n) / n for n in range(1, 20)) < 0.77)
check("(log 1e7)^2", math.log(1e7) ** 2, 260, 0.5)
check("survivors of 2,3,5,7 in 1..100", sum(1 for n in range(1, 101) if all(n % p for p in (2, 3, 5, 7))), 22, 0)
check("100*(1/2)(2/3)(4/5)(6/7)", 100 / 2 * 2 / 3 * 4 / 5 * 6 / 7, 22.86, 0.005)
# psi(10^6;7,a)-x/6 and psi(10^7,chi_163)
N = 10**6; cls = [0.0] * 7
for p0 in primes_upto(N):
    p0 = int(p0); q0 = p0
    while q0 <= N: cls[q0 % 7] += math.log(p0); q0 *= p0
check_true("psi(1e6;7,a)-x/6 table", [round(cls[a] - N / 6) for a in range(1, 7)] == [-106, -148, 10, -80, 17, -119])
N = 10**7; res = [legendre(a, 163) for a in range(163)]; tot = {1: 0.0, -1: 0.0, 0: 0.0}
for p0 in primes_upto(N):
    p0 = int(p0); q0 = p0; l0 = math.log(p0)
    while q0 <= N: tot[res[q0 % 163]] += l0; q0 *= p0
check("psi(1e7,chi_163)", tot[1] - tot[-1], 9683, 1)
check("residue total", tot[1], 5004104, 1); check("non-residue total", tot[-1], 4994420, 1)
# ex:v14-extra-02-4 (tail and final interval)
_tail = math.pi / 4 - sum(c4(n) / n for n in range(1, 20))
check_true("0 < tail after 19 < 1/21 < 0.0477", 0 < _tail < 1 / 21 < 0.0477)
check_true("0.76 < pi/4 < 0.764+0.0477 < 0.812", 0.76 < math.pi / 4 < 0.764 + 0.0477 < 0.812)
check_true("partial sum through 19 < 0.764", sum(c4(n) / n for n in range(1, 20)) < 0.764)
finish()
