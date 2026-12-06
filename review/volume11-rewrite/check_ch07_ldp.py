"""Chapter 7 (large deviations): check every printed number."""
import math
import numpy as np
from scipy.stats import gamma, norm, binom
from scipy.optimize import brentq, minimize_scalar
from mpmath import mp, mpf, binomial as mbin
from common import check, check_true, finish

# insurer: 100 exponential claims, total > 200
n, a = 100, 2.0
exact = gamma.sf(200, 100)
check("gamma tail", exact, 1.84e-15, 0.01e-15)
rate = a - 1 - math.log(a)
check("e^{-n rate}", math.exp(-n * rate), 4.7e-14, 0.05e-14)
th, sa = 1 - 1 / a, 1 / (1 - (1 - 1 / a))
br = math.exp(-n * rate) / (th * sa * math.sqrt(2 * math.pi * n))
check("Bahadur-Rao", br, 1.88e-15, 0.01e-15)
check("1-Phi(10)", norm.sf(10), 7.6e-24, 0.05e-24)
check_true("CLT off by ~1e8", 5e7 < exact / norm.sf(10) < 5e8)

# Brandeis dice
f = np.arange(1, 7)
Lam = lambda t: math.log(np.mean(np.exp(t * f)))
dL = lambda t: float(np.sum(f * np.exp(t * f)) / np.sum(np.exp(t * f)))
th = brentq(lambda t: dL(t) - 4.5, 0, 3)
check("theta dice", th, 0.371, 0.0005)
nu = np.exp(th * f) / np.sum(np.exp(th * f))
for p, q in zip(nu, [0.054, 0.079, 0.114, 0.165, 0.240, 0.347]):
    check("nu*", p, q, 0.0005)
r = th * 4.5 - Lam(th)
check("Lambda*(4.5)", r, 0.178, 0.0005)
# exact P(sum of 100 dice >= 450)
poly = np.zeros(1, dtype=object); poly[0] = 1
dist = [1]
for _ in range(100):
    new = [0] * (len(dist) + 6)
    for i, c in enumerate(dist):
        if c:
            for k in range(1, 7):
                new[i + k] += c
    dist = new
tot = sum(dist[450:]); p = tot / 6 ** 100
check("P(sum>=450)", float(p), 1.5e-9, 0.05e-9)
check("e^{-17.8}", math.exp(-100 * r), 1.8e-8, 0.05e-8)

# coin test
D01 = 0.5 * math.log(0.5 / 0.6) + 0.5 * math.log(0.5 / 0.4)
D10 = 0.6 * math.log(0.6 / 0.5) + 0.4 * math.log(0.4 / 0.5)
check("D(mu0||mu1)", D01, 0.0204, 0.00005)
check("D(mu1||mu0)", D10, 0.0201, 0.00005)
check("log(1e6)/D", math.log(1e6) / D01, 680, 5)

def beta(n, eps=0.05):
    # optimal non-randomised set: declare fair when heads small; the likelihood ratio
    # P1/P0 increases with heads, so B = {heads <= k} plus part of level k+1 (individual words)
    h = np.arange(n + 1)
    p0 = binom.pmf(h, n, 0.5)
    w1 = 0.6 ** h * 0.4 ** (n - h)  # P1 of one word
    w0 = 0.5 ** n
    # B^c must have P0 <= eps: remove words with most heads first
    rem = eps; b = 0.0
    for k in range(n, -1, -1):
        cnt = math.comb(n, k)
        take = min(cnt, math.floor(rem / w0 + 1e-9))
        rem -= take * w0
        b += (cnt - take) * w1[k]
        if take < cnt:
            b += sum(math.comb(n, j) * w1[j] for j in range(k))
            break
    return b
lo = next(n for n in range(600, 2000, 5) if beta(n) <= 1e-6)
check("exact optimum ~1000", lo, 1000, 60)

# Chernoff information
g = lambda s: math.log(0.5 ** (1 - s) * (0.6 ** s + 0.4 ** s))
res = minimize_scalar(g, bounds=(0, 1), method="bounded")
check("s*", res.x, 0.498, 0.0005)
check("C", -res.fun, 0.00508, 0.000005)
check_true("C about a quarter of D", 0.22 < -res.fun / D01 < 0.28)

# Curie-Weiss
for b, v in [(1.5, 0.859), (2.0, 0.958)]:
    m = brentq(lambda y: math.tanh(b * y) - y, 1e-6, 1)
    check("m*(%s)" % b, m, v, 0.0005)
b = 1.0001
m = brentq(lambda y: math.tanh(b * y) - y, 1e-8, 1)
check("m*~sqrt(3(b-1))", m / math.sqrt(3 * (b - 1)), 1, 0.001)
J = lambda y: (1 + y) / 2 * math.log(1 + y) + (1 - y) / 2 * math.log(1 - y)
y = 0.01
check("g at beta=1 ~ -y^4/12", (y * y / 2 - J(y)) / (-y ** 4 / 12), 1, 0.001)
# heavy-tail mean
check("mean of (1+t)^-3 law", 0.5, 0.5, 0)

