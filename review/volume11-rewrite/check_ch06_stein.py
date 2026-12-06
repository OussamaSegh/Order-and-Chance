"""Chapter 6 (Stein's method): check every printed number."""
import math
import numpy as np
from scipy.stats import norm, hypergeom
from scipy.integrate import quad
from common import check, check_true, finish

# constant 2 psi(w) psi(-w) / phi(w) max = sqrt(2/pi) at 0  (psi = Phi on (-inf,w]?)
check("2phi(0)=sqrt(2/pi)", 2 * norm.pdf(0), 0.80, 0.005)
w = np.linspace(-6, 6, 120001)
psi = lambda x: norm.pdf(x) - x * norm.sf(x)
g = 2 * psi(w) * psi(-w) / norm.pdf(w)
check_true("max of 2psi(w)psi(-w)/phi(w) is sqrt(2/pi) at w=0", abs(w[np.argmax(g)]) < 1e-3 and abs(g.max() - math.sqrt(2 / math.pi)) < 1e-9 and np.all(g <= 2 * norm.pdf(0) + 1))

# birthdays
lam = math.comb(23, 2) / 365
check("birthday lambda", lam, 0.693, 0.0005)
check("birthday e^-lambda", math.exp(-lam), 0.500, 0.0005)
exact = math.prod((365 - k) / 365 for k in range(23))
check("birthday exact", exact, 0.493, 0.0005)
check("birthday bound", (4 * 23 - 7) * (1 - math.exp(-lam)) / 365, 0.12, 0.005)

# figure: max true error over n
errs = []
for n in range(1, 80):
    ex = math.prod((365 - k) / 365 for k in range(n))
    errs.append(abs(ex - math.exp(-math.comb(n, 2) / 365)))
check_true("figure: true error never exceeds 0.011 (max=%.4f)" % max(errs), max(errs) <= 0.011)

# hashes
d = 2 ** 32
n = 10 ** 5
lam = math.comb(n, 2) / d
check("hash lambda", lam, 1.164, 0.0005)
check("hash e^-lambda", math.exp(-lam), 0.312, 0.0005)
b = (4 * n - 7) * (1 - math.exp(-lam)) / d
check_true("hash bound %.3g <= 6.5e-5" % b, b <= 6.5e-5)
n = 77163
lam = math.comb(n, 2) / d
check("77163: 1-e^-lambda", 1 - math.exp(-lam), 0.5, 4e-5)
b = (4 * n - 7) * (1 - math.exp(-lam)) / d
check_true("77163: |1-e^-lam - 1/2| + bound %.3g < 4e-5" % (abs(1 - math.exp(-lam) - .5) + b), abs(1 - math.exp(-lam) - .5) + b < 4e-5)

# poll: m=1000, N=10^4, p=1/2
N, m, K = 10 ** 4, 1000, 5000
sig = math.sqrt(m * 0.25 * (N - m) / (N - 1))
check("poll sigma", sig, 15, 0.05)
check("poll bound", 2 / sig + 4 / N, 0.13, 0.005)
ks = np.arange(0, m + 1)
pm = hypergeom.pmf(ks, N, K, m)
F = np.cumsum(pm)
# Wasserstein distance = integral |F_W - Phi|
xs = (ks - m / 2) / sig
dw = 0.0
for i in range(len(ks) - 1):
    a, bb = xs[i], xs[i + 1]
    dw += quad(lambda t: abs(F[i] - norm.cdf(t)), a, bb)[0]
dw += quad(lambda t: norm.cdf(t), -np.inf, xs[0])[0] + quad(lambda t: norm.sf(t), xs[-1], np.inf)[0]
check("poll true d_W", dw, 0.017, 0.0015)

