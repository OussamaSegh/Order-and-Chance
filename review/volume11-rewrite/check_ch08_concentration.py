"""Chapter 8 (concentration): check every printed number."""
import math, re, bisect
import numpy as np
from scipy.special import gammaln
from common import check, check_true, finish

# balls in bins: t=5000, C=1e6
check("Azuma exponent", 5000 ** 2 / (2 * 1e6), 12.5, 0)
check("McDiarmid exponent", 2 * 5000 ** 2 / 1e6, 50, 0)

# thin shell n=1e6
n = 10 ** 6
EZ = math.exp(0.5 * math.log(2) + gammaln((n + 1) / 2) - gammaln(n / 2))
check_true("E|Z| in [999,1000] (%.4f)" % EZ, 999 <= EZ <= 1000)
check_true("1-2e^{-4.5} >= 0.97", 1 - 2 * math.exp(-4.5) >= 0.97)
for m in [20, 200, 2000]:
    EZm = math.exp(0.5 * math.log(2) + gammaln((m + 1) / 2) - gammaln(m / 2))
    check("E|Z|-sqrt n ~ -1/(4 sqrt n), n=%d" % m, (EZm - math.sqrt(m)) * 4 * math.sqrt(m), -1, 0.02)
    check("Var|Z| ~ 1/2, n=%d" % m, m - EZm ** 2, 0.5, 0.02)
check("1/sqrt2", 1 / math.sqrt(2), 0.71, 0.005)

# JL
N, eps = 10 ** 6, 0.1
k = 4 * math.log(N) / (eps ** 2 / 2 - eps ** 3 / 3)
check("JL k", math.floor(k) + 1, 11842, 0)
check_true("1e7/11842 > 800", 1e7 / 11842 > 800)

# Talagrand numeric
check_true("e^{1/4}<1.29<2-e^{-1/2}", math.exp(0.25) < 1.29 < 2 - math.exp(-0.5))
u = np.linspace(-0.5, 0, 10001)
check_true("e^{-u-u^2} <= 2-e^u on [-1/2,0]", np.all(np.exp(-u - u * u) <= 2 - np.exp(u) + 1e-15))
r = np.linspace(1e-6, 1, 2001); lam = np.linspace(0, 1, 2001)
best = np.min(r[:, None] ** (-lam[None, :]) * np.exp((1 - lam[None, :]) ** 2 / 4), axis=1)
check_true("min_lambda r^-lambda e^{(1-lambda)^2/4} <= 2-r", np.all(best <= 2 - r + 1e-9))

# LIS figure
src = open("../../volume11-randomness/figures/ch08-lis.tex").read()
pts = [(float(a), float(b)) for a, b in re.findall(r"\\fill\[black!45\] \(([\d.]+),([\d.]+)\)", src)]
check("figure points", len(pts), 300, 0)
pts.sort()
ys = [p[1] for p in pts]
tails = []
for y in ys:
    i = bisect.bisect_left(tails, y)
    if i == len(tails): tails.append(y)
    else: tails[i] = y
