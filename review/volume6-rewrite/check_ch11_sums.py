"""Number checks for Volume 6, Chapter 11 (exponential and character sums)."""
import math
import numpy as np
import sympy
from common import primes_upto, check, check_true, finish

def powmod(a, e, m):
    """Vectorised a**e mod m for int64 arrays with m < 3*10^9 (products stay below 2^63)."""
    a = np.asarray(a, dtype=np.int64) % m; r = np.ones_like(a); e = np.asarray(e, dtype=np.int64).copy()
    m = np.asarray(m, dtype=np.int64)
    while np.any(e > 0):
        odd = (e & 1) == 1
        r = np.where(odd, (r * a) % m, r)
        a = (a * a) % m; e >>= 1
    return r

check("1/(2 sqrt e), printed truncated as 0.3032...", math.floor(1e4 / (2 * math.sqrt(math.e))) / 1e4, 0.3032, 1e-9)
check("1/(4 sqrt e) < 0.16", 1 / (4 * math.sqrt(math.e)), 0.1516, 5e-5)

# Figure fig:curlicue: alpha = sqrt2/2, N = 2000
n = np.arange(1, 2001, dtype=np.float64)
S = np.sum(np.exp(2j * np.pi * (math.sqrt(2) / 2) * n * n))
check("curlicue end distance, alpha=sqrt2/2, N=2000", abs(S), 36, 0.5)
check("sqrt 2000", math.sqrt(2000), 45, 0.5)

# Exercise ex:weylsqrt2
for N, printed in ((10**3, 16.5), (10**4, 98.6), (10**5, 132.6)):
    m = np.arange(1, N + 1, dtype=np.float64)
    # reduce sqrt2*m^2 mod 1 exactly enough: use integers for m^2 and high-precision sqrt2 split
    m2 = (np.arange(1, N + 1, dtype=np.int64)) ** 2
    hi, lo = 1.4142135623730951, -9.667293313452913e-17
    frac = (m2 * hi) % 1.0 + m2 * lo
    val = abs(np.sum(np.exp(2j * np.pi * frac)))
    check(f"|sum e(sqrt2 n^2)| at N={N}", val, printed, 0.05)
    check_true(f"below sqrt(N log N) at N={N}", val < math.sqrt(N * math.log(N)))