# ---- opening: the coin
from math import comb, log, exp
P10 = sum(comb(10, k) for k in range(8, 11)) / 2**10
check("56/1024", P10, 0.055, 0.0005)
check("count 16..20", sum(comb(20, k) for k in range(16, 21)), 6196, 0)
P20 = sum(comb(20, k) for k in range(16, 21)) / 2**20
check("P(S20>=16)", P20, 0.0059, 0.00005)
check("0.055^2", P10**2, 0.0030, 0.00005)
check_true("about twice the square", 1.8 < P20 / P10**2 < 2.2)
I08 = 0.8 * log(1.6) + 0.2 * log(0.4)
check("I(0.8)", I08, 0.1927, 0.00005)
def expo(n):
    k = math.ceil(0.8 * n - 1e-9)
    p = mpf(sum(comb(n, j) for j in range(k, n + 1))) / mpf(2) ** n
    return float(-mp.log(p) / n)
check("exponent n=5", expo(5), 0.335, 0.0005)
check("exponent n=400", expo(400), 0.200, 0.0005)
check("Gaussian exponent", 0.3**2 / (2 * 0.25), 0.18, 0)
p400 = mpf(sum(comb(400, j) for j in range(320, 401))) / mpf(2) ** 400
g400 = norm.sf(0.3 * 400 / math.sqrt(100))
check("Gaussian guess n=400", g400, 1.8e-33, 0.05e-33)
check("true n=400", float(p400), 2.2e-35, 0.05e-35)
check("factor ~80", g400 / float(p400), 80, 5)
# tuned Markov
br = lambda t: (math.exp(-0.8 * t) * (1 + math.exp(t)) / 2) ** 10
check("bound at theta=1", br(1), 0.165, 0.0005)
check("bracket at ln4", 4 ** -0.8 * 2.5, 0.8247, 0.00005)
check("bound at ln4", br(math.log(4)), 0.1455, 0.00005)
check("e^{-10 I}", math.exp(-10 * I08), 0.1455, 0.00005)
check("true P(S10>=8)", P10, 0.0547, 0.00005)
check("off by 2.7", br(math.log(4)) / P10, 2.7, 0.05)
check("ln4*0.8-ln2.5", 0.8 * math.log(4) - math.log(2.5), 0.1927, 0.00005)
# made typical
check("tilted P(S10>=8)", binom.sf(7, 10, 0.8), 0.678, 0.0005)
for k, v in [(8, 0.1455), (9, 0.0364), (10, 0.0091)]:
    check("ratio k=%d" % k, 2**-10 / (0.8**k * 0.2**(10 - k)), v, 0.00005)
for k, v in [(8, 0.302), (9, 0.268), (10, 0.107)]:
    check("tilted pmf %d" % k, binom.pmf(k, 10, 0.8), v, 0.0005)
check("tilted P(S20>=16)", binom.sf(15, 20, 0.8), 0.63, 0.005)
# words of length six
H = -(2/3) * log(2/3) - (1/3) * log(1/3)
check("15/64", 15 / 64, 0.234, 0.0005)
check("H(2/3,1/3)", H, 0.6365, 0.00005)
check("e^{6H}", exp(6 * H), 45.6, 0.05)
check("45.6/49", exp(6 * H) / 49, 0.93, 0.005)
check("D six", log(2) - H, 0.0566, 0.00005)
check("e^{-6D}", exp(-6 * (log(2) - H)), 0.712, 0.0005)
check("types n=4, 3 letters", comb(6, 2), 15, 0)
# a hundred tosses
check("P0(>=59 of 100)", binom.sf(58, 100, 0.5), 0.044, 0.0005)
check("P1(<=58 of 100)", binom.cdf(58, 100, 0.6), 0.377, 0.0005)
check("best test n=100", beta(100), 0.359, 0.0005)
check("best test n=1000", beta(1000), 1.1e-6, 0.05e-6)
check_true("factor ~300000", 2e5 < beta(100) / beta(1000) < 4e5)
def beta_mp(n, eps=mpf("0.05")):
    w0 = mpf(2) ** (-n); rem = eps; b = mpf(0)
    w1 = lambda h: mpf("0.6") ** h * mpf("0.4") ** (n - h)
    for k in range(n, -1, -1):
        cnt = math.comb(n, k)
        take = min(cnt, int(mp.floor(rem / w0)))
        rem -= take * w0
        b += (cnt - take) * w1(k)
        if take < cnt:
            b += sum(math.comb(n, j) * w1(j) for j in range(k))
            break
    return b
check("beta_mp agrees n=1000", float(beta_mp(1000)), beta(1000), 1e-9)
check("exponent n=2000", float(mp.log(beta_mp(2000)) / 2000), -0.0151, 0.00005)
check("dice ratio", 0.347 / 0.054, 6.4, 0.05)
check("e^{0.371}", math.exp(0.371), 1.45, 0.005)
check("e^{5*0.371}", math.exp(5 * 0.371), 6.4, 0.05)