check("figure LIS", len(tails), 29, 0)
check("2 sqrt 300", 2 * math.sqrt(300), 34.6, 0.05)
check_true("all y distinct", len(set(ys)) == 300)
# ---- numbers added in the Volume 1 style rewrite ----
from fractions import Fraction as Fr
import itertools
from mpmath import mp, mpf, binomial as mbin, stirling2, factorial as mfac
from scipy import stats
mp.dps = 30
# empty bins, 100 balls in 100 bins: exact law
nb = 100
Pb = [mbin(nb, j) * stirling2(nb, nb - j) * mfac(nb - j) / mpf(nb) ** nb for j in range(nb + 1)]
mu = sum(j * Pb[j] for j in range(nb + 1)); var = sum(j * j * Pb[j] for j in range(nb + 1)) - mu ** 2
check("bins: (1-1/100)^100", float((1 - mpf(1) / 100) ** 100), 0.366, 0.0005)
check("bins: mean", float(mu), 36.6, 0.05)
check("bins: sd", float(var ** 0.5), 3.1, 0.05)
check("bins: exact variance", float(var), 9.74, 0.005)
check("bins: P(28<=Y<=45)", float(sum(Pb[28:46])), 0.996, 0.0005)
check("bins: P(|Y-mu|>=15) (x1e-6)", float(sum(Pb[j] for j in range(nb + 1) if abs(j - mu) >= 15)) * 1e6, 1.2, 0.05)
check("bins: 1/P(outside mean+-10) ~ 800", float(1 / sum(Pb[j] for j in range(nb + 1) if abs(j - mu) > 10)), 800, 10)
check("bins: Chebyshev 9.74/225", float(var / 225), 0.043, 0.0005)
check("bins: McDiarmid 2e^-4.5", 2 * math.exp(-4.5), 0.022, 0.0005)
check("bins: Azuma 2e^-225/200", 2 * math.exp(-225 / 200), 0.65, 0.005)
# three coins
check_true("max of three coins: Var = 7/64", Fr(7, 8) * Fr(1, 8) == Fr(7, 64))
check("7/64", 7 / 64, 0.109, 0.0005)
check("3/16", 3 / 16, 0.19, 0.005)
# three balls in three bins: M_0 = 8/9, M_2 in {4/3, 2/3}
check_true("three balls: M0 = 8/9", 3 * Fr(2, 3) ** 3 == Fr(8, 9))
check_true("three balls: M1 = 8/9", 2 * Fr(2, 3) ** 2 == Fr(8, 9))
# LIS mean bounds and simulation
check("sqrt 300", math.sqrt(300), 17.3, 0.05)
check("2e sqrt 300 + 1", 2 * math.e * math.sqrt(300) + 1, 95.2, 0.05)
rng = np.random.default_rng(8)
def lis(p):
    t = []
    for v in p:
        i = bisect.bisect_left(t, v)
        if i == len(t): t.append(v)
        else: t[i] = v
    return len(t)
Ls = np.array([lis(rng.permutation(300)) for _ in range(20000)])
check("LIS_300 simulated mean", Ls.mean(), 30.6, 0.1)
check("LIS_300 simulated sd", Ls.std(), 2.1, 0.1)
check("sqrt 30.6", math.sqrt(30.6), 5.5, 0.05)
# Rayleigh and Gaussian lengths
check("sqrt(pi/2)", math.sqrt(math.pi / 2), 1.2533, 0.00005)
check("2-pi/2", 2 - math.pi / 2, 0.429, 0.0005)
EZ100 = math.exp(0.5 * math.log(2) + gammaln(50.5) - gammaln(50))
check("E|Z|, n=100", EZ100, 9.97503, 0.000005)
check("Var|Z|, n=100", 100 - EZ100 ** 2, 0.499, 0.0005)
check("E|Z|, n=1e6", EZ, 999.99975, 0.000005)
mp.dps = 40
EZm = mp.sqrt(2) * mp.gamma(mpf(10 ** 6 + 1) / 2) / mp.gamma(mpf(10 ** 6) / 2)
check("Var|Z|, n=1e6", float(10 ** 6 - EZm ** 2), 0.49999987, 0.000000005)
# OU example: Var Z^2 = 2, E 4Z^2 = 4 (moments)
check_true("Var Z^2 = 2", stats.norm.moment(4) - 1 == 2)
# chi-square
for kk, sd, out in [(100, 0.14, 0.479), (1000, 0.045, 0.025)]:
    c = stats.chi2(kk)
    check("chi2 sd sqrt(2/k), k=%d" % kk, math.sqrt(2 / kk), sd, 0.0005 if kk == 1000 else 0.005)
    check("chi2 P outside [0.9,1.1], k=%d" % kk, c.cdf(0.9 * kk) + c.sf(1.1 * kk), out, 0.0005)
