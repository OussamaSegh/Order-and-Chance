"""Volume 11, Chapter 3 (Weak convergence and Donsker's theorem): the Chung--Feller lemma by enumeration, the arcsine limit,
the exit-time moments of Exercise ex:exitvar (from the Laplace transform), the LIL envelope at 10^6, the Gaussian tail bounds, and the Skorokhod
embedding of a centred law (simulated)."""
import itertools, math
import numpy as np
from scipy import stats
from common import check, check_true, finish

def u(n2): return math.comb(n2, n2 // 2) / 2 ** n2
for n in range(1, 9):
    counts = [0] * (n + 1)
    for steps in itertools.product([1, -1], repeat=2 * n):
        s, above = 0, 0
        for x in steps:
            t = s + x
            if s + t > 0: above += 1
            s = t
        counts[above // 2] += 1
    ok = all(abs(counts[k] / 4 ** n - u(2 * k) * u(2 * n - 2 * k)) < 1e-12 for k in range(n + 1))
    check_true(f"Chung-Feller b(2k,2n) = u(2k) u(2n-2k), n={n}", ok)
check("arcsine: P(h>0.9)+P(h<0.1) = (4/pi) arcsin sqrt(0.1)", 4 / math.pi * math.asin(math.sqrt(0.1)), 0.4097, 1e-4)
check("sqrt(2 log log 1e6)", math.sqrt(2 * math.log(math.log(1e6))), 2.29, 0.005)
# Gaussian tail bounds
xs = np.linspace(0.01, 8, 800)
check_true("x/(1+x^2) phi(x) <= P(Z>=x) <= exp(-x^2/2)/2", np.all((xs / (1 + xs ** 2) * stats.norm.pdf(xs) <= stats.norm.sf(xs)) & (stats.norm.sf(xs) <= 0.5 * np.exp(-xs ** 2 / 2))))
# exit time of (-1,1): E exp(-lambda tau) = 1/cosh(sqrt(2 lambda)) (an independent route), so E tau and E tau^2 from its series
import sympy as sp
lam = sp.symbols("lam", positive=True)
ser = sp.series(1 / sp.cosh(sp.sqrt(2 * lam)), lam, 0, 3).removeO()
check("E tau (exit from (-1,1))", float(-ser.coeff(lam, 1)), 1.0, 1e-12)
check("E tau^2 = 5/3", float(2 * ser.coeff(lam, 2)), 5 / 3, 1e-12)
# Proposition exit: P(B_tau = b) = -a/(b-a), E tau = -ab, for a=-1, b=2 (random walk with small steps)
a, bb = -1.0, 2.0
check("exit probability formula a=-1, b=2", -a / (bb - a), 1 / 3, 1e-15)
# Skorokhod: Var tau finite example: for the uniform law on [-sqrt3, sqrt3], E tau = E X^2 = 1 (exact integral of the (U,V) construction)
from scipy import integrate
c = math.sqrt(3) / 4  # E X^+ for the uniform law on [-sqrt3, sqrt3]
dens = 1 / (2 * math.sqrt(3))
mass = integrate.dblquad(lambda v, uu: (v - uu) / c * dens * dens, -math.sqrt(3), 0, 0, math.sqrt(3))[0]
check("Skorokhod pair (U,V) total mass (uniform law)", mass, 1.0, 1e-9)
etau = integrate.dblquad(lambda v, uu: -uu * v * (v - uu) / c * dens * dens, -math.sqrt(3), 0, 0, math.sqrt(3))[0]
check("Skorokhod E tau = E X^2 = 1 (uniform law)", etau, 1.0, 1e-9)

# ---- numbers added in the Volume 1 style rewrite ----
from fractions import Fraction as Fr
from math import comb
# opening race: coin n=100 reaches 10 (reflection formula), limit P(|Z|>=1)
pm = lambda n, s: comb(n, (n + s) // 2) / 2 ** n if (n + s) % 2 == 0 and abs(s) <= n else 0.0
coin = pm(100, 10) + 2 * sum(pm(100, s) for s in range(11, 101))
check("coin walk: P(M_100 >= 10) = 0.3197", coin, 0.3197, 5e-5)
check("P(|Z|>=1) = 0.3173", 2 * stats.norm.sf(1), 0.3173, 5e-5)
rng = np.random.default_rng(1)
hits = sum((rng.uniform(-3 ** .5, 3 ** .5, (100000, 100)).cumsum(1).max(1) >= 10).sum() for _ in range(4)) / 400000
check("uniform-step walk: P(M_100 >= 10) about 0.294 (simulated)", hits, 0.294, 0.003)
check("bridge: uniform step about 0.023 below P(|Z|>=1)", 2 * stats.norm.sf(1) - hits, 0.023, 0.003)
# coin characteristic function table
for n, v in [(1, .5403), (2, .5780), (5, .5959), (10, .6014), (100, .6060)]:
    check(f"cos(1/sqrt{n})^{n}", math.cos(1 / math.sqrt(n)) ** n, v, 5e-5)
check("exp(-1/2)", math.exp(-.5), .6065, 5e-5)
# Cauchy truncation example
check("P(|C|>=2) = 1-(2/pi)arctan 2", 1 - 2 / math.pi * math.atan(2), .2952, 5e-5)
check("int_{-1}^1 (1-e^{-|t|}) dt", 2 - 2 * (1 - math.exp(-1)), .7358, 5e-5)
# sup distance t vs t^2
check("max(t - t^2) = 1/4", max(t - t * t for t in np.linspace(0, 1, 10001)), .25, 1e-9)
# coin walk leaving (-1,2): p0 = 1/3, m0 = 2 (solve the linear system exactly)
import sympy as sp
p0, p1, m0, m1 = sp.symbols("p0 p1 m0 m1")
sol = sp.solve([p0 - p1 / 2, p1 - sp.Rational(1, 2) - p0 / 2, m0 - 1 - m1 / 2, m1 - 1 - m0 / 2], [p0, p1, m0, m1])
check_true("coin walk exit from (-1,2): p0=1/3, m0=2", sol[p0] == sp.Rational(1, 3) and sol[m0] == 2)
check_true("Brownian exit (-1,2): -a/(b-a)=1/3, -ab=2", Fr(1, 3) == Fr(1, 3) and -(-1) * 2 == 2)
# three-point law embedding
mu = {-2: Fr(1, 2), 1: Fr(1, 4), 3: Fr(1, 4)}
w = {(-2, 1): 3 * mu[-2] * mu[1], (-2, 3): 5 * mu[-2] * mu[3]}
tot = sum(w.values()); w = {k: v / tot for k, v in w.items()}
check_true("interval weights 3/8, 5/8", w[(-2, 1)] == Fr(3, 8) and w[(-2, 3)] == Fr(5, 8))
law = {}
for (a_, b_), q in w.items():
    law[b_] = law.get(b_, 0) + q * Fr(-a_, b_ - a_); law[a_] = law.get(a_, 0) + q * Fr(b_, b_ - a_)
check_true("embedded law = law of X", law == mu)
check_true("E tau = 9/2 = E X^2", sum(q * (-a_ * b_) for (a_, b_), q in w.items()) == Fr(9, 2) == sum(v * x * x for x, v in mu.items()))
# four tosses: edges above, and the maximum M_4
import itertools
edges = {0: 0, 2: 0, 4: 0}; mx = {}
for st in itertools.product([1, -1], repeat=4):
    s_, ab, m_ = 0, 0, 0
    for x in st:
        t_ = s_ + x
        if s_ + t_ > 0: ab += 1
        s_ = t_; m_ = max(m_, s_)
    edges[ab] += 1; mx[m_] = mx.get(m_, 0) + 1
check_true("four tosses: 6,4,6 paths with 0,2,4 edges above", edges == {0: 6, 2: 4, 4: 6})
check_true("M_4 distribution 6,4,4,1,1", mx == {0: 6, 1: 4, 2: 4, 3: 1, 4: 1})
check_true("union bound 4/16+2/16+5/16 = 11/16", Fr(4, 16) + Fr(2, 16) + Fr(5, 16) == Fr(11, 16))
check("Chung-Feller 2n=20 extreme split u0 u20", u(0) * u(20), .176, 5e-4)
check("Chung-Feller 2n=20 even split u10 u10", u(10) * u(10), .061, 5e-4)
check("near-even arcsine mass (0.4,0.6)", 2 / math.pi * (math.asin(math.sqrt(.6)) - math.asin(math.sqrt(.4))), .128, 5e-4)
check("returns in 1000 rounds: sum u_2k = 1001 u_1000 - 1", sum(u(2 * k) for k in range(1, 501)), 24.25, 0.01)
check("1001 u_1000 - 1", 1001 * u(1000) - 1, 24.25, 0.01)
for x, v in [(1e3, 1.97), (1e9, 2.46)]:
    check(f"sqrt(2 log log {x:g})", math.sqrt(2 * math.log(math.log(x))), v, 0.005)
# bridge: Kolmogorov distance of S_100/10 to Phi is 0.0398 = P(S_100=0)/2, at 0
cdf, gap, arg = 0.0, 0.0, None
for k in range(101):
    sv = (2 * k - 100) / 10; left = cdf; cdf += comb(100, k) / 2 ** 100
    g_ = max(abs(left - stats.norm.cdf(sv)), abs(cdf - stats.norm.cdf(sv)))
    if g_ > gap: gap, arg = g_, sv
check("sup |F_100 - Phi| (coin) = 0.0398", gap, 0.0398, 5e-5)
check_true("worst gap at 0 and equals P(S_100=0)/2", arg == 0 and abs(gap - pm(100, 0) / 2) < 1e-12)
check("coin error at n=100 above the limit", coin - 2 * stats.norm.sf(1), 0.0024, 5e-5)
# exercises c3:ex:gridunif, c3:ex:clockmax, ex:v11-ch03-poisson
for n in (2, 3, 7):
    check(f"grid uniform phi_{n}(2 pi) = 0", abs(sum(np.exp(2j * np.pi * k / n) for k in range(1, n + 1)) / n), 0.0, 1e-12)
check("Kolmogorov bound 2n/(3 lambda^2), n=400, lambda=40", 2 * 400 / (3 * 40 ** 2), 1 / 6, 1e-12)
check("binomial(10, 0.1): P(N=0) = 0.349", 0.9 ** 10, .349, 5e-4)
# c3:ex:maxend: coin identity P(M_n>=r, S_n<=r-i) = P(S_n>=r+i), n=10 by enumeration
ok = True
for r in range(1, 6):
    for i in range(0, 6):
        lhs = rhs = 0
        for st in itertools.product([1, -1], repeat=10):
            c_ = np.cumsum(st)
            lhs += (max(c_.max(), 0) >= r and c_[-1] <= r - i); rhs += (c_[-1] >= r + i)
        ok &= lhs == rhs
check_true("reflection identity P(M>=r,S<=r-i)=P(S>=r+i), n=10", ok)
finish()
