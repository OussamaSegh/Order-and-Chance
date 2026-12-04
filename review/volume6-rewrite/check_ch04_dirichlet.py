"""Number checks for Volume 6, Chapter 4 (Dirichlet's theorem)."""
import math
import numpy as np
import mpmath as mp
from common import GAMMA, primes_upto, check, check_true, finish

# --- The race modulo 4 up to 60000 (think box and figure).
P = primes_upto(60000)
lead = 0            # pi(x;4,3) - pi(x;4,1)
ties, behind = [], []
for p in P:
    if p % 4 == 3: lead += 1
    elif p % 4 == 1: lead -= 1
    if p > 2 and lead == 0: ties.append(int(p))
    if lead < 0: behind.append(int(p))
check_true("class 1 leads only at the prime 26861", behind == [26861])
nxt = int(P[np.searchsorted(P, 26861) + 1])
check("next prime after 26861", nxt, 26863, 0)
check_true("26863 = 3 mod 4", nxt % 4 == 3)
check("number of primes where the race is level", len(ties), 10, 0)
check("first tie", ties[0], 5, 0)
check("last tie", ties[-1], 26921, 0)

# --- Figure for q = 3: limits of sum_{p<=x, p=a (3)} log p / p - (1/2) log x.
mp.mp.dps = 30
Lf = lambda s: mp.mpf(3) ** (-s) * (mp.zeta(s, mp.mpf(1) / 3) - mp.zeta(s, mp.mpf(2) / 3))
h = mp.mpf(10) ** (-8)                               # symmetric difference around the removable point s = 1
ratio = float((Lf(1 + h) - Lf(1 - h)) / (2 * h) / ((Lf(1 + h) + Lf(1 - h)) / 2))
check("L'/L(1, chi_-3)", ratio, 0.368, 6e-4)
# prime powers p^k, k >= 2, by class modulo 3
Q = primes_upto(2_000_000)
pp = {1: 0.0, 2: 0.0}
for p in Q:
    p = int(p)
    if p == 3: continue
    lp, q, k = math.log(p), p * p, 2
    while q < 10 ** 16:
        pp[q % 3] += lp / q
        q *= p; k += 1
check("prime powers: class 1 minus class 2", pp[1] - pp[2], 0.308, 6e-4)
base = -GAMMA - 0.5 * math.log(3)        # limit of sum_{n<=x, 3 does not divide n} Lambda(n)/n - log x
c1 = 0.5 * (base - ratio) - pp[1]
c2 = 0.5 * (base + ratio) - pp[2]
check("limit for a = 1", c1, -1.188, 6e-4)
check("limit for a = 2", c2, -0.511, 6e-4)
check("gap", c2 - c1, 0.677, 6e-4)
# direct sums at x = 10^6 are already close to the limits
big = primes_upto(10 ** 6); big = big[big != 3]
w = np.log(big) / big
for a, c in ((1, c1), (2, c2)):
    s = float(w[big % 3 == a].sum()) - 0.5 * math.log(10 ** 6)
    check("direct sum at 10^6, a = %d" % a, s, {1: -1.187, 2: -0.512}[a], 6e-4)

# --- Numbers added in the rewrite (examples, figures, workshop, new exercises).
import sympy as sp
chi4 = lambda n: 0 if n % 2 == 0 else (1 if n % 4 == 1 else -1)
def Lam(n):
    f = sp.factorint(n)
    return math.log(next(iter(f))) if len(f) == 1 else 0.0
S0 = sum(Lam(n) / n for n in range(3, 31, 2)); S4 = sum(chi4(n) * Lam(n) / n for n in range(2, 31))
check("S(30,chi_0)", S0, 2.183, 5e-4); check("S(30,chi_-4)", S4, -0.206, 5e-4)
check("class 1 at 30", (S0 + S4) / 2, 0.988, 5e-4); check("class 3 at 30", (S0 - S4) / 2, 1.194, 5e-4)
check("powers 9, 25", math.log(3) / 9 + math.log(5) / 25, 0.186, 5e-4); check("power 27", math.log(3) / 27, 0.041, 5e-4)
check("log 30", math.log(30), 3.401, 5e-4)
h10 = sum(chi4(m) / m for m in range(1, 11))
check("Leibniz head to 10", h10, 0.8349, 5e-5); check("its error", h10 - math.pi / 4, 0.0495, 5e-5)
# q = 5 filter for the class 2
psi = {1: 1, 2: 1j, 3: -1j, 4: -1}; leg5 = {1: 1, 2: -1, 3: -1, 4: 1}
filt = lambda n: (1 - 1j * psi[n % 5] - leg5[n % 5] + 1j * psi[n % 5].conjugate()) / 4
check_true("filter for class 2 mod 5 at n = 7 and n = 3", abs(filt(7) - 1) < 1e-12 and abs(filt(3)) < 1e-12)
# figures ch04-filter and ch04-ifzero (x up to 10^5)
X = 10 ** 5; ns, lam = [], []
for p in primes_upto(X):
    p = int(p); q = p
    while q <= X: ns.append(q); lam.append(math.log(p)); q *= p
