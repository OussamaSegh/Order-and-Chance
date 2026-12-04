#!/usr/bin/env python3
"""Volume 7, Chapter 12: dimensions, cover sums, mass distribution constants, weak convergence examples."""
import math
from common import check, check_true, finish
s = math.log(2) / math.log(3)
check("log 2/log 3", s, 0.631, 1e-3)
check("log 8/log 3", math.log(8) / math.log(3), 1.893, 1e-3)
check("log 9/log 10", math.log(9) / math.log(10), 0.954, 1e-3)
check_true("2^n 3^{-ns} = 1", all(abs(2**n * 3**(-n * s) - 1) < 1e-9 for n in range(1, 30)))
check("ratio s=1/2", 2 / math.sqrt(3), 1.155, 1e-3)
check("sum n=3, s=1/2", (2 / math.sqrt(3))**3, 1.54, 5e-3)
check("ratio s=3/4", 2 * 3**-0.75, 0.877, 1e-3)
check("sum n=3, s=3/4", (2 * 3**-0.75)**3, 0.675, 1e-3)
check_true("Cantor: 2^-k = (3^-k)^s and 3^s = 2", abs(3**s - 2) < 1e-12)
t = math.log(9) / math.log(10)
check("no digit 7: 2*10^s = 18", 2 * 10**t, 18, 1e-9)
check_true("carpet: 8^k (sqrt2 3^-k)^s = 2^(s/2)", abs(8**4 * (math.sqrt(2) * 3**-4)**(math.log(8) / math.log(3)) - 2**(math.log(8) / math.log(3) / 2)) < 1e-9)
m = 7
check_true("generalised carpet dimension below 2", math.log(m * m - 1) / math.log(m) < 2 and math.log(10**6 - 1) / math.log(10**3) > 1.9999)
check_true("|x - tau_M(x)| <= x^2/M", all(abs(x - max(-M, min(x, M))) <= x * x / M + 1e-12 for M in (1, 3) for x in [i / 10 for i in range(-100, 101)]))

# --- rewrite: opening, worked examples, workshop, new exercises ---
from statistics import NormalDist
Z = NormalDist()
check_true("Koch lengths (4/3)^n", [round((4/3)**n, 2) for n in range(5)] == [1.0, 1.33, 1.78, 2.37, 3.16])
check("Koch exponent log4/log3", math.log(4) / math.log(3), 1.262, 1e-3)
check_true("(4/3)^n = eps^(1-D), eps=3^-n", all(abs((4/3)**n - (3.0**-n)**(1 - math.log(4)/math.log(3))) < 1e-9 for n in range(10)))
for M, v in ((1, 0.3173), (2, 0.0455), (3, 0.0027)):
    check(f"P(|Z|>{M})", 2 * (1 - Z.cdf(M)), v, 1e-4)
check("99% point 2.576", Z.inv_cdf(0.995), 2.576, 1e-3)
check("Cauchy tail at 10", 1 - 2 / math.pi * math.atan(10), 0.063, 1e-3)
check("Cauchy 99% point", math.tan(0.495 * math.pi), 63.66, 1e-2)
check("trapezoid integral delta=0.01", 0.3 - 3 * 0.01, 0.27, 1e-12)
check("trapezoid integral delta=0.001", 0.3 - 3 * 0.001, 0.297, 1e-12)
for n, v in ((4, 0.46875), (10, 0.385), (100, 0.33835)):
    check(f"grid mean of x^2, n={n}", sum((k / n)**2 for k in range(1, n + 1)) / n, v, 1e-12)
    check(f"closed form (n+1)(2n+1)/6n^2, n={n}", (n + 1) * (2 * n + 1) / (6 * n * n), v, 1e-12)
for n, v in ((1, 1.0000), (100, 0.6827), (10000, 0.0797)):
    check(f"N(0,{n}) mass in [-10,10]", 2 * Z.cdf(10 / math.sqrt(n)) - 1, v, 1e-4)
for s, v in ((1, 0.997), (3, 0.683), (9, 0.261)):
    check(f"N(0,{s}^2) mass in [-3,3]", 2 * Z.cdf(3 / s) - 1, v, 1e-3)
check("segment n=10 s=1/2", 10**0.5, 3.16, 5e-3)
def greedy(eps, pts):
    pts = sorted(pts); cnt = 0; i = 0
    while i < len(pts):
        s = pts[i]; cnt += 1
        while i < len(pts) and pts[i] <= s + eps + 1e-15: i += 1
    return cnt
H = [0.0] + [1 / n for n in range(1, 10**6)]
check_true("workshop counts 5,18,58,185", [greedy(e, H) for e in (0.1, 0.01, 0.001, 0.0001)] == [5, 18, 58, 185])
check_true("gap 1/(n(n+1)) > 0.01 iff n <= 9", all((1 / (n * (n + 1)) > 0.01) == (n <= 9) for n in range(1, 50)))
H2 = [0.0] + [1 / n**2 for n in range(1, 10**5)]
check_true("mission counts 8,18,178", [greedy(e, H2) for e in (1e-2, 1e-3, 1e-6)] == [8, 18, 178])
check("2^(1/3)+2^(-2/3)", 2**(1/3) + 2**(-2/3), 1.9, 0.02)
check("P(|Z|>1.96)", 2 * (1 - Z.cdf(1.96)), 0.049996, 1e-6)
check("P(M_10<=1)", 1 - 0.9**10, 0.6513, 1e-4)
check("P(M_100<=1)", 1 - 0.99**100, 0.6340, 1e-4)
check("1-1/e", 1 - math.exp(-1), 0.6321, 1e-4)
w = complex(math.cos(math.pi/3), math.sin(math.pi/3)); apex = complex(0.5, math.sqrt(3)/6)
f = [lambda z: z/3, lambda z: 1/3 + w*z/3, lambda z: apex + w.conjugate()*z/3, lambda z: 2/3 + z/3]
check_true("Koch maps chain: f_i(1)=f_{i+1}(0)", all(abs(f[i](1) - f[i+1](0)) < 1e-12 for i in range(3)) and abs(f[3](1) - 1) < 1e-12)
check_true("sqrt2-1 never below 0.34 on convergents", min(q*q*abs(math.sqrt(2)-1-p/q) for p, q in [(1,2),(2,5),(5,12),(12,29),(29,70)]) > 0.34)
finish()
