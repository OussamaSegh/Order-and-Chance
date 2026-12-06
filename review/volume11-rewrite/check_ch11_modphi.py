"""Chapter 11 (mod-phi): check every printed number."""
import math
from mpmath import mp, mpf, euler, gamma as G, harmonic, log, zeta, sqrt, pi, stirling1
from sympy import primerange
from common import check, check_true, finish
mp.dps = 25

check("loglog 1e100", math.log(math.log(1e100)), 5.4, 0.05)
check("H_1e6", float(harmonic(10 ** 6)), 14.4, 0.05)
check("e^-gamma/Gamma(2)", float(mp.exp(-euler) / G(2)), 0.56, 0.005)
check("e^{gamma/2}/Gamma(1/2)", float(mp.exp(euler / 2) / G(0.5)), 0.75, 0.005)
check("loglog 1e8", math.log(math.log(1e8)), 2.9, 0.05)
ps = list(primerange(2, 30))
check_true("2*3*...*23 > 1e8 >= 2*...*19", math.prod(ps[:9]) > 1e8 >= math.prod(ps[:8]))
# k! <= e sqrt k (k/e)^k
check_true("k! <= e sqrt(k) (k/e)^k, k=1..200", all(math.lgamma(k + 1) <= 1 + 0.5 * math.log(k) + k * math.log(k) - k + 1e-12 for k in range(1, 201)))
# local-theorem constants: 2 eps int e^{-2k th^2/pi^2} = 2 eps sqrt(pi^3/(2k))
k = 7
check("Gaussian integral", float(mp.quad(lambda t: mp.exp(-2 * k * t * t / pi ** 2), [-mp.inf, mp.inf])), float(sqrt(pi ** 3 / (2 * k))), 1e-15)
check("e sqrt(k)/(2pi) * 2 sqrt(pi^3/2k)", float(mp.e * sqrt(k) / (2 * pi) * 2 * sqrt(pi ** 3 / (2 * k))), float(mp.e * sqrt(pi / 2)), 1e-15)
check_true("1-cos t >= 2t^2/pi^2 on [-pi,pi]", all(1 - math.cos(t) >= 2 * t * t / math.pi ** 2 - 1e-15 for t in [i * math.pi / 1000 for i in range(-1000, 1001)]))
# log cos u expansion, log(sin v / v)
u = mpf("0.01")
check("log cos u = -u^2/2 - u^4/12", float((log(mp.cos(u)) + u * u / 2) / (-u ** 4 / 12)), 1, 1e-3)
check("log sin v/v = -v^2/6 - v^4/180", float((log(mp.sin(u) / u) + u * u / 6) / (-u ** 4 / 180)), 1, 1e-3)
check("pi^2/120 = zeta(2)/20", float(zeta(2) / 20), float(pi ** 2 / 120), 1e-15)
check("pi^2/72 = zeta(2)/12", float(zeta(2) / 12), float(pi ** 2 / 72), 1e-15)
check("kappa4 sign", 1 - 3, -2, 0)
check("kappa4 uniform", 9 / 5 - 3, -6 / 5, 1e-15)
# Weierstrass product = e^{-gamma w}/Gamma(w+1)
w = mpf("0.7")
prod = mp.nprod(lambda j: (1 + w / j) * mp.exp(-w / j), [1, mp.inf])
check("Weierstrass product", float(prod), float(mp.exp(-euler * w) / G(w + 1)), 1e-8)
# cycles generating function and Stirling asymptotic sanity: P(K_n=k)=|s(n,k)|/n!
n = 12
check_true("sum |s(n,k)| = n!", sum(abs(int(stirling1(n, k))) for k in range(n + 1)) == math.factorial(n))
# ---- numbers added in the Volume 1 style rewrite ----
import numpy as np
from scipy.stats import norm
def cycle_law(n, K=90):
    c = np.zeros(K + 1); c[0] = 1.0
    for j in range(1, n + 1):
        p = 1.0 / j
        c[1:] = c[1:] * (1 - p) + c[:-1] * p; c[0] *= (1 - p)
    return c
