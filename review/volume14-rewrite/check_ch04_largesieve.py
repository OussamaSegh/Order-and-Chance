#!/usr/bin/env python3
"""Volume 14, Chapter 4 (large sieve, Bombieri-Vinogradov): figure data and constants."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import check, check_true, finish, primes_upto
import numpy as np
from mpmath import mp, zeta, euler, pi as mpi, log as mlog, mpf
mp.dps = 25

def phi_upto(n):
    ph = np.arange(n + 1, dtype=np.int64)
    for p in primes_upto(n):
        ph[p::p] -= ph[p::p] // p
    return ph

def theta_classes(x, Q):
    """For q <= Q, return arrays of theta(x;q,a) for all a (numpy)."""
    P = primes_upto(x)
    L = np.log(P.astype(float))
    out = {}
    for q in range(1, Q + 1):
        out[q] = np.bincount(P % q, weights=L, minlength=q)
    return out

for x, (bv, triv) in [(10**6, (0.35, 13.4)), (10**7, (0.26, 15.6))]:
    Q = int(math.isqrt(x))
    P = primes_upto(x); L = np.log(P.astype(float))
    ph = phi_upto(Q)
    E = 0.0; T = 0.0
    for q in range(1, Q + 1):
        th = np.bincount(P % q, weights=L, minlength=q)
        a = np.arange(q); cop = np.gcd(a, q) == 1
        E += np.max(np.abs(th[cop] - x / ph[q])); T += x / ph[q]
    check(f"BV sum / x at Q=sqrt x, x={x}", E / x, bv, 0.006)
    check(f"trivial bound / x, x={x}", T / x, triv, 0.06)

# Hooley constant
s = mpf(0)
for p in primes_upto(10**6):
    s += mlog(int(p)) / (int(p) * (int(p) - 1))
c = euler + mlog(2 * mpi) + 1 + s
check("Hooley c", float(c), 4.1704, 1e-4)

# variance minus Hooley curve
for x, pts in [(10**6, [(1000, 0.20), (4000, 0.07), (20000, 0.02)]), (10**7, [(1000, 0.16), (4000, 0.06)])]:
    P = primes_upto(x); L = np.log(P.astype(float))
    Qmax = max(Q for Q, _ in pts)
    ph = phi_upto(Qmax)
    V = 0.0; want = dict(pts)
    for q in range(1, Qmax + 1):
        th = np.bincount(P % q, weights=L, minlength=q)
        a = np.arange(q); cop = np.gcd(a, q) == 1
        V += float(np.sum((th[cop] - x / ph[q]) ** 2))
        if q in want:
            d = V / (q * x) - (math.log(q) - float(c))
            check(f"variance minus curve x={x} Q={q}", d, want[q], 0.006)

# Burgess exponent
check("1/(4 sqrt e)", 1 / (4 * math.sqrt(math.e)), 0.152, 0.0005)

# least non-residues below 10^6
P = [int(p) for p in primes_upto(10**6) if p > 2]
check("odd primes below 1e6", len(P), 78497, 0)
small = [int(p) for p in primes_upto(100)]
def n2(p):
    for l in small:
        if pow(l, (p - 1) // 2, p) == p - 1: return l
    raise ValueError(p)
vals = [n2(p) for p in P]
check("average n2", sum(vals) / len(vals), 3.65, 0.005)
mx = max(vals); argmx = P[vals.index(mx)]
check("max n2", mx, 43, 0); check("argmax n2", argmx, 366791, 0)
for k in range(1, 9):
    pk = small[k - 1]
    prop = sum(1 for v in vals if v == pk) / len(vals)
    check_true(f"proportion n2=p_{k} within 2% of 2^-{k} ({prop:.5f})", abs(prop * 2**k - 1) < 0.02)
S = sum(mpf(int(p)) / mpf(2) ** k for k, p in enumerate(primes_upto(2000), 1))
check("sum p_k/2^k", float(S), 3.6746, 1e-4)
check("C = zeta(2)zeta(3)/zeta(6)", float(zeta(2) * zeta(3) / zeta(6)), 1.9435, 1e-4)
for x, v in [(10**6, 1.9268), (10**7, 1.9324)]:
    Pr = primes_upto(x)
    # tau(p-1) via divisor-count sieve
    tau = np.zeros(x + 1, dtype=np.int32)
    for d in range(1, x + 1):
        tau[d::d] += 1
    check(f"sum tau(p-1)/x at {x}", float(tau[Pr - 1].sum()) / x, v, 1e-4)
# --- rewrite: numbers printed in the new opening, examples, workshop, bridge and exercises
import cmath, itertools
from math import gcd
from fractions import Fraction
from sympy import factorint, primitive_root, isprime
from sympy.ntheory.modular import crt
P4 = primes_upto(10**4)
check_true("primes up to 1e4 mod 7", list(np.bincount(P4 % 7, minlength=7)) == [1, 203, 203, 209, 202, 211, 200])
check("fair share 1228/6", 1228 / 6, 204.7, 0.05)
# Farey fractions of order 5
F5 = sorted({Fraction(a, q) for q in range(1, 6) for a in range(q + 1)})
gaps = [F5[i + 1] - F5[i] for i in range(len(F5) - 1)]
check_true("Farey order 5: 11 points, min gap 1/20", len(F5) == 11 and min(gaps) == Fraction(1, 20))
check_true("Farey gaps are 1/(qq')", all(g == Fraction(1, F5[i].denominator * F5[i + 1].denominator) for i, g in enumerate(gaps)))
# primitive characters of conductor <= 40 and psi(1000, chi)
def characters(q):
    comps = []
    for p_, k in factorint(q).items():
        m = p_**k
        if p_ == 2:
            comps.append((m, [] if k == 1 else ([(m - 1, 2)] if k == 2 else [(m - 1, 2), (5, 2**(k - 2))])))
        else:
            comps.append((m, [(primitive_root(m), (p_ - 1) * p_**(k - 1))]))
    gens = []
    for m, gl in comps:
        for g, o in gl:
            gens.append((int(crt([mm for mm, _ in comps], [g if mm == m else 1 for mm, _ in comps])[0]), o))
    log = {}
    for exps in itertools.product(*[range(o) for _, o in gens]):
        v = 1
        for (g, o), e in zip(gens, exps): v = v * pow(g, e, q) % q
        log[v] = exps
    out = []
    for js in itertools.product(*[range(o) for _, o in gens]):
        c = np.zeros(q, complex)
        for a_, ex in log.items():
            c[a_] = cmath.exp(2j * math.pi * sum(j * e / o for j, e, (g, o) in zip(js, ex, gens)))
        out.append(c)
    return out
def is_primitive(c, q):
    return not any(all(abs(c[n] - 1) < 1e-9 for n in range(1, q) if gcd(n, q) == 1 and n % (q // p_) == 1 % (q // p_)) for p_ in factorint(q))
N1 = 1000
lam1 = np.zeros(N1 + 1)
for p_ in primes_upto(N1):
    pk = int(p_)
    while pk <= N1: lam1[pk] = math.log(p_); pk *= int(p_)
vals = []
for q in range(2, 41):
    for ch in characters(q):
        if is_primitive(ch, q):
            vals.append((q, abs(sum(lam1[n] * ch[n % q] for n in range(1, N1 + 1)))))
vals = np.array([v for _, v in vals])
check_true("284 non-trivial primitive characters, conductor <= 40", len(vals) == 284)
check("psi(1000)", lam1.sum(), 996.7, 0.05)
check("rms |psi(1000,chi)|", math.sqrt(np.mean(vals**2)), 32.3, 0.05)
check("max |psi(1000,chi)|", vals.max(), 80.7, 0.05)
sl2 = float(np.sum(lam1**2)); check("sum Lambda^2 up to 1000", sl2, 5774.2, 0.05)
rhs = (1000 * math.pi + 1600) * sl2; check("large sieve RHS", rhs / 1e7, 2.74, 0.005)
lhs_other = 0.0
for q in range(2, 41):
    phq = sum(1 for a_ in range(1, q + 1) if gcd(a_, q) == 1)
    for ch in characters(q):
        if is_primitive(ch, q):
            lhs_other += q / phq * abs(sum(lam1[n] * ch[n % q] for n in range(1, N1 + 1)))**2
check("trivial character term", lam1.sum()**2 / 1e5, 9.93, 0.005)
check("other characters", lhs_other / 1e5, 3.95, 0.005)
check("LHS total", (lam1.sum()**2 + lhs_other) / 1e6, 1.39, 0.005)
check("factor to spare", rhs / (lam1.sum()**2 + lhs_other), 20, 0.5)
check_true("973 integers <= 1000 prime to 37", sum(1 for n in range(1, 1001) if n % 37) == 973)
check("chi_1 term", 37 / 36 * 973**2 / 1e5, 9.73, 0.005); check("RHS for chi_1", (1000 * math.pi + 1600) * 973 / 1e6, 4.61, 0.005)
# Lambda = mu * log and Vaughan at n = 20
check("mu*log at 12", math.log(12) - math.log(6) - math.log(4) + math.log(2), 0, 1e-12)
check_true("x=1e12, Q=1e6: terms 1, 1e4, 1e6", (10**12 // 10**12, round(10**10) // 10**6, math.isqrt(10**12)) == (1, 10**4, 10**6))
# single moduli at 1e7
x = 10**7; P7 = primes_upto(x); w7 = np.log(P7.astype(float))
for q, ph_, err, rat in [(3, 2, 3665, 0.0007), (7, 6, 2446, 0.0015), (100, 40, 1689, 0.0068), (1000, 400, 1160, 0.046), (3000, 800, 798, 0.064)]:
    th = np.bincount(P7 % q, weights=w7, minlength=q); u = [a_ for a_ in range(q) if gcd(a_, q) == 1]
    e = np.abs(th[u] - x / len(u)).max()
    check_true(f"phi({q})", len(u) == ph_); check(f"E(1e7;{q})", e, err, 0.5); check(f"ratio q={q}", e / (x / ph_), rat, 0.0006)
# spread of the 400 classes modulo 1000
th = np.bincount(P7 % 1000, weights=w7, minlength=1000); u = [a_ for a_ in range(1000) if gcd(a_, 1000) == 1]
d = th[u] - x / 400
check("rms spread mod 1000", math.sqrt(np.mean(d**2)), 290, 0.5)
sl = float(np.sum(w7**2)); check("sum (log p)^2 up to 1e7", sl / 1e8, 1.511, 0.0005)
check("coin-flip spread", math.sqrt(sl / 400 * (1 - 1 / 400)), 614, 0.5)
check("Hooley per-modulus spread", math.sqrt(x * (math.log(1000) + 1 - float(c)) / 400), 306, 0.5)
check("log 1000 + 1 - c", math.log(1000) + 1 - float(c), 3.74, 0.005)
# least non-residue modulo 23 and modulo 71
sq23 = sorted({k * k % 23 for k in range(1, 23)})
check_true("squares mod 23", sq23 == [1, 2, 3, 4, 6, 8, 9, 12, 13, 16, 18])
check_true("3-smooth numbers < 23 are squares", all(n in sq23 for n in [1, 2, 3, 4, 6, 8, 9, 12, 16, 18]))
check_true("n2(23)=5", n2(23) == 5)
good = [p_ for p_ in P if p_ > 5 and n2(p_) > 5]
check_true("n2(p)>5 iff p = 1,49,71,119 mod 120 (p < 1e6)", all(p_ % 120 in (1, 49, 71, 119) for p_ in good) and all(n2(p_) > 5 for p_ in P if p_ > 5 and p_ % 120 in (1, 49, 71, 119)))
check_true("least such prime is 71, n2 = 7", good[0] == 71 and n2(71) == 7)
check_true("12^2, 28^2, 17^2 mod 71", (144 % 71, 784 % 71, 289 % 71) == (2, 3, 5))
# workshop: squares and cubes
def Lsum(Q, f):
    t = 0.0
    for q in range(1, Q + 1):
        fq = factorint(q)
        if any(e > 1 for e in fq.values()): continue
        t += math.prod(f(p_) for p_ in fq)
    return t
fsq = lambda p_: 0.0 if p_ == 2 else (p_ - 1) / (p_ + 1)
fcu = lambda p_: 2 * (p_ - 1) / (p_ + 2) if p_ % 3 == 1 else 0.0
sqc = {p_: {k * k % p_ for k in range(p_)} for p_ in (3, 5, 7)}
check_true("2287 in square classes mod 3,5,7", sum(1 for n in range(1, 10**4 + 1) if all(n % p_ in sqc[p_] for p_ in (3, 5, 7))) == 2287)
check("guess z=7", 1e4 * 2 / 3 * 3 / 5 * 4 / 7, 2285.7, 0.05)
check("guess z=11", 1e4 * 2 / 3 * 3 / 5 * 4 / 7 * 6 / 11, 1247, 0.5)
check("guess z=13", 1e4 * 2 / 3 * 3 / 5 * 4 / 7 * 6 / 11 * 7 / 13, 671, 0.5)
for N_, Lp, bp in [(10**4, 30.6, 1351), (10**6, 306.1, 13530)]:
    Q_ = math.isqrt(N_); L_ = Lsum(Q_, fsq); b_ = (math.pi * N_ + Q_**2) / L_
    check(f"L squares N={N_}", L_, Lp, 0.05); check(f"bound squares N={N_}", b_, bp, 0.5); check(f"bound/sqrtN N={N_}", b_ / Q_, 13.5, 0.05)
Lc = Lsum(1000, fcu); check("L cubes Q=1000", Lc, 223, 0.5); check("bound cubes N=1e6", (math.pi * 1e6 + 1e6) / Lc, 18580, 0.5)
check("pi^2/8-1", math.pi**2 / 8 - 1, 0.2337, 1e-4)
oddsf = lambda Q: sum(1 for q in range(1, Q + 1, 2) if all(e == 1 for e in factorint(q).values()))
check_true("odd squarefree q <= Q at least Q/4 (100..3000)", all(oddsf(Q) >= Q / 4 for Q in range(100, 3001, 50)))
# bridge: exponential sums at N = 1e6
N6 = 10**6; lam6 = np.zeros(N6 + 1)
for p_ in primes_upto(N6):
    pk = int(p_)
    while pk <= N6: lam6[pk] = math.log(p_); pk *= int(p_)
nn = np.arange(N6 + 1)
S2 = abs(np.sum(lam6 * np.exp(2j * np.pi * ((nn * math.sqrt(2)) % 1))))
S3 = abs(np.sum(lam6 * np.exp(2j * np.pi * ((nn % 3) / 3))))
check("|S(sqrt 2)| at 1e6", S2, 803, 1); check("|S(1/3)|/1e5 at 1e6", S3 / 1e5, 5, 0.01)
check_true("|S(1/3)| about psi(N)/2", abs(S3 / lam6.sum() - 0.5) < 0.001)
# average x/Q^2 + x^{5/6}/Q + sqrt x is within logs of sqrt x exactly for x^{1/3} <= Q <= sqrt x
_x = 1e12
check_true("x^{5/6}/Q <= sqrt x at Q=x^{1/3}", _x**(5/6) / _x**(1/3) <= _x**0.5 * 1.0000001)
check_true("x^{5/6}/Q > 10 sqrt x at Q=x^{1/4}", _x**(5/6) / _x**0.25 > 10 * _x**0.5)
finish()
