#!/usr/bin/env python3
"""Volume 7, Chapter 2: Dottie number, Newton digits, the 5-adic square root of -1, the map of Exercise 2.9."""
from fractions import Fraction as F
import mpmath as mp
from common import check, check_true, finish
mp.mp.dps = 60
x = mp.mpf(1)
for _ in range(400): x = mp.cos(x)
check("Dottie number", float(x), 0.7390851332, 5e-11)
check("sin 1 < 0.85", float(mp.sin(1)), 0.8415, 1e-4)
check("sin x* about 0.67", float(mp.sin(x)), 0.67, 5e-3)
check("steps per decimal digit about six", float(1 / -mp.log10(mp.sin(x))), 6, 0.3)
check("cos 2 <= -1/3", float(mp.cos(2)) <= -1/3 and 1, 1, 0)
# Newton for sqrt 2 from 2. The printed caps start at 0.586 and round each step up.
caps = [mp.mpf('0.586'), mp.mpf('0.122'), mp.mpf('0.0053'), mp.mpf('1.0e-5'), mp.mpf('3.6e-11'), mp.mpf('4.6e-22')]
e = caps[0]
for cap in caps[1:]:
    e = e * e / (2 * mp.sqrt(2))
    check_true(f"printed cap {cap} dominates the rounded chain", e <= cap)
xs = mp.mpf(2)
for _ in range(5): xs = (xs + 2 / xs) / 2
err = xs - mp.sqrt(2)
check_true("x_5 has 23 matching decimals", mp.mpf(10) ** -25 < err < mp.mpf(10) ** -24 and -mp.log10(err) < mp.mpf('24.1'))
check("e_1 = 3/2 - sqrt 2", float(mp.mpf(3) / 2 - mp.sqrt(2)), 0.086, 1e-3)
# Hensel, Exercise 2.7
T = lambda v: v - 4 * (v * v + 1)
check_true("T(2) = -18 = 7 mod 25", T(2) == -18 and T(2) % 25 == 7)
check_true("T(7) = -193 = 57 mod 125", T(7) == -193 and T(7) % 125 == 57)
check_true("57^2+1 = 26*125", 57 ** 2 + 1 == 3250 == 26 * 125)
check_true("57 = 2 + 1*5 + 2*25", 57 == 2 + 5 + 50)
# 5-adic examples of Example 2.2(d)
def v5(fr):
    n, d, v = fr.numerator, fr.denominator, 0
    while n % 5 == 0: n //= 5; v += 1
    while d % 5 == 0: d //= 5; v -= 1
    return v
check_true("|50|_5 = 1/25, |3/10|_5 = 5, |7|_5 = 1", (v5(F(50)), v5(F(3, 10)), v5(F(7))) == (2, -1, 0))
check_true("1 + 5^10 is nearly ten million away", 9.7e6 < 5 ** 10 < 1e7)
# Exercise 2.9: digits of 1/3 in Z_2 and its image 11/12; bounds of (b) on integers
N = 40; inv3 = pow(3, -1, 2 ** N)
digits = [(inv3 >> k) & 1 for k in range(N)]
check_true("digits of 1/3 in Z_2: 1,1,0,1,0,1,...", digits[:8] == [1, 1, 0, 1, 0, 1, 0, 1])
phi = lambda ds: sum(F(2 * a, 3 ** (k + 1)) for k, a in enumerate(ds))
check("phi(1/3) = 11/12", float(phi(digits)), 11 / 12, 1e-12)
ok = True
for a in range(64):
    for b in range(a):
        j = ((a - b) & -(a - b)).bit_length() - 1
        da = [(a >> k) & 1 for k in range(8)]; db = [(b >> k) & 1 for k in range(8)]
        d = abs(phi(da) - phi(db))
        ok &= F(1, 3 ** (j + 1)) <= d <= F(1, 3 ** j)
check_true("3^(-j-1) <= |phi(x)-phi(y)| <= 3^(-j)", ok)
# Opening presses
import math
seq = [1.0]
for _ in range(6): seq.append(math.cos(seq[-1]))
check_true("presses from 1: 0.5403 0.8576 0.6543 0.7935 0.7014 0.7640", [round(t, 4) for t in seq[1:]] == [0.5403, 0.8576, 0.6543, 0.7935, 0.7014, 0.7640])
rows = {0: [1, 0.5403, 0.8576, 0.6543, 0.7935, 0.7014], 100: [0.8623, 0.6507, 0.7957, 0.6998, 0.7650, 0.7214], -3: [-0.9900, 0.5487, 0.8532, 0.6576, 0.7915, 0.7028]}
for x0, printed in rows.items():
    t = [float(x0)]
    for _ in range(6): t.append(math.cos(t[-1]))
    check_true(f"workshop row from {x0}", all(abs(a - b) < 6e-5 for a, b in zip(t[1:], printed)))
