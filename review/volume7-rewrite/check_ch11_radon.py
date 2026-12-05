#!/usr/bin/env python3
"""Volume 7, Chapter 11: likelihood ratio, the die, the maximal function of an indicator, variation estimates."""
from fractions import Fraction as F
import mpmath as mp
from common import check, check_true, finish
mp.mp.dps = 20
phi = lambda x: mp.exp(-x * x / 2) / mp.sqrt(2 * mp.pi)
m = mp.mpf("0.7")
check("E_P[L] = 1", float(mp.quad(lambda x: mp.exp(m * x - m * m / 2) * phi(x), [-mp.inf, 0, mp.inf])), 1, 1e-12)
check("relative entropy m^2/2", float(mp.quad(lambda x: (m * x - m * m / 2) * phi(x - m), [-mp.inf, 0, mp.inf])), float(m * m / 2), 1e-12)
check("Gaussian ratio e^{x-1/2}", float(phi(mp.mpf(2) - 1) / phi(2)), float(mp.exp(1.5)), 1e-12)
# die
faces = [1, 2, 3, 4, 5, 6]
avg = lambda S: F(sum(S), len(S))
check_true("odd 3, even 4", avg([1, 3, 5]) == 3 and avg([2, 4, 6]) == 4 and avg(faces) == F(7, 2))
check_true("Y = 3/2, 7/2, 11/2", [avg([1, 2]), avg([3, 4]), avg([5, 6])] == [F(3, 2), F(7, 2), F(11, 2)])
check_true("tower on B_1", avg([1, 2, 3, 4]) == F(5, 2) == (F(3, 2) * 2 + F(7, 2) * 2) / 4)
# maximal function of 1_[-1,1]
def M(x, steps=4000):
    best = 0
    for i in range(1, steps + 1):
        r = 6.0 * i / steps
        ov = max(0.0, min(1, x + r) - max(-1, x - r))
        best = max(best, ov / (2 * r))
    return best
for x in (1.0, 1.5, 3.0):
    check(f"Mf({x})", M(x), 1 / (abs(x) + 1), 2e-3)
check("Mf(0.4)", M(0.4), 1, 1e-9)
for t in (0.1, 0.25, 0.5):
    check_true(f"measure of Mf > {t} is 2/t - 2 <= 6/t", abs((2 / t - 2) - 2 * (1 / t - 1)) < 1e-12 and 2 / t - 2 <= 6 / t)
# variation exercise: (1/4) ln((6k+1)/(6k-1)) >= c/k with c = 1/12
check_true("log bound", all(mp.log(mp.mpf(6 * k + 1) / (6 * k - 1)) / 4 >= mp.mpf(1) / (12 * k) for k in range(1, 2000)))
check_true("1/x - 2x >= 1/(2x) for x <= 1/2", all(1 / x - 2 * x >= 1 / (2 * x) - 1e-12 for x in [i / 1000 for i in range(1, 501)]))
# biased coin fourth moment: E[(sum Y)^4] = n E Y^4 + 3n(n-1) (E Y^2)^2 <= 3n^2
p = F(1, 3)
EY2 = p * (1 - p)**2 + (1 - p) * p**2; EY4 = p * (1 - p)**4 + (1 - p) * p**4
check_true("fourth moment bound", all(n * EY4 + 3 * n * (n - 1) * EY2**2 <= 3 * n * n for n in range(1, 200)))
# ---- numbers added in the rewrite
import math
def cantor(x, depth=40):
    if x <= 0: return F(0)
    if x >= 1: return F(1)
    if depth == 0: return F(1, 2)
    if x < F(1, 3): return cantor(3 * x, depth - 1) / 2
    if x <= F(2, 3): return F(1, 2)
    return F(1, 2) + cantor(3 * x - 2, depth - 1) / 2
