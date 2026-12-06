"""Volume 11, Chapter 4 (The central limit theorem, sharpened): the Berry--Esseen constant 3.1 and its two parts, Esseen's lower
bound, the lattice lower bound, the inversion counts, Weldon's dice, the local-limit example, and Watson's integral."""
import itertools, math
import numpy as np
from scipy import integrate, special, stats
from common import check, check_true, finish

a = 4 / (3 * math.sqrt(math.pi)); b = 18 / (math.pi * math.sqrt(2 * math.pi))
check("Berry-Esseen first part 4/(3 sqrt pi)", a, 0.7523, 1e-4)
check("Berry-Esseen second part 18/(pi sqrt(2pi))", b, 2.2858, 1e-4)
check_true("sum < 3.1", a + b < 3.1)
check("int t^2 e^{-t^2/4} = 4 sqrt pi", integrate.quad(lambda t: t * t * math.exp(-t * t / 4), -np.inf, np.inf)[0], 4 * math.sqrt(math.pi), 1e-9)
check("Esseen lower bound (sqrt10+3)/(6 sqrt(2 pi))", (math.sqrt(10) + 3) / (6 * math.sqrt(2 * math.pi)), 0.4097, 1e-4)
check("lattice bound 1/(2 sqrt 2)", 1 / (2 * math.sqrt(2)), 0.35, 0.004)
check("1/sqrt(2 pi)", 1 / math.sqrt(2 * math.pi), 0.399, 0.0005)
# Lemma cfestimate checked on the coin and on an exponential-minus-one step, n = 10..200, |t| <= T
for name, phi, rho in [("coin", lambda s: np.cos(s), 1.0), ("Exp(1)-1", lambda s: np.exp(-1j * s) / (1 - 1j * s), 12 / math.e - 2)]:
    ok = True
    for n in [10, 20, 50, 200]:
        T = 4 * math.sqrt(n) / (3 * rho); t = np.linspace(-T, T, 4001)
        lhs = np.abs(phi(t / math.sqrt(n)) ** n - np.exp(-t ** 2 / 2)); rhs = rho * np.abs(t) ** 3 / (3 * math.sqrt(n)) * np.exp(-t ** 2 / 4)
        ok &= bool(np.all(lhs <= rhs + 1e-15))
    check_true(f"Lemma cfestimate for the {name} step", ok)
# Berry-Esseen bound against exact binomial distances (p=1/2 and 0.1, n <= 300): below 0.4748 rho/(sigma^3 sqrt n)
def kdist(n, p):
    k = np.arange(n + 1); pmf = stats.binom.pmf(k, n, p); cdf = np.cumsum(pmf)
    sd = math.sqrt(n * p * (1 - p)); x = (k - n * p) / sd
    return max(np.max(np.abs(cdf - stats.norm.cdf(x))), np.max(np.abs(cdf - pmf - stats.norm.cdf(x))))
ok = True
for p in [0.5, 0.1]:
    s = math.sqrt(p * (1 - p)); rho = p * (1 - p) * (p * p + (1 - p) ** 2)
    for n in range(1, 301):
        ok &= kdist(n, p) * math.sqrt(n) / (rho / s ** 3) <= 0.4748
check_true("binomial Kolmogorov distances below Shevtsova's constant (Figure)", ok)
check("p=1/2, n=300: sqrt n D_n", kdist(300, 0.5) * math.sqrt(300), 1 / math.sqrt(2 * math.pi), 0.01)
# inversions
def inv(pm): return sum(1 for i in range(len(pm)) for j in range(i + 1, len(pm)) if pm[i] > pm[j])
for n in range(1, 8):
    vals = [inv(pm) for pm in itertools.permutations(range(n))]
    check_true(f"inversions n={n}: mean n(n-1)/4, variance (2n^3+3n^2-5n)/72", abs(np.mean(vals) - n * (n - 1) / 4) < 1e-12 and abs(np.var(vals) - (2 * n ** 3 + 3 * n * n - 5 * n) / 72) < 1e-9)
