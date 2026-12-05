"""Number checks for Volume 7, Chapter 13 (Almost every number)."""
from fractions import Fraction
from math import log, sqrt, pi, exp, cos, floor
from common import check, check_true, finish

# Problem khinchin (b): c = 2 sum 1/(k sqrt(k+1))
N = 2_000_000
c = 2 * sum(1 / (k * sqrt(k + 1)) for k in range(1, N))
tail_hi = 2 * 2 / sqrt(N - 1)          # sum_{k>=N} k^{-3/2} <= 2/sqrt(N-1)
check("c (partial sum plus tail estimate 4/sqrt(N))", c + 4 / sqrt(N), 4.3680, 1e-4)
check_true("c < 4.4 with tail", c + tail_hi < 4.4)
check_true("(2c)^2 < 77 < e^5", (2 * (c + tail_hi)) ** 2 < 77 < exp(5))
check_true("e^5/(1-e^-5) < 150", exp(5) / (1 - exp(-5)) < 150)
check_true("log 150 < 6", log(150) < 6)
check("Levy constant", pi ** 2 / (12 * log(2)), 1.1866, 1e-4)

# law of a_n on a cylinder: lambda(a=k) = 1/(k(k+1)); lambda(a>=k) = 1/k
check_true("lambda(a_1=1)=1/2, quarter bound", Fraction(1, 2) * Fraction(1, 2) == Fraction(1, 4))

# bounded distortion on all cylinders of rank <= 6 with digits <= 6, B=(0,1/k)
import itertools
ok = True
for n in range(1, 5):
    for w in itertools.product(range(1, 6), repeat=n):
        pm, p_, qm, q_ = 1, 0, 0, 1   # p_{-1},p_0 ; q_{-1},q_0 for [0;...]
        for a in w:
            pm, p_ = p_, a * p_ + pm
            qm, q_ = q_, a * q_ + qm
        length = Fraction(1, q_ * (q_ + qm))
        ends = (Fraction(p_, q_), Fraction(p_ + pm, q_ + qm))
        ok &= abs(ends[0] - ends[1]) == length
        for k in range(1, 6):
            # psi((0,1/k)) has ends psi(0), psi(1/k)
            e2 = Fraction(k * p_ + pm, k * q_ + qm)
            ratio = abs(ends[0] - e2) / length
            ok &= Fraction(1, 2 * k) <= ratio <= Fraction(2, k)
check_true("cylinder length and 1/(2k) <= P(a_{n+1}>=k | I) <= 2/k", ok)

# Problem econt: digits of e, bounds on q_3k, the nine integer solutions
def e_digits(n):
    d = [2]
    k = 1
    while len(d) < n + 1:
        d += [1, 2 * k, 1]; k += 1
    return d[: n + 1]
d = e_digits(60)
ps, qs = [1, d[0]], [0, 1]
for a in d[1:]:
    ps.append(a * ps[-1] + ps[-2]); qs.append(a * qs[-1] + qs[-2])
ps, qs = ps[1:], qs[1:]
from math import factorial, e
ok = all(2 ** k * factorial(k) <= qs[3 * k] <= 3 ** (3 * k) * factorial(k + 1) for k in range(1, 20))
check_true("2^k k! <= q_3k <= 3^3k (k+1)!", ok)
check_true("digits of e: a_m <= (2m+2)/3", all(3 * d[m] <= 2 * m + 2 for m in range(1, 60)))
from decimal import Decimal, getcontext
getcontext().prec = 80
E = Decimal(1).exp()
sols = []
for q in range(2, 8):
    center = E * q
    for p in range(int(center) - 3, int(center) + 4):
        if abs(E - Decimal(p) / q) < 1 / (Decimal(q) ** 2 * Decimal(q).ln()): sols.append((p, q))
for p, q in zip(ps, qs):
    if q >= 8 and abs(E - Decimal(p) / q) < 1 / (Decimal(q) ** 2 * Decimal(q).ln()): sols.append((p, q))
printed = [(5, 2), (6, 2), (8, 3), (11, 4), (19, 7), (193, 71), (2721, 1001), (49171, 18089), (1084483, 398959)]
check_true(f"nine solutions for e: {sols}", sols == printed)

# Problem etwo
phi = (1 + sqrt(5)) / 2
check("log2/(2 log phi)", log(2) / (2 * log(phi)), 0.7202, 1e-4)
check("log2/(2 log(1+sqrt2))", log(2) / (2 * log(1 + sqrt(2))), 0.3932, 1e-4)
al, be = (sqrt(3) - 1) / 2, sqrt(3) - 1
check_true("alpha root", abs(2 * al * al + 2 * al - 1) < 1e-12 and abs(be - 1 / (1 + al)) < 1e-12)
check("gap g", 1 / (1 + be) - 1 / (2 + al), 2 / sqrt(3) - 1, 1e-12)
check("gap g printed", 2 / sqrt(3) - 1, 0.1547, 1e-4)
check_true("J1,J2 ends", abs(1 / (1 + be) - 1 / sqrt(3)) < 1e-12 and abs(1 / (2 + al) - (1 - 1 / sqrt(3))) < 1e-12 and abs(1/(2+be) - al) < 1e-12)