# near-birthdays n=14 on circle
n = 14
lam = 3 * math.comb(n, 2) / 365
check("near lambda", lam, 0.748, 0.0005)
check("near e^-lambda", math.exp(-lam), 0.473, 0.0005)
check("near bound", (4 * n - 7) * 3 / 365 * (1 - math.exp(-lam)), 0.21, 0.005)
d = 365
exact = math.prod(range(d - 2 * n + 1, d - n)) / d ** (n - 1)
check("near exact P(no close pair)", exact, 0.463, 0.0005)
# brute-force sanity of the formula on a small circle
import itertools
dd, nn = 12, 3
cnt = sum(1 for t in itertools.product(range(dd), repeat=nn)
          if all(min((t[i] - t[j]) % dd, (t[j] - t[i]) % dd) >= 2 for i in range(nn) for j in range(i)))
check_true("circular formula, d=12,n=3", abs(cnt / dd ** nn - math.prod(range(dd - 2 * nn + 1, dd - nn)) / dd ** (nn - 1)) < 1e-12)

# head runs
n = 10 ** 6
best = min(range(5, 30), key=lambda r: abs(math.exp(-n * 2.0 ** (-r - 1)) - 0.5))
check("best r", best, 19, 0)
lam = n * 2.0 ** (-20)
check("runs lambda", lam, 0.95, 0.005)
check("runs e^-lambda", math.exp(-lam), 0.39, 0.005)
check("runs 1-e^-lambda", 1 - math.exp(-lam), 0.61, 0.005)
check_true("39*2^-20 < 4e-5", 39 * 2.0 ** -20 < 4e-5)
check("2^(r+1) ~ n/log2", n / math.log(2), 1.44e6, 0.005e6)

# ---- numbers added in the Volume 1 style rewrite ----
import itertools
from collections import Counter
from scipy.stats import poisson, binom
# opening: four dice
c = Counter(sum(1 for i in range(4) for j in range(i) if t[i] == t[j]) for t in itertools.product(range(6), repeat=4))
check_true("four dice counts 360,720,90,120,6", dict(c) == {0: 360, 1: 720, 2: 90, 3: 120, 6: 6})
check("four dice P(0)", 360 / 1296, 0.278, 0.0005)
check("e^-1", math.exp(-1), 0.368, 0.0005)
tv4 = 0.5 * sum(abs(c.get(k, 0) / 1296 - poisson.pmf(k, 1)) for k in range(60))
check("four dice TV", tv4, 0.223, 0.0005)
check("four dice CS bound", 9 * (1 - math.exp(-1)) / 6, 0.95, 0.005)
# three dice exercise
c3 = Counter(sum(1 for i in range(3) for j in range(i) if t[i] == t[j]) for t in itertools.product(range(6), repeat=3))
check_true("three dice counts", dict(c3) == {0: 120, 1: 90, 3: 6})
tv3 = 0.5 * sum(abs(c3.get(k, 0) / 216 - poisson.pmf(k, .5)) for k in range(60))
check("three dice TV", tv3, 0.129, 0.0005)
check("three dice bound", 5 * (1 - math.exp(-.5)) / 6, 0.328, 0.0005)
# ten coins fourth moment
n = 10
ES4 = sum(math.comb(n, k) * (2 * k - n) ** 4 for k in range(n + 1)) / 2 ** n
check("ten coins E S^4", ES4, 280, 0)
check_true("n + 3n(n-1) formula", all(sum(math.comb(m, k) * (2 * k - m) ** 4 for k in range(m + 1)) == 2 ** m * (m + 3 * m * (m - 1)) for m in range(1, 15)))
# one coin
v = 4 * norm.cdf(1) - 3 - 2 * norm.pdf(0) + 4 * norm.pdf(1)
check("one coin d_W", v, 0.535, 0.0005)
check("one coin d_W integral", quad(lambda z: abs(abs(z) - 1) * norm.pdf(z), -np.inf, np.inf)[0], 0.535, 0.0005)
check("one coin dK bound", (2 / math.pi) ** .25 * math.sqrt(v), 0.65, 0.005)
check("one coin dK", 0.5 - norm.cdf(-1), 0.341, 0.0005)
def dwcoins(n):
    ks = np.arange(n + 1); pm = np.array([math.comb(n, k) for k in ks]) / 2 ** n
    xs = (2 * ks - n) / math.sqrt(n); F = np.cumsum(pm)
    d = quad(norm.cdf, -np.inf, xs[0])[0] + quad(norm.sf, xs[-1], np.inf)[0]
    for i in range(n):
        d += quad(lambda t: abs(F[i] - norm.cdf(t)), xs[i], xs[i + 1])[0]
    return d