o = np.argsort(ns); ns = np.array(ns)[o]; w = np.array(lam)[o] / ns
check("class 1 at 1e5", float(w[ns % 4 == 1].sum()), 5.00, 5e-3)
check("class 3 at 1e5", float(w[ns % 4 == 3].sum()), 5.24, 5e-3)
check("(1/2) log 1e5", 0.5 * math.log(X), 5.76, 5e-3)
St = np.cumsum(np.where(ns % 4 == 1, 1, np.where(ns % 4 == 3, -1, 0)) * w)
i0 = np.searchsorted(ns, 10, side="right") - 1
vals = np.concatenate([[St[i0]], St[ns >= 10]])
check("S(x,chi_-4) min on [10,1e5]", float(vals.min()), -0.42, 5e-3)
check("S(x,chi_-4) max on [10,1e5]", float(vals.max()), -0.05, 5e-3)
check("S(1e5,chi_-4)", float(St[-1]), -0.244, 5e-4)
# reciprocals modulo 4 at 10^6, and the twisted series
P6 = primes_upto(10 ** 6); ll = 0.5 * math.log(math.log(1e6))
r1 = float(np.sum(1.0 / P6[P6 % 4 == 1])); r3 = float(np.sum(1.0 / P6[P6 % 4 == 3]))
check("sum 1/p, p = 1 (4), to 1e6", r1, 1.026, 5e-4); check("sum 1/p, p = 3 (4), to 1e6", r3, 1.361, 5e-4)
check("(1/2) log log 1e6", ll, 1.313, 5e-4)
check("difference class 1", r1 - ll, -0.287, 5e-4); check("difference class 3", r3 - ll, 0.048, 5e-4)
check("sum of the two", r1 + r3 - 2 * ll, -0.2385, 5e-5)
check("M - 1/2", 0.2614972128476428 - 0.5, -0.2385, 5e-5)
check("sum chi_-4(p)/p to 1e6", r1 - r3, -0.335, 5e-4)
check("pi(1e6;4,1)", int(np.sum(P6 % 4 == 1)), 39175, 0); check("pi(1e6;4,3)", int(np.sum(P6 % 4 == 3)), 39322, 0)
# figure ch04-mod5
for x, printed in ((10 ** 6, (2.814, 3.394, 3.269, 2.686)),):
    sel = P6[P6 <= x]
    for a, v in zip((1, 2, 3, 4), printed):
        t = sel[sel % 5 == a]; check("mod 5 class %d at 1e6" % a, float(np.sum(np.log(t) / t)), v, 5e-4)
check("(1/4) log 1e6", 0.25 * math.log(1e6), 3.454, 5e-4)
dmax = 0
for x in (10 ** 2, 10 ** 4, 10 ** 6):
    sel = P6[P6 <= x]
    for a in (1, 2, 3, 4):
        t = sel[sel % 5 == a]; dmax = max(dmax, abs(float(np.sum(np.log(t) / t)) - 0.25 * math.log(x)))
check_true("mod 5: all distances from (1/4) log x below 1", dmax < 1)
# workshop and new exercises
check_true("329 = 7*47", 6 * 5 * 11 - 1 == 329 == 7 * 47 and 7 % 6 == 1 and 47 % 6 == 5)
check_true("57 = 3*19", 57 == 3 * 19 and 57 % 5 == 2 and 3 % 5 == 3 and 19 % 5 == 4)
for P, fac in ((3, {17: 1}), (21, {107: 1}), (273, {1367: 1}), (4641, {23: 1, 1009: 1})):
    check_true("5*%d+2 = %s" % (P, fac), sp.factorint(5 * P + 2) == fac)
check_true("23 = 3, 1009 = 4 mod 5", 23 % 5 == 3 and 1009 % 5 == 4 and 4641 == 3 * 7 * 13 * 17)
check_true("m^2+m+1: 13, 1561 = 7*223", 3*3+3+1 == 13 and 39*39+39+1 == 1561 == 7 * 223 and 223 % 3 == 1)
small = [int(p) for p in P6 if p < 100]
check_true("last digits below 100", [len([p for p in small if p % 10 == d]) for d in (1, 3, 7, 9)] == [5, 7, 6, 5] and len(small) == 25)

finish()