check("10^6 keys: mean", 1e12 / 4, 2.5e11, 1e9)
check("10^6 keys: standard deviation", math.sqrt((2e18 + 3e12 - 5e6) / 72), 1.7e8, 0.05e8)
# Weldon's dice
obs = np.array([185, 1149, 3265, 5475, 6114, 5194, 3067, 1331, 403, 105, 14, 4, 0])
N = obs.sum(); check("Weldon: number of throws", N, 26306, 0)
pk = stats.binom.pmf(np.arange(13), 12, 1 / 3); exp = N * pk
check_true("Weldon: expected counts as printed", list(np.floor(exp + 0.5).astype(int)) == [203, 1216, 3345, 5576, 6273, 5018, 2927, 1255, 392, 87, 13, 1, 0])
check("Weldon: expected in cell 11", exp[11], 1.2, 0.05); check("Weldon: expected in cell 12", exp[12], 0.05, 0.005)
check("Weldon: one throw in cell 12 adds about 18", (1 - exp[12]) ** 2 / exp[12] - exp[12], 18, 0.5)
def merged(o, e): return np.append(o[:10], o[10:].sum()), np.append(e[:10], e[10:].sum())
o, e = merged(obs, exp); chi = np.sum((o - e) ** 2 / e)
check("Weldon: chi^2 over 11 cells", chi, 35.5, 0.05)
check("Weldon: p-value chi^2_10 (about 1e-4)", stats.chi2.sf(chi, 10), 1e-4, 0.3e-4)
phat = np.sum(np.arange(13) * obs) / (12 * N); check("Weldon: estimated p", phat, 0.3377, 1e-4)
o2, e2 = merged(obs, N * stats.binom.pmf(np.arange(13), 12, phat)); chi2 = np.sum((o2 - e2) ** 2 / e2)
check("Weldon: chi^2 with fitted p", chi2, 8.2, 0.05)
check("Pearson's odds 62499 to 1 correspond to P = 1.6e-5", 1 / 62500, 1.6e-5, 1e-12)
# local limit example
vals, pr = np.array([0, 1, 3]), np.array([0.5, 0.25, 0.25])
mu = vals @ pr; var = (vals ** 2) @ pr - mu ** 2
check("LLT example mean", mu, 1.0, 1e-15); check("LLT example variance", var, 1.5, 1e-15)
# Watson's integral and Polya's constant
from scipy.special import ellipk
# W = (sqrt6/(32 pi^3)) Gamma(1/24)Gamma(5/24)Gamma(7/24)Gamma(11/24)
G = special.gamma
W = math.sqrt(6) / (32 * math.pi ** 3) * G(1 / 24) * G(5 / 24) * G(7 / 24) * G(11 / 24)
check("Watson's integral", W, 1.5163, 1e-4)
check("return probability F = 1 - 1/W", 1 - 1 / W, 0.3405, 1e-4)
# numerical check of the triple integral: integrate over t1 analytically: int_{-pi}^{pi} dt/(a - cos t) = 2 pi/sqrt(a^2-1)
def inner(t2, t3):
    a = 3 - math.cos(t2) - math.cos(t3)
    return 3 * 2 * math.pi / math.sqrt(a * a - 1) if a > 1 else 0.0
num = integrate.dblquad(lambda t3, t2: inner(t2, t3), 0, math.pi, 0, math.pi, epsabs=1e-7)[0] * 4 / (2 * math.pi) ** 3
check("triple integral numerically", num, W, 2e-3)
# ---- numbers added in the Volume 1 style rewrite ----
from math import comb
Phi = stats.norm.cdf; pdf = stats.norm.pdf
check("ten coins P(H<=5)", 638 / 1024, 0.623, 5e-4)
check("ten coins P(H=5)", 252 / 1024, 0.246, 5e-4)
def coin_D(n):
    k = np.arange(n + 1); pmf = stats.binom.pmf(k, n, 0.5); cdf = np.cumsum(pmf); x = (2 * k - n) / math.sqrt(n)
    return max(np.max(np.abs(cdf - Phi(x))), np.max(np.abs(cdf - pmf - Phi(x))))