# opening: three cards, and n = 10^6
check_true("K_3 law 1/3,1/2,1/6", [abs(int(stirling1(3, k))) for k in (1, 2, 3)] == [2, 3, 1])
n = 10 ** 6
H = float(harmonic(n)); V = sum(1 / j - 1 / j ** 2 for j in range(1, n + 1))
check("H_1e6 = 14.39", H, 14.39, 0.005)
check("variance 12.75", V, 12.75, 0.005)
c6 = cycle_law(n)
pois = lambda lam, k: math.exp(-lam + k * math.log(lam) - math.lgamma(k + 1))
check("P(K=29) = 1.31e-4", c6[29], 1.31e-4, 0.005e-4)
check("bell curve at 29 = 2.6e-5", norm.pdf(29, H, math.sqrt(V)), 2.6e-5, 0.05e-5)
check("Poisson at 29 = 2.45e-4", pois(H, 29), 2.45e-4, 0.005e-4)
check("exact/Poisson at 29 = 0.535", c6[29] / pois(H, 29), 0.535, 0.0005)
psi = lambda x: float(mp.exp(-euler * (x - 1)) / G(x))
check("residue at 29/H = 0.553", psi(29 / H), 0.553, 0.0005)
check("bell five times too small", c6[29] / norm.pdf(29, H, math.sqrt(V)), 5, 0.1)
# k = 1: P(K=1)=1/n against Poisson
check("H e^-H = 8.08e-6", H * math.exp(-H), 8.08e-6, 0.005e-6)
check("e^H/(nH) = 0.1237", math.exp(H) / (n * H), 0.1237, 0.00005)
check("x = 1/H = 0.0695", 1 / H, 0.0695, 0.00005)
check("psi(1/H) = 0.1233", psi(1 / H), 0.1233, 0.00005)
# fig:cyclesratio caption: deviation near x=1
c3 = cycle_law(1000, 40); H3 = float(harmonic(1000))
check("n=1000 deviation near x=1 ~13%", max(c3[k] / pois(H3, k) / psi(k / H3) for k in (7, 8)) - 1, 0.13, 0.01)
check("n=1e6 deviation near x=1 ~6%", max(c6[k] / pois(H, k) / psi(k / H) for k in (14, 15)) - 1, 0.06, 0.01)
check("H_1000 = 7.49", H3, 7.49, 0.005)
# harmonic walks
def ratio(f, n):
    return math.prod(f(1 / math.sqrt(k)) * math.exp(1 / (2 * k)) for k in range(1, n + 1))
sincf = lambda u: math.sin(math.sqrt(3) * u) / (math.sqrt(3) * u)
for n_, a, b in [(10, 0.8466, 0.9122), (100, 0.8406, 0.9082), (1000, 0.8399, 0.9078)]:
    check(f"sign walk ratio n={n_}", ratio(math.cos, n_), a, 0.00005)
    check(f"uniform walk ratio n={n_}", ratio(sincf, n_), b, 0.00005)
psi24 = math.prod(math.cos(2.4 / math.sqrt(k)) * math.exp(2.4 ** 2 / (2 * k)) for k in range(1, 400001))
check("sign residue at 2.4 = 1.18", psi24, 1.18, 0.006)
# 2^{K_n}
for n_, v in [(3, 0.6395), (10, 0.5880), (100, 0.5643), (1000, 0.5617)]:
    check(f"(n+1)e^-H_n, n={n_}", (n_ + 1) * math.exp(-float(harmonic(n_))), v, 0.00005)
