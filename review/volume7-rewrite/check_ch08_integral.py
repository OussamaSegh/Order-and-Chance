#!/usr/bin/env python3
"""Volume 7, Chapter 8: the two limits of Exercise (two limits), Gaussian cosine integral, Dirichlet integral bounds."""
import mpmath as mp
from common import check, check_true, finish
mp.mp.dps = 25
a = lambda n: mp.quad(lambda x: (1 - x / n)**n * mp.exp(x / 2), mp.linspace(0, n, 21))
check("(a) n=10", float(a(10)), 1.51, 6e-3)
check("(a) n=100", float(a(100)), 1.93, 6e-3)
check("(a) limit 2", float(a(4000)), 2, 2e-3)
b = lambda n: mp.quad(lambda x: n * mp.sin(x / n) / (x * (1 + x * x)), [0, 1, 10, 100, 1000, mp.inf])
check("(b) limit pi/2", float(b(10**6)), float(mp.pi / 2), 1e-3)
for t in (0.5, 1, 3):
    check(f"I({t})", float(mp.quad(lambda x: mp.exp(-x * x) * mp.cos(t * x), [0, 3, mp.inf])), float(mp.sqrt(mp.pi) / 2 * mp.exp(-t * t / 4)), 1e-12)
    check(f"F({t})", float(mp.quad(lambda x: mp.exp(-t * x) * mp.sinc(x), [0, 10, 40, mp.inf])), float(mp.pi / 2 - mp.atan(t)), 1e-9)
check_true("(t+1)/(1+t^2) <= 2", max((t / 100 + 1) / (1 + (t / 100)**2) for t in range(0, 5000)) <= 2)
check_true("int over [k pi,(k+1)pi] of |sin t|/t >= 2/((k+1)pi)", all(mp.quad(lambda t: abs(mp.sin(t)) / t, [k * mp.pi, (k + 1) * mp.pi]) >= 2 / ((k + 1) * mp.pi) for k in range(1, 8)))
# figure: g_n = sqrt n on ]0,1/n[: integral over {g_n > M} is <= 1/sqrt n <= 1/M
check_true("escape figure bound", all(1 / mp.sqrt(n) <= mp.mpf(1) / M for M in (1, 2, 5) for n in range(M * M + 1, 200)))
# ---- rewrite: new printed numbers
import math
low = lambda m: sum(1 - math.sqrt(k / m) for k in range(1, m)) / m
for m, v in ((4, 0.2317), (10, 0.2895), (100, 0.3285), (1000, 0.3328)):
    check(f"Lebesgue lower sum of x^2, m={m}", low(m), v, 6e-5)
check("upper Lebesgue sum m=4", low(4) + 0.25, 0.4817, 6e-5)
check("Darboux L, 4 strips", sum((k / 4)**2 for k in range(4)) / 4, 7 / 32, 0)
check("Darboux U, 4 strips", sum((k / 4)**2 for k in range(1, 5)) / 4, 15 / 32, 0)
s = lambda n, x: min(n, math.floor(2**n / x) / 2**n)
table = {0.1: [1, 2, 3, 4], 0.3: [1, 2, 3, 3.3125], 0.5: [1, 2, 2, 2], 0.7: [1, 1.25, 1.375, 1.375], 0.9: [1, 1, 1, 1.0625]}
check_true("simple-function table for 1/x", all([s(n, x) for n in (1, 2, 3, 4)] == v for x, v in table.items()))
check("int -ln(1-x)/x = pi^2/6", float(mp.quad(lambda x: -mp.log(1 - x) / x, [0, 1])), float(mp.pi**2 / 6), 1e-10)
for n, v in ((2, 2), (3, 1.5), (10, 10 / 9), (100, 100 / 99)):
    check(f"int (1+x/n)^-n, n={n}", float(mp.quad(lambda x: (1 + x / n)**(-n), [0, 1, 10, mp.inf])), v, 1e-9)
check_true("(1+x/n)^n increasing in n", all((1 + x / (n + 1))**(n + 1) >= (1 + x / n)**n for x in (0.1, 1, 5, 30) for n in range(1, 60)))
check_true("first n with 0.99^n < 0.001 is 688", min(n for n in range(1, 2000) if 0.99**n < 0.001) == 688)
check_true("0.9^44 < 0.01 <= 0.9^43", 0.9**44 < 0.01 <= 0.9**43)
check("0.9^20 about 0.12", 0.9**20, 0.12, 2e-3)
check("Feynman t=1: ln 2", float(mp.quad(lambda x: (x - 1) / mp.log(x), [0, 1])), math.log(2), 1e-10)
check("Feynman t=3: ln 4", float(mp.quad(lambda x: (x**3 - 1) / mp.log(x), [0, 1])), math.log(4), 1e-10)
ws = lambda n: float(n * mp.quad(lambda x: x**n / (1 + x), [0, 0.9, 0.99, 0.999, 1]))
check("workshop n=1: 1-ln 2", ws(1), 1 - math.log(2), 1e-10)
for n, v in ((2, 0.3863), (5, 0.4509), (10, 0.4751), (100, 0.4975), (1000, 0.49975)):
    check(f"workshop n={n}", ws(n), v, 6e-5)
ms = lambda n: float(n * mp.quad(lambda x: x**n * mp.e**x, [0, 0.9, 0.99, 0.999, 1]))
for n, v in ((10, 2.280), (100, 2.665), (1000, 2.713)):
    check(f"mission n={n}", ms(n), v, 6e-4)
check_true("mission error about 2e/n", abs((math.e - ms(1000)) * 1000 / (2 * math.e) - 1) < 0.01)
check("dyadic exercise n=3", sum(k / 8 / 8 for k in range(8)), 7 / 16, 0)
for t in (0.5, 1, 2):
    check(f"H(t)=ln(1+t^2)/2 at {t}", float(mp.quad(lambda x: mp.exp(-x) * (1 - mp.cos(t * x)) / x, [0, 5, 20, mp.inf])), 0.5 * math.log(1 + t * t), 1e-9)
check("v7c08b value", 2 * math.log(2) - 1, 0.3863, 6e-5)
check_true("k_n tails: n/ln n > M forces n > M for M>=3", all(n > M for M in range(3, 50) for n in range(3, 400) if n / math.log(n) > M))
finish()