for n, v, r in [(2, 0.25, 0.354), (4, 0.1875, 0.375), (10, 0.123, 0.389), (100, 0.0398, 0.398), (1000, 0.0126, 0.399)]:
    check(f"coin D_{n}", coin_D(n), v, 6e-4 if n < 100 else 6e-5)
    check(f"coin sqrt(n) D_{n}", math.sqrt(n) * coin_D(n), r, 6e-4)
check("LLT guess for five heads phi(0)/sqrt(2.5)", pdf(0) / math.sqrt(2.5), 0.252, 5e-4)
check("Gaussian summand L(1) = E[Z^2; |Z|>1]", 2 * (pdf(1) + 1 - Phi(1)), 0.80, 0.005)
check("loud summand sqrt3/2", math.sqrt(3) / 2, 0.866, 5e-4)
check("t = 2pi/sqrt3", 2 * math.pi / math.sqrt(3), 3.63, 5e-3)
check("cf of loud limit at 2pi/sqrt3", math.cos(math.pi) * math.exp(-(2 * math.pi / math.sqrt(3)) ** 2 / 8), -0.193, 5e-4)
check("-e^{-pi^2/6}", -math.exp(-math.pi ** 2 / 6), -0.193, 5e-4)
# inversions n=10
cnt = np.zeros(46); cnt[0] = 1
for k in range(1, 11):
    new = np.zeros(46)
    for j in range(k): new[j:] += cnt[:46 - j]
    cnt = new
pr = cnt / math.factorial(10)
check("inversions n=10: P(22)", pr[22], 0.0691, 5e-5); check("inversions n=10: P(23)", pr[23], 0.0691, 5e-5)
check("inversions n=10: variance 2250/72", (2 * 1000 + 300 - 50) / 72, 31.25, 1e-12)
check("inversions n=10: normal density at 22", pdf((22 - 22.5) / math.sqrt(31.25)) / math.sqrt(31.25), 0.0711, 5e-5)
check("Berry-Esseen for 10 coins 3.1/sqrt10", 3.1 / math.sqrt(10), 0.98, 5e-3)
check("Shevtsova for 100 coins", 0.4748 / 10, 0.0475, 1e-4)
check("1 - Phi(10)", stats.norm.sf(10), 7.6e-24, 0.05e-24)
# three cells and chi^2 example
check("chi^2 = 1.6+0.4+0.1", 16 / 10 + 4 / 10 + 4 / 40, 2.1, 1e-12)
check("P(chi2_2 > 2.1)", stats.chi2.sf(2.1, 2), 0.35, 5e-3)
check("even die variance for ten rolls", 10 * 4 * 35 / 12, 350 / 3, 1e-12)
# three dice
tot = [sum(a) for a in itertools.product(range(1, 7), repeat=3)]
check("three dice P(S=10)", tot.count(10) / 216, 0.125, 1e-12)
sd3 = math.sqrt(8.75); check("three dice sigma", sd3, 2.958, 5e-4)
check("three dice guess at 10", pdf(0.5 / sd3) / sd3, 0.133, 5e-4)
check("three dice phi(-0.5/sigma)", pdf(0.5 / sd3), 0.3933, 5e-4)
check("three dice guess at 3", pdf(7.5 / sd3) / sd3, 0.0054, 5e-5)
check("phi(0)=0.399 and n=4 mass 3/8", comb(4, 2) / 16, 0.375, 1e-12)
# return probabilities
def u3(m):
    n = 2 * m; s_ = 0
    for i in range(m + 1):
        for j in range(m + 1 - i):
            k = m - i - j
            s_ += math.factorial(n) // (math.factorial(i) ** 2 * math.factorial(j) ** 2 * math.factorial(k) ** 2)
    return s_ / 6 ** n