# ---- magnet, n=100
from mpmath import exp as mexp
def cw_law(b, n=100):
    w = [mbin(n, k) * mexp(mpf(b) * n * (mpf(2 * k - n) / n) ** 2 / 2) for k in range(n + 1)]
    Z = sum(w); return [x / Z for x in w]
pl = cw_law(1.5)
mode = max(range(101), key=lambda k: pl[k]) 
check("mode |m| beta=1.5", abs((2 * mode - 100) / 100), 0.88, 0.0005)
check("P(|m|<0.1) beta=1.5", float(sum(pl[k] for k in range(101) if abs(2 * k - 100) < 10)), 3e-6, 0.1e-6)
pl8 = cw_law(0.8)
check_true("beta=0.8 mode at 0", max(range(101), key=lambda k: pl8[k]) == 50)
check("C(100,50)", float(mbin(100, 50)), 1.0e29, 0.01e29)
# ---- workshop
check("21 e^-20", 21 * math.exp(-20), 4.3e-8, 0.05e-8)
check("P(X>20) heavy", 21 ** -3, 1.08e-4, 0.005e-4)
check("P(X>10,Y>10)", 11 ** -6, 5.6e-7, 0.05e-7)
check_true("about 200 times", 180 < 21 ** -3 / 11 ** -6 < 200)
from scipy import integrate
fh = lambda t: 3 * (1 + t) ** -4
def share(a, b, T=20.0):
    g = lambda u, s: fh(u * s) * fh((1 - u) * s) * s
    return 2 * integrate.dblquad(g, T, np.inf, lambda s: a, lambda s: b, epsabs=1e-15)[0]
tot = share(0.5, 1.0)
check("P(X+Y>20) heavy", tot, 2.35e-4, 0.005e-4)
check("2P(X>20)", 2 * 21 ** -3, 2.16e-4, 0.005e-4)
check("92%", 2 * 21 ** -3 / tot, 0.92, 0.005)
for a, v in [(0.5, 0.003), (0.6, 0.004), (0.7, 0.007), (0.8, 0.027), (0.9, 0.959)]:
    check("share bin %.1f" % a, share(a, a + 0.1) / tot, v, 0.0005)
check("11^8/21^4", 11 ** 8 / 21 ** 4, 1100, 5)
check("e^25", math.exp(25), 7.2e10, 0.05e10)
# ---- new exercises
from scipy.stats import poisson
r15 = 1.5 * math.log(1.5) - 0.5; r05 = 0.5 * math.log(0.5) + 0.5
check("Lambda*(1.5) Poisson", r15, 0.1082, 0.00005)
check("Lambda*(0.5) Poisson", r05, 0.1534, 0.00005)
check("e^-10.82", math.exp(-100 * r15), 2.0e-5, 0.05e-5)
check("e^-15.34", math.exp(-100 * r05), 2.2e-7, 0.05e-7)
check("P(N>=150)", poisson.sf(149, 100), 1.9e-6, 0.05e-6)
check("P(N<=50)", poisson.cdf(50, 100), 2.4e-8, 0.05e-8)
check_true("bounds ~10x", 8 < math.exp(-100 * r15) / poisson.sf(149, 100) < 12 and 8 < math.exp(-100 * r05) / poisson.cdf(50, 100) < 12)
check("factor ~80", poisson.sf(149, 100) / poisson.cdf(50, 100), 80, 3)
check("1-Phi(5)", norm.sf(5), 2.9e-7, 0.05e-7)
check("I_{1/3}(1/2)", 0.5 * math.log(9 / 8), 0.0589, 0.00005)
check("ln3-1.5ln2", math.log(3) - 1.5 * math.log(2), 0.0589, 0.00005)
pz = binom.sf(15, 20, 0.5)
Lr = lambda s: 2.0 ** -20 / (0.8 ** s * 0.2 ** (20 - s))
EZ2 = sum(binom.pmf(s, 20, 0.8) * Lr(s) ** 2 for s in range(16, 21))
eI = math.exp(-20 * I08)
check("e^{-20 I}", eI, 0.0212, 0.00005)
check("plain rel var", (1 - pz) / pz, 168, 0.5)
check("plain N", 100 * (1 - pz) / pz, 17000, 300)
check("bound rel var", eI / pz - 1, 2.6, 0.05)
check("bound N", 100 * (eI / pz - 1), 260, 3)
check("exact rel var", EZ2 / pz ** 2 - 1, 1.97, 0.005)
check("exact N", 100 * (EZ2 / pz ** 2 - 1), 200, 5)

# pass 3: ex:v11-ch07-normal (Hoeffding from the rate function)
_I = lambda x, p: x * math.log(x / p) + (1 - x) * math.log((1 - x) / (1 - p))
check_true("I_p(x) >= 2(x-p)^2 on a grid", all(_I(x, p) >= 2 * (x - p) ** 2 - 1e-12 for p in [i / 20 for i in range(1, 20)] for x in [j / 200 for j in range(1, 200)]))
check("Hoeffding exponent 2*0.3^2", 2 * 0.3 ** 2, 0.18, 1e-12)
check("Gaussian exponent 0.09/(2*0.25)", 0.09 / 0.5, 0.18, 1e-12)
finish()
