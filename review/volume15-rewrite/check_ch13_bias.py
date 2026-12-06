#!/usr/bin/env python3
"""Recompute the printed numbers of Chapter 13 (ch13-bias.tex, ra-bias.tex).
Slow parts (the race to 10^9, the Lemke Oliver-Soundararajan count) are in race_mod4.py and lastdigit.py; their outputs are
compared here if passed as files: python3 check_ch13_bias.py race.txt lastdigit.txt"""
import sys, math, re, numpy as np, mpmath
from scipy import special, integrate
from common import check, check_true, finish
from lchi4_zeros import zeros, L
g = 0.5772156649015329
check("L(1, chi_-4) = pi/4", float(L(1)), math.pi / 4, 1e-12)
Lp = float(mpmath.diff(L, 1)); check("L'(1) = 0.19290", Lp, 0.19290, 5e-6)
V = math.log(4 / math.pi) - g + 2 * Lp / (math.pi / 4)
check("V = 0.15557", V, 0.15557, 5e-6); check("sqrt V = 0.394", math.sqrt(V), 0.394, 5e-4)
check("Chebyshev bound 1 - V/2 >= 0.92", 1 - V / 2, 0.92, 5e-3)
check("head start in standard deviations ~ 2.5", 1 / math.sqrt(V), 2.5, 0.05)
z = np.array(zeros(300))
for got, pr in zip(z[:7], [6.0209, 10.2438, 12.9881, 16.3426, 18.2920, 21.4506, 23.2784]):
    check(f"ordinate {pr}", got, pr, 5e-5)
r = np.sqrt(.25 + z ** 2)
for k, pr in enumerate([0.3310, 0.1950, 0.1539, 0.1223, 0.1093, 0.0932, 0.0859]):
    check(f"2/|rho_{k+1}|", 2 / r[k], pr, 5e-5)
cs = np.cumsum(2 / r[:7])
for k, pr in enumerate([0.3310, 0.5260, 0.6799, 0.8022, 0.9115, 1.0047]):
    check(f"partial sum {k+1}", cs[k], pr, 1.5e-4)
check_true("least k with sum > 1 is 6", int(np.argmax(cs > 1)) + 1 == 6)
check("203 positive ordinates below 300", len(z), 203, 0)
check("3130 positive ordinates below 3000 (Riemann-von Mangoldt main term)", 3000 / (2 * math.pi) * math.log(4 * 3000 / (2 * math.pi * math.e)), 3130, 3)
tail = V - np.sum(2 / r ** 2)
phi = lambda x: np.prod(special.j0(2 * x / r)) * math.exp(-tail * x * x / 2)
delta = 0.5 + integrate.quad(lambda x: math.sin(x) / x * phi(x), 0, 200, limit=2000)[0] / math.pi
check("delta(4;3,1) = 0.99593", delta, 0.99593, 5e-6)
check("mass left of 0 ~ 0.0041", 1 - delta, 0.0041, 5e-5)
xs = np.linspace(0.01, 200, 200000)
check_true("|J0(x)| <= sqrt(2/(pi x))", bool(np.all(np.abs(special.j0(xs)) <= np.sqrt(2 / (np.pi * xs)) + 1e-12)))
check("first zeta zero 14.13", float(mpmath.zetazero(1).imag), 14.13, 5e-3)
z3 = float(mpmath.findroot(lambda s: mpmath.dirichlet(s, [0, 1, -1]), mpmath.mpc(.5, 8.04)).imag)
check("first zero of L(s,chi_-3) 8.04", z3, 8.04, 5e-3)
# --- worked examples, workshop and new exercises (v1-style rewrite) ---
from common import primes_upto
Pr = primes_upto(2 * 10 ** 6); Po = Pr[Pr > 2]
cnt = lambda x, a, q=4: int(np.sum((Pr <= x) & (Pr % q == a)))
check("pi(100;4,1)=11", cnt(100, 1), 11, 0); check("pi(100;4,3)=13", cnt(100, 3), 13, 0)
sc = np.cumsum(np.where(Po % 4 == 3, 1, -1))
check_true("score zero at 5, 17, 41 only (x<=100)", [int(p) for p, v in zip(Po, sc) if p <= 100 and v == 0] == [5, 17, 41])
check_true("score max 4 at 83 (x<=100)", int(sc[Po <= 100].max()) == 4 and int(Po[Po <= 100][np.argmax(sc[Po <= 100])]) == 83)
check_true("score >= 0 below 26861, -1 at 26861, 0 at 26863", int(sc[Po < 26861].min()) == 0 and int(sc[Po == 26861][0]) == -1 and int(sc[Po == 26863][0]) == 0)
check("counts at 26861: 1473 vs 1472", cnt(26861, 1) * 10000 + cnt(26861, 3), 14731472, 0)
for x, c3, c1, n, rr in [(10**3, 87, 80, 4.58, 1.53), (10**4, 619, 609, 10.86, 0.92), (10**5, 4808, 4783, 27.47, 0.91), (10**6, 39322, 39175, 72.38, 2.03)]:
    check(f"pi({x};4,3)", cnt(x, 3), c3, 0); check(f"pi({x};4,1)", cnt(x, 1), c1, 0)
    check(f"sqrt x/log x at {x}", math.sqrt(x) / math.log(x), n, 0.005); check(f"normalised gap at {x}", (c3 - c1) * math.log(x) / math.sqrt(x), rr, 0.005)
