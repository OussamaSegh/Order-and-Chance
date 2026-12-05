#!/usr/bin/env python3
"""Volume 7, Chapter 5: Takagi's function at 1/2, 1/4, 1/3, its maximum, the slopes at 1/3."""
from fractions import Fraction as F
from common import check, check_true, finish
phi = lambda y: abs(y - round(y)) if not isinstance(y, F) else min(y - (y.numerator // y.denominator), 1 - (y - (y.numerator // y.denominator)))
def T(x, N=60): return sum(phi(2**n * x) / 2**n for n in range(N))
check_true("T(1/2) = 1/2", T(F(1, 2)) == F(1, 2))
check_true("T(1/4) = 1/2", T(F(1, 4)) == F(1, 2))
check("T(1/3) = 2/3", float(T(F(1, 3))), 2 / 3, 1e-12)
check_true("phi(2^n/3) = 1/3", all(phi(F(2**n, 3)) == F(1, 3) for n in range(40)))
check_true("phi(y)+phi(2y)/2 <= 1/2", all(phi(F(i, 997)) + phi(2 * F(i, 997)) / 2 <= F(1, 2) for i in range(998)))
check_true("T <= 2/3 on a grid", max(T(F(i, 1024), 12) for i in range(1025)) <= F(2, 3))
# slopes: s_n = sum_{k<n} eps_k, eps_k = +1 if frac(2^k x) < 1/2
x = F(1, 3); s = 0; slopes = []
for k in range(4):
    fr = (2**k * x) % 1
    s += 1 if fr < F(1, 2) else -1
    slopes.append(s)
print("slopes at 1/3:", slopes)
check_true("slopes 1,0,1,0", slopes == [1, 0, 1, 0])
# --- numbers added in the rewrite ---
import math
from math import gcd, sqrt
# opening: q_k listed by denominator, lengths 0.1*2^-k add to < 0.1
qs = [F(0), F(1)] + [F(p, q) for q in range(2, 40) for p in range(1, q) if gcd(p, q) == 1]
check_true("q_1..q_7 = 0,1,1/2,1/3,2/3,1/4,3/4", qs[:7] == [F(0), F(1), F(1,2), F(1,3), F(2,3), F(1,4), F(3,4)])
check_true("opening lengths sum < 0.1", sum(F(1, 10) / 2**k for k in range(1, 200)) < F(1, 10))
# Baire's game: keep second fifth unless it holds q_n, else fourth
a, b = F(0), F(1); I = []
for n in range(1, 7):
    q = qs[n - 1]; L = (b - a) / 5
    a, b = (a + 3 * L, a + 4 * L) if a + L <= q <= a + 2 * L else (a + L, a + 2 * L)
    I.append((a, b))
check_true("game intervals I_1..I_6", I == [(F(1,5),F(2,5)),(F(6,25),F(7,25)),(F(31,125),F(32,125)),(F(156,625),F(157,625)),(F(781,3125),F(782,3125)),(F(3908,15625),F(3909,15625))])
check_true("I_5 and I_6 decimals", float(I[4][0]) == 0.24992 and float(I[4][1]) == 0.25024 and float(I[5][0]) == 0.250112 and float(I[5][1]) == 0.250176)
# Takagi values and chords at 3/10
Tx = lambda x: T(x, 80)
check_true("T(3/8)=5/8, T(5/16)=5/8", Tx(F(3,8)) == F(5,8) and Tx(F(5,16)) == F(5,8))
sl = []
for k in range(1, 7):
    j = math.floor(F(3,10) * 2**k); u, v = F(j, 2**k), F(j + 1, 2**k)
    sl.append((Tx(v) - Tx(u)) / (v - u))
check_true("chord slopes at 3/10: 1,0,1,2,1,0", sl == [1, 0, 1, 2, 1, 0])
check("1+3pi/2", 1 + 1.5 * math.pi, 5.71, 0.005)
# E_2 examples
check_true("sqrt(1/100)=1/10 > 2/100", 0.1 > 0.02)
check_true("sawtooth slope 3 = 0.05/(1/60)", F(5,100) / F(1,60) == 3)
# Thomae near sqrt(2)/2: smallest denominator within delta
x0 = sqrt(2) / 2
def qmin(d):
    for q in range(1, 5000):
        for p in range(q + 1):
            if abs(p / q - x0) < d: return (p, q)
check_true("windows: 2/3, 5/7, 29/41", [qmin(0.1), qmin(0.01), qmin(0.001)] == [(2,3),(5,7),(29,41)])
# Liouville constant rounds
xl = sum(F(1, 10**math.factorial(k)) for k in range(1, 6))
check_true("round 1", 0 < xl - F(1,10) < F(1,10))
check_true("round 2", 0 < xl - F(11,100) < F(1,10**4))
check_true("round 3", 0 < xl - F(110001,10**6) < F(1,10**18))
# nonnormal example: 01 + three ones -> 01111, 4 of 5
check_true("01111: length 5 >= 4, 4/5 > 3/4", len("01111") >= 4 and F("01111".count("1"), 5) > F(3,4) and F("0111".count("1"),4) <= F(3,4))
# fat Cantor: bar (2^k+1)/2^(2k+1), total 1/2 + 2^(-k-1)
bar = F(1); 
for k in range(1, 8):
    bar = (bar - F(1, 4**k)) / 2
    check_true(f"bar stage {k}", bar == F(2**k + 1, 2**(2*k + 1)) and 2**k * bar == F(1,2) + F(1, 2**(k+1)) and bar <= F(1, 2**k))
check_true("gaps add to 1/2", sum(F(2**(k-1), 4**k) for k in range(1, 60)) < F(1,2))
check_true("mission c=1/5 removes 1/10", F(1,5) * F(1,2) == F(1,10))
# Takagi at fifths
blk = lambda x: sum(phi(2**n * x) / 2**n for n in range(4))
check_true("T(1/5)=8/15", blk(F(1,5)) / (1 - F(1,16)) == F(8,15))
check_true("T(2/5)=2/3", blk(F(2,5)) / (1 - F(1,16)) == F(2,3))
# Koch numbers quoted in the bridge
check_true("3*4^10 = 3145728", 3 * 4**10 == 3145728)
finish()