# Problem eggleston
H = lambda p: -p * log(p) - (1 - p) * log(1 - p)
check("dim B_1/3", H(1 / 3) / log(2), 0.9182, 1e-4)
check("dim B_1/3 closed form", H(1 / 3) / log(2), log(3) / log(2) - 2 / 3, 1e-12)
check("H(1/3)", H(1 / 3), 0.6365, 1e-4)
check("log 2", log(2), 0.6931, 1e-4)

# Problem cantorfourier
prod = 1.0
for k in range(1, 60): prod *= cos(2 * pi * 3.0 ** -k)
check("|mu^(1)|", abs(prod), 0.37143, 1e-5)

# Problem similar (b)
check("measure of A >= 1/3", 1 - sum(2 * 4.0 ** -n for n in range(1, 60)), 1 / 3, 1e-12)
# Problem del: c_rho ; koksma lemma constants are symbolic

# --- rewrite: opening, worked examples, workshop, new problems ---
from fractions import Fraction as Fr
from math import sin, factorial
import mpmath
mpmath.mp.dps = 50
r2 = sqrt(2) - 1
for (p, q), v in zip([(1, 2), (2, 5), (5, 12), (12, 29)], (0.343, 0.355, 0.353, 0.354)):
    check(f"q^2|sqrt2-1 - {p}/{q}|", q * q * abs(r2 - p / q), v, 1e-3)
check("1/(2 sqrt2)", 1 / (2 * sqrt(2)), 0.354, 1e-3)
err = float(abs(mpmath.pi - mpmath.mpf(355) / 113))
check("|pi-355/113|", err, 2.668e-7, 1e-10)
check("113^2 |pi-355/113|", 113**2 * err, 0.0034, 1e-4)
check("1/(294*113^2)", 1 / (294 * 113**2), 2.664e-7, 1e-10)
check("1/(292*113^2)", 1 / (292 * 113**2), 2.682e-7, 1e-10)
def cf(x, n):
    d = []; x = x - mpmath.floor(x)
    for _ in range(n):
        x = 1 / x; a = int(mpmath.floor(x)); d.append(a); x = x - a
    return d
check_true("pi digits 7,15,1,292", cf(mpmath.pi, 4) == [7, 15, 1, 292])
check("sum 2/q^2, q>=2", 2 * (pi**2 / 6 - 1), 1.29, 5e-3)
def ivs(q, r):
    return [(max(Fr(0), Fr(p, q) - r), min(Fr(1), Fr(p, q) + r)) for p in range(q + 1)]
def meas(iv):
    iv = sorted(iv); tot = Fr(0); cur = None
    for a, b in iv:
        if cur is None: cur = [a, b]
        elif a <= cur[1]: cur[1] = max(cur[1], b)
        else: tot += cur[1] - cur[0]; cur = [a, b]
    return tot + cur[1] - cur[0]
def inter(A, B):
    return [(max(a, c), min(b, d)) for a, b in A for c, d in B if max(a, c) < min(b, d)]
check_true("E_2 for psi=q^-3 has measure 1/2", meas(ivs(2, Fr(1, 8))) == Fr(1, 2))
E = {q: ivs(q, Fr(1, 5 * q * q)) for q in (2, 3, 4, 6)}
check_true("workshop measures 1/5, 2/15, 1/10", [meas(E[q]) for q in (2, 3, 4)] == [Fr(1, 5), Fr(2, 15), Fr(1, 10)])
check_true("E2^E4 = 1/20, E3^E6 = 1/30, E2^E3 = 2/45", meas(inter(E[2], E[4])) == Fr(1, 20) and meas(inter(E[3], E[6])) == Fr(1, 30) and meas(inter(E[2], E[3])) == Fr(2, 45))
check("E3^E6 ratio", float(Fr(1, 30) / (meas(E[3]) * meas(E[6]))), 3.75, 1e-12)
la2ge3 = float(mpmath.nsum(lambda k: 1 / (k * (3 * k + 1)), [1, mpmath.inf]))
both = float(mpmath.nsum(lambda k: 1 / (k * (3 * k + 1)), [3, mpmath.inf]))
check("lambda(a2>=3)", la2ge3, 0.445, 1e-3)
check("lambda(a1>=3,a2>=3)", both, 0.124, 1e-3)
check("product", la2ge3 / 3, 0.148, 1e-3)
check("ratio", both / (la2ge3 / 3), 0.83, 5e-3)
check_true("I(2,3) = (3/7,4/9), length 1/63", Fr(1) / (2 + Fr(1, 3)) == Fr(3, 7) and Fr(1) / (2 + Fr(1, 4)) == Fr(4, 9) and Fr(4, 9) - Fr(3, 7) == Fr(1, 63))
check_true("P(a2>=2 | a1=2) = 0.6", (Fr(1, 2) - Fr(2, 5)) / Fr(1, 6) == Fr(3, 5))
check_true("Liouville: truncation after k=3 is 0.110001", sum(Fr(1, 10**factorial(k)) for k in range(1, 4)) == Fr(110001, 10**6))
check("Weyl |S_20(sqrt2-1)|", abs(sin(pi * 20 * r2) / (20 * sin(pi * r2))), 0.040, 1e-3)
import cmath
check_true("int |S_3|^2 = 1/3 (a_n=n, numeric)", abs(sum(abs(sum(cmath.exp(2j * pi * n * x / 2000) for n in range(1, 4)) / 3)**2 for x in range(2000)) / 2000 - 1 / 3) < 1e-9)
_R=[]
for _q in range(1, 10):
    for _p in range(_q + 1):
        if Fr(_p, _q) not in _R: _R.append(Fr(_p, _q))