check("ten coins d_W", dwcoins(10), 0.159, 0.0005)
check("ten coins Stein bound", 3 / math.sqrt(10), 0.95, 0.005)
# four-ball urn
pS = {0: 1 / 6, 1: 4 / 6, 2: 1 / 6}
check("urn variance", sum(q * (k - 1) ** 2 for k, q in pS.items()), 1 / 3, 1e-12)
check("urn mean of E[D^2|S]/2", 1 / 6 * 1.5 + 4 / 6 * .75 + 1 / 6 * 1.5, 1, 1e-12)
# Poisson solution lambda=1, A={0}
g = [0.0]
for k in range(4):
    g.append((1 if k == 0 else 0) - math.exp(-1) + k * g[k])
check("g(1)", g[1], 0.6321, 0.00005); check("g(2)", g[2], 0.2642, 0.00005)
check("g(3)", g[3], 0.1606, 0.00005); check("g(4)", g[4], 0.1139, 0.00005)
# 2^16 identifiers
lam = math.comb(2 ** 16, 2) / 2 ** 32
check("2^16 lambda", lam, 0.49999, 0.000005); check("2^16 collision", 1 - math.exp(-lam), 0.39, 0.005)
check("even odds n", math.sqrt(2 * math.log(2) * 2 ** 32) + .5, 77163, 0.6)
# pairs figure: simulated values within 0.02 of Poisson
sim = [0.4925, 0.3627, 0.1117, 0.0257, 0.0060, 0.0010]
check_true("pairs within 0.02", max(abs(a - poisson.pmf(k, 253 / 365)) for k, a in enumerate(sim)) < 0.02)
# triangles n=100, p=0.02
n, p = 100, 0.02
lam = math.comb(n, 3) * p ** 3
check("tri lambda", lam, 1.294, 0.0005); check("tri e^-lambda", math.exp(-lam), 0.274, 0.0005)
check("tri crude bound", 32 / 200 + 64 / 20000, 0.163, 0.0005)
check("tri factor", (1 - math.exp(-lam)) / lam, 0.561, 0.0005)
b1 = math.comb(n, 3) * (3 * n - 8) * p ** 6; b2 = math.comb(n, 3) * 3 * (n - 3) * p ** 5
check("tri exact bound", (b1 + b2) * (1 - math.exp(-lam)) / lam, 0.086, 0.0005)
tri = [0.2958, 0.3379, 0.2172, 0.0970, 0.0370, 0.0110, 0.0029]
tvs = 0.5 * (sum(abs(a - poisson.pmf(k, lam)) for k, a in enumerate(tri)) + abs(1 - sum(tri) - poisson.sf(6, lam)))
check("tri simulated TV about 0.03", tvs, 0.03, 0.006)
# workshop: longest run
def p_norun(n, r):
    st = np.zeros(r); st[0] = 1.0
    for _ in range(n):
        new = np.zeros(r); new[0] = st.sum() / 2; new[1:] = st[:-1] / 2; st = new
    return st.sum()