c = stats.chi2(1000)
check("lemma upper bound k=1000", math.exp(-500 * (0.005 - 0.001 / 3)), 0.097, 0.0005)
check("lemma lower bound k=1000", math.exp(-500 * 0.005), 0.082, 0.0005)
check("exact upper tail k=1000", c.sf(1100), 0.015, 0.0005)
check("exact lower tail k=1000", c.cdf(900), 0.011, 0.0005)
check("JL k for 40 points", math.floor(4 * math.log(40) / (eps ** 2 / 2 - eps ** 3 / 3)) + 1, 3162, 0)
check("billion/million log ratio", math.log(1e9) / math.log(1e6), 1.5, 0)
check("780 pairs of 40", math.comb(40, 2), 780, 0)
# JL figure: fraction of ratios in the band 1 +- 0.1, read from the histograms
srcj = open("../../volume11-randomness/figures/c08-jl.tex").read()
fr = {}
for line in srcj.splitlines():
    if line.startswith("\\draw[MidnightBlue") or line.startswith("\\draw[BrickRed"):
        q = [tuple(map(float, x)) for x in re.findall(r"\(([-\d.]+),([-\d.]+)\)", line)]
        bins = {round(x1, 3): y1 for (x1, y1), (x2, y2) in zip(q, q[1:]) if y1 == y2 and x2 > x1}
        fr[line[6:9]] = sum(h for x, h in bins.items() if 2.099 <= x < 2.94) / sum(bins.values())
check("JL figure: k=800 in band", fr["Mid"], 0.94, 0.005)
check("JL figure: k=50 in band", fr["Bri"], 0.37, 0.005)
# Talagrand section and workshop
ln200 = math.log(200)
check("McDiarmid window LIS n=1e6 at 0.01", math.sqrt(1e6 * ln200 / 2), 1630, 5)
a4 = 4 * ln200
check("Talagrand upper window, M=2000", (a4 + math.sqrt(a4 * a4 + 4 * a4 * 2000)) / 2, 217, 0.5)
check("Talagrand lower window, M=2000", math.sqrt(a4 * 2000), 206, 0.5)
check("1/sqrt3", 1 / math.sqrt(3), 0.577, 0.0005)
def chi(n, E):
    adj = [0] * n
    for a, b in E: adj[a] |= 1 << b; adj[b] |= 1 << a
    for k in range(1, n + 1):
        col = [-1] * n
        def bt(v):
            if v == n: return True
            for cc in range(k):
                if all(not (adj[v] >> u & 1) or col[u] != cc for u in range(v)):
                    col[v] = cc
                    if bt(v + 1): return True
            col[v] = -1
            return False
        if bt(0): return k
pairs = list(itertools.combinations(range(4), 2))
vals = [chi(4, [pairs[i] for i in range(6) if m >> i & 1]) for m in range(64)]
check_true("chi on 4 vertices: counts 1,40,22,1", [vals.count(j) for j in (1, 2, 3, 4)] == [1, 40, 22, 1])
mch = Fr(sum(vals), 64); vch = Fr(sum(v * v for v in vals), 64) - mch ** 2
check_true("chi mean 151/64, variance 1199/4096", mch == Fr(151, 64) and vch == Fr(1199, 4096))
check("151/64", 151 / 64, 2.36, 0.005)
check("1199/4096", 1199 / 4096, 0.29, 0.005)
check("2e^{-8}", 2 * math.exp(-8), 6.7e-4, 0.05e-4)
check("n/(2 log2 n), n=1e6", 1e6 / (2 * math.log2(1e6)), 25000, 100)
# new exercises
check_true("median window: 999.99975 -+ 1.1775 inside [998.8,1001.2]", 998.8 <= 999.99975 - math.sqrt(2 * math.log(2)) and 999.99975 + math.sqrt(2 * math.log(2)) <= 1001.2)
check_true("crude: 999-1.1775 >= 997.8", 999 - math.sqrt(2 * math.log(2)) >= 997.8)
check("sqrt(2 log 2)", math.sqrt(2 * math.log(2)), 1.18, 0.005)
check("100*0.99^99", 100 * 0.99 ** 99, 37.0, 0.05)
check("100*0.99*(0.99^99-0.98^99)", 100 * 0.99 * (0.99 ** 99 - 0.98 ** 99), 23.2, 0.05)

finish()
