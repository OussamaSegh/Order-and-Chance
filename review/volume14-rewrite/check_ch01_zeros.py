#!/usr/bin/env python3
"""Volume 14, Chapter 1 (zeros and short intervals): printed numbers."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import check, check_true, finish, record_gaps
recs = record_gaps(10**9)
check("last record start below 1e9", recs[-1][0], 436273009, 0)
check("last record gap", recs[-1][1], 282, 0)
check("next prime after 436273009", recs[-1][0] + recs[-1][1], 436273291, 0)
check("first record", recs[0][1], 1, 0)
check_true("p=3 has gap 2", (3, 2) in recs)
check("(log p)^2 at the last record", math.log(436273009) ** 2, 396, 0.5)
check_true("(log p)^2 > gap for every record from p=23", all(math.log(p) ** 2 > g for p, g in recs if p >= 23))
check_true("(log p)^2 < gap at p=7 (gap 4)", math.log(7) ** 2 < 4)
print(len(recs), "records:", recs)
# Exercise carlsonnum / text: 4 sigma (1-sigma) at sigma = 0.9
check("4*0.9*0.1", 4 * 0.9 * 0.1, 0.36, 1e-12)
check("Ingham theta from c=1/6", (1 + 4 / 6) / (2 + 4 / 6), 5 / 8, 1e-12)
check("Huxley theta", 1 - 5 / 12, 7 / 12, 1e-12)
check("Guth-Maynard theta", 1 - 13 / 30, 17 / 30, 1e-12)

# ---- numbers added in the Volume 1 style rewrite ----
import numpy as np, mpmath as mp
from sympy import primepi, divisor_count, mobius, divisors, binomial
from common import primes_upto
# opening: primes in ]1e8, 1e8 + 1e8^0.76]
x = 10**8; h = int(x ** 0.76)
check("h = floor(x^0.76)", h, 1202264, 0)
check("primes in ]x,x+h]", int(primepi(x + h) - primepi(x)), 65212, 0)
check("h/log x", h / math.log(x), 65267, 0.5)
# layer cake example
xs = 1e4; bs = [0.5, 0.7, 0.9]
direct = sum(xs ** (b - 1) for b in bs)
cake = 3 * xs ** -0.5 + 2 * (xs ** -0.3 - xs ** -0.5) + (xs ** -0.1 - xs ** -0.3)
check("layer cake direct", direct, 0.4712, 5e-5); check("layer cake sliced", cake, 0.4712, 5e-5)
check("10^4^-0.3", xs ** -0.3, 0.0631, 5e-5); check("10^4^-0.1", xs ** -0.1, 0.3981, 5e-5)
# ten terms example
mp.mp.dps = 15
F = lambda t: abs(sum(mp.power(n, -1j * t) for n in range(11, 21))) ** 2
for T, v in [(10, 43.48), (60, 8.29), (100, 9.23), (1000, 9.87)]:
    check(f"mean |F|^2 on [0,{T}]", float(mp.quad(F, mp.linspace(0, T, max(2, T // 2) + 1)) / T), v, 0.006)
check("lemma bound at T=60", (60 + 80 * (1 + math.log(10))) * 10, 3242, 0.5)
check("integral on [0,60]", 60 * 8.29, 497, 1)
check("log(20/19)", math.log(20 / 19), 0.051, 5e-4)
# d^2 vs d4
d4 = lambda n: int(np.prod([binomial(e + 3, 3) for e in __import__('sympy').factorint(n).values()])) if n > 1 else 1
check("d4(12)", d4(12), 40, 0); check("d(12)^2", divisor_count(12) ** 2, 36, 0)
check("sum d^2/n n<=10", float(sum(divisor_count(n) ** 2 / n for n in range(1, 11))), 15.22, 0.005)
check("(1+log10)^4", (1 + math.log(10)) ** 4, 118.96, 0.005)
check("d(30)^2", divisor_count(30) ** 2, 64, 0); check("d4(30)", d4(30), 64, 0)
check("d(64)^2", divisor_count(64) ** 2, 49, 0); check("d4(64)", d4(64), 84, 0)
check_true("d^2 = d4 iff squarefree, n<=2000", all((divisor_count(n) ** 2 == d4(n)) == (mobius(n) != 0) for n in range(1, 2001)))
# P_2, P_3 ranges
u = np.linspace(0, 1, 100001)
P2 = (u ** 2 - u) / 2 + 1 / 12; P3 = u ** 3 / 6 - u ** 2 / 4 + u / 12
check("max P2", P2.max(), 1 / 12, 1e-9); check("min P2", P2.min(), -1 / 24, 1e-9)
check_true("|P3| < 0.009", abs(P3).max() < 0.009)
# first zero example
mp.mp.dps = 25
s = mp.mpc(0.5, 14.134725141734693790)
check("(|s|+2)^2", float((abs(s) + 2) ** 2), 260.6, 0.05)
S = mp.fsum(mp.power(n, -s) for n in range(1, 262)); corr = mp.power(261, 1 - s) / (s - 1)
check("partial re", float(S.real), -0.1997, 5e-5); check("partial im", float(S.imag), -1.1259, 5e-5)
check("|partial|", float(abs(S)), 1.143, 5e-4)
check("corr re", float(corr.real), 0.1690, 5e-5); check("corr im", float(corr.imag), 1.1297, 5e-5)
check("total re", float((S + corr).real), -0.0307, 5e-5); check("total im", float((S + corr).imag), 0.0038, 5e-5)
check("|total|", float(abs(S + corr)), 0.031, 5e-4); check("bound", 1.5 / math.sqrt(261), 0.093, 5e-4)
# mollifier example
check_true("b_n for X=10 up to 30", all(
    sum(int(mobius(d)) for d in divisors(n) if d <= 10) == {1: 1, 11: 1, 13: 1, 14: -1, 15: -1, 17: 1, 19: 1, 21: -1, 23: 1, 28: -1, 29: 1}.get(n, 0)
    for n in range(1, 31)))
mp.mp.dps = 15
M = lambda z: sum(int(mobius(d)) * mp.power(d, -z) for d in range(1, 11))
pts = mp.linspace(100, 140, 81)
check("mean |zeta-1|^2", float(mp.quad(lambda t: abs(mp.zeta(mp.mpc(0.8, t)) - 1) ** 2, pts) / 40), 1.14, 0.005)
check("mean |zeta M-1|^2", float(mp.quad(lambda t: abs(mp.zeta(mp.mpc(0.8, t)) * M(mp.mpc(0.8, t)) - 1) ** 2, pts) / 40), 0.17, 0.005)
vals = [abs(mp.zeta(mp.mpc(0.8, 100 + k * 0.01))) for k in range(4001)]
check_true("|zeta(0.8+it)| max > 3.5 and min near 0.3", max(vals) > 3.5 and 0.25 < min(vals) < 0.31)
# Carlson parabola values
check("4s(1-s) at 3/4", 4 * 0.75 * 0.25, 0.75, 1e-12)
# workshop
cnt = [int(primepi((n + 1) ** 2) - primepi(n * n)) for n in range(1, 301)]
check("min primes between squares n<=300", min(cnt), 2, 0)
check_true("count 2 exactly at n=1,2,3,5", [n for n in range(1, 301) if cnt[n - 1] == 2] == [1, 2, 3, 5])
check_true("cubes counts", [int(primepi((n + 1) ** 3) - primepi(n ** 3)) for n in range(1, 11)] == [4, 5, 9, 12, 17, 21, 29, 32, 39, 49])
check_true("fifth power counts", [int(primepi((n + 1) ** 5) - primepi(n ** 5)) for n in range(1, 6)] == [11, 42, 119, 273, 540])
check("1/(1-5/8)", 1 / (1 - 5 / 8), 2.67, 0.005); check("1/(1-7/12)", 1 / (1 - 7 / 12), 2.4, 1e-12)
check("1/(1-0.525)", 1 / (1 - 0.525), 2.11, 0.005)
# bridge
check("L(1,chi_163) = pi/sqrt(163)", math.pi / math.sqrt(163), 0.246, 5e-4)

check("Ingham exponent at 0.9: 3*0.1/1.1", 0.3/1.1, 0.273, 5e-4)
check("10^4^-0.4 (cost at beta=9/10)", 1e4**-0.1, 0.398107, 5e-7)
# ex:v14-extra-01-2
check("(10^12)^(-1/2)", 1e12**-0.5, 1e-6, 1e-12)
check("(10^12)^(-1/10)", 1e12**-0.1, 0.0631, 5e-5)
check_true("x^(-1/10)<0.01 iff x>10^20", (1e20*1.0001)**-0.1 < 0.01 < (1e20*0.9999)**-0.1)
check("(10^20)^(-1/2)", 1e20**-0.5, 1e-10, 1e-15)
finish()