check("e^-gamma = 0.5615", float(mp.exp(-euler)), 0.5615, 0.00005)
check("2/e = 0.736", 2 / math.e, 0.736, 0.0005)
# Dirichlet at s=2
check("6/pi^2 = 0.608", float(6 / pi ** 2), 0.608, 0.0005)
check("P(2|N_2)=1/4", float(mp.nsum(lambda m: 6 / (pi ** 2 * (2 * m) ** 2), [1, mp.inf])), 0.25, 1e-12)
# workshop
for n_, v in [(10, 0.66), (100, 0.5151), (1000, 0.5015)]:
    check(f"(n+1)(n+2)/(2n^2), n={n_}", (n_ + 1) * (n_ + 2) / (2 * n_ ** 2), v, 0.00005)
check_true("E[m^K_n] = binom(n+m-1,m-1)", all(sum(abs(int(stirling1(n_, k))) * m ** k for k in range(n_ + 1)) == math.factorial(n_) * math.comb(n_ + m - 1, m - 1) for n_ in range(1, 9) for m in range(1, 6)))
pk = lambda k: mp.nsum(lambda m: mp.mpf(2) ** (-(m + 1)) * abs(stirling1(int(m), k)) / mp.factorial(m), [k, 150])
check("random deck P(K=1)", float(pk(1)), float(log(2) / 2), 1e-12)
check("random deck P(K=2) = (log 2)^2/4 = 0.1201", float(pk(2)), float(log(2) ** 2 / 4), 1e-12)
check("(log 2)^2/4 = 0.1201", float(log(2) ** 2 / 4), 0.1201, 0.00005)
# exercises
for n_, v in [(10, 0.55718), (100, 0.56348), (1000, 0.56412)]:
    check(f"sqrt(n) binom(2n,n)/4^n, n={n_}", float(mp.binomial(2 * n_, n_) / 4 ** n_ * sqrt(n_)), v, 0.000005)
check("1/sqrt(pi) = 0.56419", float(1 / sqrt(pi)), 0.56419, 0.000005)
Psi2 = float(mp.exp(sum(mp.log(1 + mpf(1) / p) - mpf(1) / p for p in primerange(2, 2 * 10 ** 6))))
check("Psi(2) = 0.834", Psi2, 0.834, 0.0005)
s_ = mpf("1.05")
check("e^-lambda zeta(s)/zeta(2s) at 1.05 = 0.849", float(zeta(s_) / zeta(2 * s_) * mp.exp(-mp.primezeta(s_))), 0.849, 0.0005)
check("ex v11 bernoulli residue: -sum 1/(j+1)^2 = 1-pi^2/6", -float(mp.nsum(lambda j: 1 / (j + 1) ** 2, [1, mp.inf])), float(1 - pi ** 2 / 6), 1e-12)
# ex v11 shifted binomial: X ~ Bin(n^2, 1/n), ratio P(X=2n)/P(Poisson(n)=2n)
from scipy.stats import binom, poisson
for n_, v in ((10, 0.628), (100, 0.609)):
    check(f"binomial/Poisson at 2n, n={n_}", binom.pmf(2 * n_, n_ * n_, 1 / n_) / poisson.pmf(2 * n_, n_), v, 0.0005)
check("limit e^-1/2", math.exp(-0.5), 0.607, 0.0005)
# K_4 law from z(z+1)(z+2)(z+3)/24
from fractions import Fraction as Fr
c4 = [6, 11, 6, 1]
check_true("K_4 law 1/4, 11/24, 1/4, 1/24", [Fr(c, 24) for c in c4] == [Fr(1, 4), Fr(11, 24), Fr(1, 4), Fr(1, 24)])
check_true("E K_4 = 25/12", sum(Fr(c * (k + 1), 24) for k, c in enumerate(c4)) == Fr(25, 12))
# uniform on 1..12: divisibility by 5 and 7
cov = Fr(sum(1 for k in range(1, 13) if k % 35 == 0), 12) - Fr(2, 12) * Fr(1, 12)
check_true("covariance of 5|K, 7|K on 1..12 is -1/72", cov == Fr(-1, 72))
cov23 = Fr(sum(1 for k in range(1, 13) if k % 6 == 0), 12) - Fr(6, 12) * Fr(4, 12)
check_true("2|K, 3|K independent on 1..12", cov23 == 0)

finish()