check_true("staircase values 1/4, 1/2, 3/4", cantor(F(1, 6)) == F(1, 4) and cantor(F(1, 2)) == F(1, 2) and cantor(F(5, 6)) == F(3, 4))
check_true("flat length after 1,2,3 stages", [1 - F(2, 3)**n for n in (1, 2, 3)] == [F(1, 3), F(5, 9), F(19, 27)])
check_true("stage lengths 2/3, 4/9, 8/27", [F(2, 3)**n for n in (1, 2, 3)] == [F(2, 3), F(4, 9), F(8, 27)])
check("(2/3)^4", float(F(2, 3)**4), 0.198, 1e-3)
check("U^2 law of [0,1/4]", math.sqrt(0.25), 0.5, 0)
check("U^2 average at 1/4, r=0.01", (math.sqrt(0.26) - math.sqrt(0.24)) / 0.02, 1.0002, 1e-4)
check("Gaussian ratio at 0", float(mp.exp(-0.5)), 0.61, 1e-2)
check("Gaussian ratio at 2", float(mp.exp(1.5)), 4.48, 1e-2)
check_true("signed charge values", (F(1, 2) - F(1, 8)) == F(3, 8))
Lq = [F(1, 12) / F(1, 6)] * 3 + [F(1, 4) / F(1, 6)] * 3
check_true("loaded die: L, E_P[L]=1, E_Q[X]=4.25", sum(Lq) / 6 == 1 and sum(F(i + 1) * Lq[i] for i in range(6)) / 6 == F(17, 4) == F(6, 12) + F(15, 4))
L2 = [F(1, 10) * 6] * 5 + [F(1, 2) * 6]
check_true("exercise loaded die: E_Q[X]=4.5 both ways", sum(L2) / 6 == 1 and sum(F(i + 1) * L2[i] for i in range(6)) / 6 == F(9, 2))
check_true("dP/dQ integrates to 1", 5 * F(1, 10) * F(5, 3) + F(1, 2) * F(1, 3) == 1)
check_true("three parts: F(2.5)=7/8", F(1, 4) + F(1, 2) + F(1, 4) * cantor(F(1, 2)) == F(7, 8))
check_true("Vitali: union 14, kept 10, bound 30", 9 + 5 == 14 and 6 + 4 == 10)
check_true("maximal: {Mf>1/10} has length 18, bound 60", 2 * (10 - 1) == 18 and 3 * 10 * 2 == 60)
check("atom ratio at r=0.01", (1 + 2 * 0.01) / (2 * 0.01), 51, 1e-9)
check_true("sqrt quotients 10 and 100", abs(0.01**-0.5 - 10) < 1e-9 and abs(0.0001**-0.5 - 100) < 1e-6)
check_true("omega^2 blocks", [F((k + 1)**3 - k**3, 48) for k in range(4)] == [F(1, 48), F(7, 48), F(19, 48), F(37, 48)]
           and [F((k + 1)**3 - k**3, 12) for k in range(2)] == [F(1, 12), F(7, 12)]
           and (F(1, 48) + F(7, 48)) / 2 == F(1, 12) and (F(19, 48) + F(37, 48)) / 2 == F(7, 12))
check_true("block formula (3k^2+3k+1)/(3n^2)", all(F(3 * k * k + 3 * k + 1, 3 * n * n) == F((k + 1)**3 - k**3, 3 * n * n) for n in range(1, 9) for k in range(n)))
check_true("block error < 2/n", all(F(2 * k + 1, n * n) < F(2, n) for n in range(1, 50) for k in range(n)))
check_true("staircase quotient (3/2)^n", all(cantor(F(1, 3**n)) * 3**n == F(3, 2)**n for n in range(8)))
check("(3/2)^7", 1.5**7, 17.1, 0.1)
s_ = math.log(2) / math.log(3)
check("s = log2/log3", s_, 0.631, 1e-3)
check_true("c(3^-n) = (3^-n)^s", all(abs(float(cantor(F(1, 3**n))) - (3.0**-n)**s_) < 1e-12 for n in range(8)))
check_true("c(1/4)=1/3", abs(float(cantor(F(1, 4))) - 1 / 3) < 1e-9)
check("(1/4)^s", 0.25**s_, 0.417, 1e-3)
check_true("1/2 x^s <= c(x) <= 2 x^s", all(0.5 * x**s_ <= float(cantor(F(x).limit_denominator(10**6))) <= 2 * x**s_ for x in [i / 997 for i in range(1, 998)]))
check_true("workshop lower bound (3/2)^n/8", all(F(1, 2**(n + 1)) / (4 * F(1, 3**n)) == F(3, 2)**n / 8 for n in range(10)))
# ---- second review pass
s_ = mp.log(2) / mp.log(3)
check("mission 1/2 (1/4)^s", float((mp.mpf(1) / 4)**s_ / 2), 0.209, 1e-3)
check("mission 2 (1/4)^s", float(2 * (mp.mpf(1) / 4)**s_), 0.834, 1e-3)
finish()