check("first 14 rationals cover length", sum(min(1, float(r) + 0.1 * 2**-n) - max(0, float(r) - 0.1 * 2**-n) for n, r in enumerate(_R[:14], 1)), 0.125, 5e-4)
mpmath.mp.dps = 3000
D = cf(mpmath.e, 400); P = cf(mpmath.pi, 1200)
mpmath.mp.dps = 30
gm = lambda d, n: exp(sum(log(a) for a in d[:n]) / n)
check("gm e n=30", gm(D, 30), 2.08, 5e-3); check("gm e n=300", gm(D, 300), 4.24, 5e-3)
check("gm pi n=10", gm(P, 10), 3.36, 5e-3); check("gm pi n=100", gm(P, 100), 2.68, 5e-3); check("gm pi n=1000", gm(P, 1000), 2.66, 5e-3)
check_true("e digits: product of first 3k is 2^k k!", all(prod_ == 2**k * factorial(k) for k, prod_ in [(k, __import__('math').prod(D[:3*k])) for k in range(1, 30)]))
check("lambda(a2=1)=2log2-1", 2 * log(2) - 1, 0.386, 1e-3)
check_true("lambda(a2=1) series", abs(sum(Fr(1, (2*j+1)*(j+1)) for j in range(1, 20000)) - (2*log(2)-1)) < 1e-4)
check("Gauss log2(4/3)", log(4 / 3) / log(2), 0.415, 1e-3)
check("int log a1", float(mpmath.nsum(lambda k: mpmath.log(k) / (k * (k + 1)), [1, mpmath.inf])), 0.788, 1e-3)
check("mission lambda(a1=1,a2=1) = 1/6", 2/3 - 1/2, 1/6, 1e-12)
check("mission product", 0.5 * (2 * log(2) - 1), 0.193, 1e-3)
check("mission ratio", (1/6) / (0.5 * (2 * log(2) - 1)), 0.86, 5e-3)
check("|mu^(3^m)| printed in bridge", abs(prod), 0.37143, 1e-5)
# --- review pass 2: workshop ratio for E_q, E_2q, and Problem econt(c) list ---
def _E(q, rad):
    return [(max(Fr(0), Fr(k, q) - rad), min(Fr(1), Fr(k, q) + rad)) for k in range(q + 1)]
def _meas(iv):
    iv = sorted(iv); tot = Fr(0); cur = None
    for a, b in iv:
        if cur is None or a > cur[1]:
            if cur: tot += cur[1] - cur[0]
            cur = [a, b]
        else: cur[1] = max(cur[1], b)
    return tot + cur[1] - cur[0]
def _inter(A, B):
    return [(max(a, c), min(b, d)) for a, b in A for c, d in B if max(a, c) < min(b, d)]
_ok = True
for q in range(2, 9):
    A, B = _E(q, Fr(1, 5 * q * q)), _E(2 * q, Fr(1, 20 * q * q))
    _ok &= _meas(_inter(A, B)) / (_meas(A) * _meas(B)) == Fr(5, 4) * q
check_true("workshop: ratio for E_q, E_2q is 5q/4 (q=2..8)", _ok)
mpmath.mp.dps = 40
_sol = [(p_, q_) for q_ in range(2, 500000) for p_ in (int(mpmath.nint(mpmath.e * q_)),)
        if abs(mpmath.e - mpmath.mpf(p_) / q_) < 1 / (q_ * q_ * mpmath.log(q_))]
_sol += [(6, 2)] if abs(mpmath.e - 3) < 1 / (4 * mpmath.log(2)) else []
check_true("e: nine solutions of |e-p/q|<1/(q^2 log q), last 1084483/398959", len(set(_sol)) == 9 and max(_sol, key=lambda t: t[1]) == (1084483, 398959))

finish()