a = [1, 2, 4]
for k in range(3, 11): a.append(a[-1] + a[-2] + a[-3])
check_true("tribonacci 7..504", a[3:] == [7, 13, 24, 44, 81, 149, 274, 504])
check("no HHH in 10", p_norun(10, 3), 504 / 1024, 1e-12)
check("no run7 in 200", p_norun(200, 7), 0.456, 0.0005)
check("no run6 in 200", p_norun(200, 6), 0.199, 0.0005)
check("no run8 in 200", p_norun(200, 8), 0.680, 0.0005)
check("windows 200,7", 194 / 128, 1.52, 0.005); check("windows guess", math.exp(-194 / 128), 0.220, 0.0005)
L = lambda n, r: 2.0 ** -r + (n - r) * 2.0 ** (-r - 1)
B = lambda n, r: (1 - math.exp(-L(n, r))) * (r + 1) * 2.0 ** -r
check("starts lambda r=7", L(200, 7), 0.762, 0.0005); check("starts e^-lam", math.exp(-L(200, 7)), 0.467, 0.0005)
check("bound r=7", B(200, 7), 0.033, 0.0005); check("1-e^-lam r=7", 1 - math.exp(-L(200, 7)), 0.533, 0.0005)
check("exact run7", 1 - p_norun(200, 7), 0.544, 0.0005)
check("r=6 estimate", 1 - math.exp(-L(200, 6)), 0.784, 0.0005); check("bound r=6", B(200, 6), 0.086, 0.0005)
check("exact run6", 1 - p_norun(200, 6), 0.801, 0.0005)
check("2(1-e^-0.7)", 2 * (1 - math.exp(-0.7)), 1.007, 0.0005)
check("r=8 lambda", L(200, 8), 0.379, 0.0005); check("r=8 e^-lam", math.exp(-L(200, 8)), 0.685, 0.0005)
check("r=8 bound", B(200, 8), 0.011, 0.0005)
check("mission", math.exp(-L(200, 8)) - math.exp(-L(200, 7)), 0.218, 0.0005)
check("mission exact", p_norun(200, 8) - p_norun(200, 7), 0.224, 0.0005)
check("longest = 6", p_norun(200, 7) - p_norun(200, 6), 0.257, 0.0005)
check_true("6 is the mode", max(range(1, 30), key=lambda k: p_norun(200, k + 1) - p_norun(200, k)) == 6)
check_true("every exact dot in the band r=4..11", all(abs(p_norun(200, r) - math.exp(-L(200, r))) <= B(200, r) for r in range(4, 12)))
# bridge
check("P(S>=80 of 100)", binom.sf(79, 100, .5) * 1e10, 5.6, 0.05)
check("P(Z>=6)", norm.sf(6) * 1e10, 9.9, 0.05)
check_true("0.3 / 5.6e-10 is about five hundred million", 4.5e8 < 0.3 / binom.sf(79, 100, .5) < 5.5e8)
check("I(0.8)", 0.8 * math.log(1.6) + 0.2 * math.log(0.4), 0.193, 0.0005)
# pass 3: Le Cam vs Chen-Stein for Binomial(100, 0.02), closing Chapter 5's question
from scipy.stats import binom as _binom, poisson as _poisson
_k = np.arange(0, 101)
_tv = 0.5 * np.abs(_binom.pmf(_k, 100, 0.02) - _poisson.pmf(_k, 2)).sum() + 0.5 * _poisson.sf(100, 2)
check("TV Bin(100,.02) vs Po(2)", _tv, 0.0046, 0.00005)
check("Chen-Stein 2(1-e^-2)/100", 2 * (1 - math.exp(-2)) / 100, 0.017, 0.0005)
check("Le Cam 100*0.02^2", 100 * 0.02 ** 2, 0.04, 1e-12)
# pass 3: ex:headruns rewritten (n = 10^6, workshop bound)
for _r, _lam, _e, _b in [(19, 0.9537, 0.3853, 2.3e-5), (20, 0.4768, 0.6207, 7.6e-6)]:
    _L = 2.0 ** -_r + (10 ** 6 - _r) * 2.0 ** (-_r - 1)
    check("headruns lambda r=%d" % _r, _L, _lam, 0.00005)
    check("headruns e^-lambda r=%d" % _r, math.exp(-_L), _e, 0.00005)
    check("headruns bound r=%d" % _r, (1 - math.exp(-_L)) * (_r + 1) * 2.0 ** -_r * 1e6, _b * 1e6, 0.05 * _b * 1e6)
check("headruns 1-0.3853", 1 - math.exp(-(2.0 ** -19 + (10 ** 6 - 19) * 2.0 ** -20)), 0.6147, 0.00005)
finish()