# Polya-Vinogradov example, p = 1000003
p = 1000003
assert sympy.isprime(p)
a = np.arange(1, p, dtype=np.int64)
chi = powmod(a, (p - 1) // 2, p); chi = np.where(chi == 1, 1, -1)
ps = np.concatenate(([0], np.cumsum(chi)))
mx = int(ps.max() - ps.min())
check("largest interval character sum, p=1000003", mx, 1205, 0)
check("ratio to sqrt p", mx / math.sqrt(p), 1.2, 0.05)

# least non-residues n(p), p < 10^8
P = primes_upto(10 ** 8)
odd = P[1:]
npv = np.zeros(len(odd), dtype=np.int64)
rem = np.arange(len(odd))
Q = list(primes_upto(200))
for q in Q:
    pp = odd[rem]
    isnon = powmod(np.full(len(pp), q), (pp - 1) // 2, pp) == pp - 1
    npv[rem[isnon]] = q
    rem = rem[~isnon]
    if len(rem) == 0: break
check_true("every n(p) found below 200", len(rem) == 0)
m6 = odd < 10 ** 6
i = np.argmax(npv[m6]); 
check("record n(p), p<10^6", npv[m6][i], 43, 0); check("... at p", odd[m6][i], 366791, 0)
check("exponent log 43 / log 366791", math.log(43) / math.log(366791), 0.29, 5e-3)
check("largest n(p), p<10^8", npv.max(), 67, 0)
check("... at p", odd[np.argmax(npv)], 48473881, 0)
for e, printed in ((4, 3.4943), (5, 3.6004), (6, 3.6461), (7, 3.6631), (8, 3.6706)):
    x = 10 ** e
    sel = odd <= x   # mean over the odd primes p <= x
    check(f"untruncated mean n(p) over odd p <= 10^{e}", npv[sel].mean(), printed, 5e-5)
pi8 = len(P)
for q, printed in ((2, 0.500061), (3, 0.250012), (5, 0.125011), (7, 0.062525), (11, 0.031265), (13, 0.015576), (17, 0.007857)):
    check(f"proportion n(p)={q} below 10^8", np.sum(npv == q) / pi8, printed, 5e-7)
Y = math.log(1e8) / 3
check("log(10^8)/3", Y, 6.14, 5e-3)
check("primes with n(p) > log x/3", int(np.sum(npv > Y)), 719697, 0)
check("truncated mean at 10^8", np.minimum(npv, Y).sum() / pi8, 3.1422, 5e-5)
check("2/2+3/4+5/8+6.14/8", 1 + .75 + .625 + 6.14 / 8, 3.1425, 5e-5)
pk = list(sympy.primerange(2, 2000))
check("E = sum p_k/2^k", sum(q / 2 ** (k + 1) for k, q in enumerate(pk)), 3.67464, 5e-6)

# least primitive roots, p < 10^6
recs, best, worst = [], 0, 0.0
for p in map(int, primes_upto(10 ** 6)[1:]):
    fs = sympy.primefactors(p - 1)
    g = 2
    while any(pow(g, (p - 1) // f, p) == 1 for f in fs): g += 1
    if g > best: best = g; recs.append((p, g))
    if p > 1000:
        phi = p - 1
        for f in fs: phi = phi // f * (f - 1)
        bound = 2 ** len(fs) * (p - 1) / phi * math.sqrt(p) * (1 + math.log(p)) + 1
        worst = max(worst, g / bound)
printed = [(3, 2), (7, 3), (23, 5), (41, 6), (71, 7), (191, 19), (409, 21), (2161, 23), (5881, 31), (36721, 37), (55441, 38), (71761, 44), (110881, 69), (760321, 73)]
check_true("records of g(p) below 10^6 match the list", recs == printed)
if recs != printed: print(recs)
check_true("g(p) <= 0.0055 * bound for 1000<p<10^6", worst <= 0.0055)
print(f"   worst ratio {worst:.5f}")
p = 999983
check_true("sqrt p (1+log p) > 10^4 near 10^6", math.sqrt(p) * (1 + math.log(p)) > 1e4)
# ---- added with the complete rewrite: new examples, figures, workshop, exercises ----
import cmath, mpmath
from collections import Counter
E = lambda x: cmath.exp(2j * math.pi * x)
check("|sum_{n<=5} e(n/10)|", abs(sum(E(n / 10) for n in range(1, 6))), 3.236, 5e-4)
check("|sum_{n<=10} e(n/100)|", abs(sum(E(n / 100) for n in range(1, 11))), 9.838, 5e-4)
check_true("max of |sin 10 pi b / sin pi b| away from integers (b in [0.1,0.9]) < 2.3",
           max(abs(math.sin(10 * math.pi * b) / math.sin(math.pi * b)) for b in np.linspace(0.1, 0.9, 8001)) < 2.3)
z = [E(n * n / 4) for n in (1, 2, 3)]
check("|S|^2 for z_n = e(n^2/4), N=3", abs(sum(z)) ** 2, 5, 1e-9)
check("block of seven: 2(7+7/2+7/3)", 2 * (7 + 3.5 + 7 / 3), 25.67, 5e-3)
check("1393^2 - 2*985^2 = -1", 1393 ** 2 - 2 * 985 ** 2, -1, 0)
check("|sqrt2 - 1393/985| q^2", abs(math.sqrt(2) - 1393 / 985) * 985 ** 2, 0.354, 5e-4)
Bw = 1000 + 2 * (2000 / 985 + 1) * (4000 + 1970 + 1970 * math.log(985))
check("Weyl bound at N=1000, q=985", Bw, 119482, 1); check("its square root", math.sqrt(Bw), 345.7, 0.05)
m2 = np.arange(1, 1001, dtype=np.int64) ** 2
fr = ((m2 * 1.4142135623730951) % 1.0 + m2 * -9.667293313452913e-17) % 1.0
h, _ = np.histogram(fr, bins=10, range=(0, 1))
check("min bin {n^2 sqrt2}", int(h.min()), 89, 0); check("max bin {n^2 sqrt2}", int(h.max()), 111, 0)
Sw = np.abs(np.cumsum(np.exp(2j * np.pi * fr)))
check("max |S_N|, alpha=sqrt2, N<=1000", float(Sw.max()), 29.4, 0.05); check("... at N", int(Sw.argmax()) + 1, 840, 0)
check("|sum_{20<=n<=60} e(n^2/400)|", abs(sum(E(n * n / 400) for n in range(20, 61))), 1.60, 5e-3)
lam = 0.75 * 20000 ** -0.5
check("lambda for n^{3/2}", lam, 0.005303, 5e-7)
check("second derivative bound for n^{3/2}", 4 * math.sqrt(2) * 1e4 * math.sqrt(lam) + 12 / math.sqrt(lam), 4284, 1)
mpmath.mp.dps = 30
check("|sum_{10^4<=n<=2 10^4} e(n^{3/2})|", float(abs(mpmath.fsum(mpmath.expjpi(2 * mpmath.mpf(n) ** 1.5) for n in range(10 ** 4, 2 * 10 ** 4 + 1)))), 258, 0.5)
chi11 = [1 if pow(n, 5, 11) == 1 else -1 for n in range(1, 11)]
check_true("Legendre mod 11 values", chi11 == [1, -1, 1, 1, 1, -1, -1, -1, 1, -1])
check("sqrt11 (1+log 11)", math.sqrt(11) * (1 + math.log(11)), 11.27, 5e-3)
chi5 = {1: 1, 2: -1, 3: -1, 4: 1}
check("Gauss sum mod 5 = sqrt5", abs(sum(chi5[a] * E(a / 5) for a in chi5) - math.sqrt(5)), 0, 1e-12)
check("sum chi(a) e(2a/5) = -sqrt5", abs(sum(chi5[a] * E(2 * a / 5) for a in chi5) + math.sqrt(5)), 0, 1e-12)
p = 1019; ch = powmod(np.arange(1, p), (p - 1) // 2, p); ch = np.where(ch == 1, 1, -1)
ps = np.concatenate(([0], np.cumsum(ch)))
check("p=1019 walk max", int(ps.max()), 39, 0); check("p=1019 walk min", int(ps.min()), -1, 0); check("at x=509", int(ps[509]), 39, 0)
check("sqrt 1019", math.sqrt(1019), 31.9, 0.05); check("PV bound 1019", math.sqrt(1019) * (1 + math.log(1019)), 253, 0.5)
check("7-smooth integers up to 100", sum(1 for n in range(1, 101) if max(sympy.primefactors(n) or [1]) <= 7), 46, 0)
check_true("O(p^0.3033) covers 1/(2 sqrt e)", 1 / (2 * math.sqrt(math.e)) < 0.3033)
def J(N, k):
    c = Counter(a ** k + b ** k for a in range(1, N + 1) for b in range(1, N + 1)); return sum(v * v for v in c.values())
check_true("J(N) = 2N^2-N for N<=6", all(J(N, 2) == 2 * N * N - N for N in range(1, 7)))
check("J(7)", J(7, 2), 95, 0); check("J(1000)", J(1000, 2), 4656580, 0); check("trivial at 1000", 2 * 10 ** 6 - 1000, 1999000, 0)
check_true("linear fourth moment (2N^3+N)/3, N<=30", all(J(N, 1) == (2 * N ** 3 + N) // 3 for N in range(1, 31)))
al = np.linspace(0, 1, 200001)[:-1]
S10 = np.abs(np.exp(2j * np.pi * np.outer(al, np.arange(1, 11) ** 2)).sum(axis=1)) ** 2
check("mean of |S|^2, N=10", float(S10.mean()), 10, 1e-6)
for a, v in ((0.25, 50), (1 / 3, 37), (0.5, 0)):
    check(f"|S({a:.4f})|^2, N=10", abs(sum(E(a * n * n) for n in range(1, 11))) ** 2, v, 1e-9)
chi13 = [1 if pow(n, 6, 13) == 1 else -1 for n in range(1, 13)]
check_true("Legendre mod 13 values", chi13 == [1, -1, 1, 1, -1, -1, -1, -1, 1, 1, -1, 1])
check("|sum_{1000<n<=2000} n^{100 i}|", abs(sum(cmath.exp(100j * math.log(n)) for n in range(1001, 2001))), 10.3, 0.05)
check("1 + 4 pi 1000/100", 1 + 4 * math.pi * 10, 126.7, 0.05)
finish()