u1 = lambda m: comb(2 * m, m) / 4 ** m
check("u_2 d=3", u3(1), 0.167, 5e-4); check("u_10 d=1", u1(5), 0.246, 5e-4)
check("u_10 d=2", u1(5) ** 2, 0.0606, 5e-5); check("u_10 d=3", u3(5), 0.0194, 5e-5)
for r, v in [(0.9, 2.294), (0.99, 7.089)]:
    series = sum(r ** (2 * m) * u1(m) for m in range(4000))
    integral = integrate.quad(lambda t: 1 / (1 - r * math.cos(t)), -math.pi, math.pi, limit=200)[0] / (2 * math.pi)
    check(f"Green function on the line, r={r} (series)", series, v, 5e-4)
    check(f"Green function on the line, r={r} (integral)", integral, v, 5e-4)
# workshop: continuity correction
check("ten coins P(H<=3)", stats.binom.cdf(3, 10, 0.5), 0.172, 5e-4)
check("ten coins Phi((3-5)/sigma)", Phi(-2 / math.sqrt(2.5)), 0.103, 5e-4)
check("ten coins P(H<=4)", stats.binom.cdf(4, 10, 0.5), 0.377, 5e-4)
check("corrected k=5", Phi(0.5 / math.sqrt(2.5)), 0.624, 5e-4)
check("0.5/sigma", 0.5 / math.sqrt(2.5), 0.316, 5e-4)
check("corrected k=3", Phi(-1.5 / math.sqrt(2.5)), 0.171, 5e-4)
check("100 coins P(H<=50)", stats.binom.cdf(50, 100, 0.5), 0.53979, 5e-6)
check("100 coins corrected Phi(0.1)", Phi(0.1), 0.53983, 5e-6)
for n, v in [(10, 0.0027), (100, 0.00027), (1000, 0.000027)]:
    k = np.arange(n + 1)
    check(f"max corrected error, {n} coins", np.max(np.abs(stats.binom.cdf(k, n, 0.5) - Phi((k + 0.5 - n / 2) / (math.sqrt(n) / 2)))), v, v * 0.03)
dist = {0: 1}
for _ in range(10):
    nd = {}
    for s_, c_ in dist.items():
        for f in (2, 4, 6, 8, 10, 12): nd[s_ + f] = nd.get(s_ + f, 0) + c_
    dist = nd
ex60 = sum(c_ for s_, c_ in dist.items() if s_ <= 60) / 6 ** 10; sdd = math.sqrt(350 / 3)
check("even die P(S<=60)", ex60, 0.2050, 5e-5)
check("even die plain", Phi(-10 / sdd), 0.177, 5e-4)
check("even die half-unit", Phi(-9.5 / sdd), 0.190, 5e-4)
check("even die sigma", sdd, 10.80, 5e-3)
check("even die half-span", Phi(-9 / sdd), 0.202, 5e-4)
check("Cauchy P(|C|>1)", 2 * stats.cauchy.sf(1), 0.5, 1e-12)
# new exercises
check("two cells chi^2", 25 / (60 * (1 / 6) * (5 / 6)), 3.0, 1e-12)
check("P(chi2_1 >= 3)", stats.chi2.sf(3, 1), 0.083, 5e-4)
check("1/(5 pi)", 1 / (5 * math.pi), 0.0637, 5e-5)
check("two dice sigma", math.sqrt(35 / 6), 2.415, 5e-4)
check("two dice guess", pdf(0) / math.sqrt(35 / 6), 0.1652, 5e-5)
check_true("spans 3, 1, 6", [math.gcd(3, 6), math.gcd(math.gcd(2, 5), 3), math.gcd(6, 12)] == [3, 1, 6])
finish()