check("sin(0.1)/0.1", math.sin(0.1) / 0.1, 0.9983, 1e-4)
# three distances
check_true("(1,2),(4,6): 7, 5, 4", (3 + 4, math.hypot(3, 4), max(3, 4)) == (7, 5.0, 4))
# 3-adic
def v3(n):
    k = 0
    while n % 3 == 0: n //= 3; k += 1
    return k
check_true("|1..10|_3", [F(1, 3 ** v3(n)) for n in range(1, 11)] == [1, 1, F(1, 3), 1, 1, F(1, 3), 1, 1, F(1, 9), 1])
check_true("|54|_3 = 1/27; ball about 1 radius 1/9 in [0,30]", v3(54) == 3 and [x for x in range(31) if (x - 1) % 9 == 0] == [1, 10, 19, 28])
check_true("d(2,5), d(5,29), d(2,29) = 1/3, 1/3, 1/27", (v3(3), v3(24), v3(27)) == (1, 1, 3))
# powers
check("max t - t^2", max(t / 10000 - (t / 10000) ** 2 for t in range(10001)), 0.25, 1e-9)
check("2^(-1/3)", 2 ** (-1 / 3), 0.794, 5e-4)
# Kuratowski
fx = lambda x: [abs(x - s) - abs(s) for s in (0, 1, 3)]
check_true("f_0, f_1, f_3", (fx(0), fx(1), fx(3)) == ([0, 0, 0], [1, -1, -1], [3, 1, -3]))
# 1/3 in Z_5
check_true("residues of 1/3 mod 5^n: 2, 17, 42, 417", [pow(3, -1, 5 ** n) for n in range(1, 5)] == [2, 17, 42, 417])
r = pow(3, -1, 5 ** 10)
check_true("digits 2,3,1,3,1,3,...", [(r // 5 ** k) % 5 for k in range(8)] == [2, 3, 1, 3, 1, 3, 1, 3])
# linear system
p = (F(0), F(0)); pts = [p]
for _ in range(5): p = (p[1] / 2 + 1, p[0] / 4 + 2); pts.append(p)
check_true("iterates (1,2),(2,9/4),(17/8,5/2),(9/4,81/32),(145/64,41/16)", pts[1:] == [(1, 2), (2, F(9, 4)), (F(17, 8), F(5, 2)), (F(9, 4), F(81, 32)), (F(145, 64), F(41, 16))])
check("bound 18/(7*32)", 18 / (7 * 32), 0.08, 0.005)
check("true error after five steps", float(max(F(16, 7) - pts[5][0], F(18, 7) - pts[5][1])), 0.02, 0.001)
# a priori count and real error
check("steps promised by a priori bound", math.log(5e-7 * 0.15) / math.log(0.85), 101, 0.1)
t = 0.0
for _ in range(36): t = math.cos(t)
check_true("error after 36 steps from 0 below 3e-7", abs(t - float(x)) < 3e-7)
# cos bounds
check_true("cos 1.5 lower bound > 0.07", 1 - 1.125 + 0.2109375 - 0.0158204 > 0.07 and 1.5 ** 6 / 720 <= 0.0158204)
c16 = 1 - 1.28 + 0.2730667 - 0.0233016 + 0.0010653
check_true("cos 1.6 upper bound < -0.029, roundings in the safe direction", c16 < -0.029 and 1.6 ** 4 / 24 <= 0.2730667 and 1.6 ** 6 / 720 >= 0.0233016 and 1.6 ** 8 / 40320 <= 0.0010653)
check_true("1.5 < pi/2 < 1.6", 1.5 < math.pi / 2 < 1.6)
# Hausdorff and the mission
check("e^(-1/e)", math.exp(-1 / math.e), 0.692, 5e-4)
w = 0.0; ws = []
for _ in range(60): w = math.exp(-w); ws.append(w)
check("omega", w, 0.5671432, 1e-7)
check_true("iterates from 0: 1, 0.3679, 0.6922, 0.5005, 0.6062, 0.5454", [round(v, 4) for v in ws[:6]] == [1.0, 0.3679, 0.6922, 0.5005, 0.6062, 0.5454])
check("arctan 2000 - arctan 1000", math.atan(2000) - math.atan(1000), 0.0005, 1e-6)
# Exercise ch02:ex:hausdorffcantor: d_H(C_n,C) = 3^-n/6 by gap midpoints, a priori bound 3^-n/4
for n in range(5):
    check_true(f"d_H(C_{n},C) = half the largest gap = 3^-n/6", F(1, 2) * F(1, 3 ** (n + 1)) == F(1, 6 * 3 ** n))
    check_true(f"a priori bound 3^-n/4 is 3/2 times it (n={n})", F(1, 4 * 3 ** n) / F(1, 6 * 3 ** n) == F(3, 2))
check_true("sin 1 <= 101/120 < 0.85", mp.sin(1) <= mp.mpf(101) / 120 < mp.mpf('0.85'))
finish()