th = lambda x, a=None: sum(math.log(p) for p in Pr[Pr <= x] if a is None or p % 4 == a)
chi = lambda n: 0 if n % 2 == 0 else (1 if n % 4 == 1 else -1)
def psichi(x):
    s = 0.0
    for p in Pr[Pr <= x]:
        q = int(p)
        while q <= x: s += chi(q) * math.log(p); q *= int(p)
    return s
check("theta gap at 1000 = 35.318", th(1000, 3) - th(1000, 1), 35.318, 5e-4)
check("theta(31.6) = 26.024", th(31.6), 26.024, 5e-4); check("psi(1000,chi) = -8.713", psichi(1000), -8.713, 5e-4)
check("remainder 0.580 = 2log5-log7-log2", th(1000, 3) - th(1000, 1) - th(31.6) + psichi(1000), 2 * math.log(5) - math.log(7) - math.log(2), 1e-9)
check("2log5-log7-log2 = 0.580", 2 * math.log(5) - math.log(7) - math.log(2), 0.580, 5e-4)
u = math.log(26861.5); rho = 0.5 + 1j * z
check("u = 10.198", u, 10.198, 5e-4); check("E at 26861.5 = -0.062", u / math.sqrt(26861.5) * (-1), -0.062, 5e-4)
for N, pr in [(1, 0.677), (6, 0.401), (20, 0.182), (203, -0.160)]:
    check(f"E_T with {N} zeros at 26861.5", 1 + 2 * np.sum((np.exp(1j * z[:N] * u) / rho[:N]).real), pr, 5e-4)
check("first zero variance share 0.0548", 2 / r[0] ** 2, 0.0548, 5e-5); check("  = 35% of V", 2 / r[0] ** 2 / V, 0.35, 5e-3)
check("first six 0.1034", np.sum(2 / r[:6] ** 2), 0.1034, 5e-5); check("  = 66% of V", np.sum(2 / r[:6] ** 2) / V, 0.66, 5e-3)
check("203 zeros 0.1489", np.sum(2 / r ** 2), 0.1489, 5e-5); check("  = 96% of V", np.sum(2 / r ** 2) / V, 0.96, 5e-3)
def J(x, a):
    s = 0
    for p in Pr[(Pr <= x) & (Pr > 2)]:
        k, q = 1, int(p)
        while q <= x:
            if q % 4 == a: s += 1 / k
            k += 1; q *= int(p)
    return s
check("J(1000;4,1) = 86", J(1000, 1), 86, 1e-9); check("J(1000;4,3) = 87.87", J(1000, 3), 87.87, 5e-3)
check("J gap at 10^6 = 61.3", J(10**6, 3) - J(10**6, 1), 61.3, 0.05)
check("odd prime squares below 10^6 = 167", cnt(1000, 1) + cnt(1000, 3), 167, 0)
check("147 = 61.3 + 83.5 + 2.2", 147 - (J(10**6, 3) - J(10**6, 1)) - 83.5, 2.2, 0.05)
check("guess 167/72.4 = 2.3", 167 / (1000 / math.log(10**6)), 2.3, 0.05)
check("J(100;4,1) = 12.75", J(100, 1), 12.75, 1e-9); check("J(100;4,3) = 13.33", J(100, 3), 13.33, 5e-3)
check("J gap at 100 = 0.58", J(100, 3) - J(100, 1), 0.58, 5e-3)
check_true("mod 8 counts below 100: 5,7,6,6", [cnt(100, a, 8) for a in (1, 3, 5, 7)] == [5, 7, 6, 6])
check_true("mod 3 below 50: 8 primes 3n+2, 6 primes 3n+1", (cnt(50, 2, 3), cnt(50, 1, 3)) == (8, 6))
check("1/(2V) = 3.213", 1 / (2 * 0.1556), 3.213, 5e-4); check("e^{-1/(2V)} = 0.040", math.exp(-1 / (2 * 0.1556)), 0.040, 5e-4)
check_true("I(t) <= e^{t^2/4}", all(float(special.i0(t)) <= math.exp(t * t / 4) for t in np.linspace(0, 20, 201)))

if len(sys.argv) > 1:
    t = open(sys.argv[1]).read(); m = re.search(r"c1 (\d+) c3 (\d+) first lead (\d+) lead share of log scale ([\d.e-]+)", t)
    check("primes 4n+1 below 1e9", int(m.group(1)), 25423491, 0); check("primes 4n+3 below 1e9", int(m.group(2)), 25424042, 0)
    check("first lead of 4n+1", int(m.group(3)), 26861, 0); check("share of log scale 0.04%", float(m.group(4)), 0.0004, 5e-5)
    check("u = log 26861 = 10.2", math.log(26861), 10.2, 0.05)
if len(sys.argv) > 2:
    t = open(sys.argv[2]).read(); v = float(re.search(r"= ([\d.]+)", t).group(1))
    check("1 followed by 1 among the first 1e8 primes ~ 18%", v, 0.18, 0.006)
# pass 2: ex:v15-13-1 and ex:v15-13-2
_r = np.sqrt(0.25 + z[:2] ** 2)
check("two-wave minimum 0.474", 1 - np.sum(2 / _r), 0.474, 5e-4)
check("Gaussian tail Phi(-1/sqrt V) = 0.0056", special.ndtr(-1 / math.sqrt(V)), 0.0056, 5e-5)
check("1/sqrt V = 2.54", 1 / math.sqrt(V), 2.54, 5e-3)
finish()
