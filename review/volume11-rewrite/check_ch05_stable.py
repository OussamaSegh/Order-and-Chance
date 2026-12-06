"""Volume 11, Chapter 5 (Infinitely divisible and stable laws): Schlomilch's integrals, the hitting-time law (density, tail,
Laplace transform, median, mode), the hitting-time theorem P(tau_n=k) = (n/k) P(S_k=n) by dynamic programming, the Cauchy
Levy measure, kappa_1, the Levy measures of T_1 and of the gamma law, and the inequality 1 - sin y/y >= c0 y^2/(1+y^2)."""
import math
import numpy as np
from scipy import integrate, stats
from common import check, check_true, finish

for p, q in [(1.0, 1.0), (0.3, 2.0), (2.5, 0.7)]:
    J12 = integrate.quad(lambda t: t ** -0.5 * math.exp(-p * t - q / t), 0, np.inf)[0]
    J32 = integrate.quad(lambda t: t ** -1.5 * math.exp(-p * t - q / t), 0, np.inf)[0]
    check(f"Schlomilch J_1/2 at p={p}, q={q}", J12, math.sqrt(math.pi / p) * math.exp(-2 * math.sqrt(p * q)), 1e-8)
    check(f"Schlomilch J_3/2 at p={p}, q={q}", J32, math.sqrt(math.pi / q) * math.exp(-2 * math.sqrt(p * q)), 1e-8)
dens = lambda t, a=1.0: a / math.sqrt(2 * math.pi) * t ** -1.5 * math.exp(-a * a / (2 * t))
check("T_1 density integrates to 1", integrate.quad(dens, 0, np.inf)[0], 1.0, 1e-8)
for lam in [0.1, 1.0, 3.0]:
    check(f"E exp(-lambda T_2) at lambda={lam}", integrate.quad(lambda t: math.exp(-lam * t) * dens(t, 2.0), 0, np.inf)[0], math.exp(-2 * math.sqrt(2 * lam)), 1e-8)
t = 1e6; check("P(T_1>t) ~ sqrt(2/(pi t)) at t=1e6 (ratio)", (2 * stats.norm.cdf(t ** -0.5) - 1) / math.sqrt(2 / (math.pi * t)), 1.0, 1e-6)
med = 1 / stats.norm.ppf(0.75) ** 2; check("median of T_1 = 1/Phi^{-1}(3/4)^2", med, 2.2, 0.005)
ts = np.linspace(0.05, 2, 200001); check("mode of the Levy density", ts[np.argmax([dens(x) for x in ts])], 1 / 3, 1e-4)
# hitting-time theorem for the coin walk, n=20
n, K = 20, 4000
P = np.zeros(2 * K + 3); P[K + 1] = 1.0  # position offset K+1
first = np.zeros(K + 1)
for k in range(1, K + 1):
    newP = np.zeros_like(P); newP[1:] += 0.5 * P[:-1]; newP[:-1] += 0.5 * P[1:]
    first[k] = newP[K + 1 + n]; newP[K + 1 + n] = 0.0; P = newP
ok = all(abs(first[k] - n / k * (math.comb(k, (k + n) // 2) / 2 ** k if (k + n) % 2 == 0 else 0)) < 1e-14 for k in range(1, 1200))
check_true("P(tau_20 = k) = (20/k) P(S_k = 20), k < 1200", ok)
# Cauchy Levy measure and kappa_1
from scipy.special import sici
A = 10.0  # int_A^oo (1-cos u)/u^2 = 1/A - cos(A)/A + (pi/2 - Si(A))
k1 = integrate.quad(lambda u: (1 - math.cos(u)) / u ** 2, 0, A, limit=200)[0] + 1 / A - math.cos(A) / A + (math.pi / 2 - sici(A)[0])
check("int (1-cos u)/u^2 over R = pi", 2 * k1, math.pi, 1e-10)
check("kappa_1 = pi/2", k1, math.pi / 2, 1e-10)
for lam in [0.5, 2.0]:
    check(f"Levy measure of T_1: int (1-e^-lx) dx/(sqrt(2pi) x^1.5) = sqrt(2l), l={lam}", integrate.quad(lambda x: (1 - math.exp(-lam * x)) / (math.sqrt(2 * math.pi) * x ** 1.5), 0, np.inf)[0], math.sqrt(2 * lam), 1e-7)
    check(f"gamma Levy measure: int (1-e^-lx) e^-x/x = log(1+l), l={lam}", integrate.quad(lambda x: (1 - math.exp(-lam * x)) * math.exp(-x) / x, 0, np.inf)[0], math.log(1 + lam), 1e-8)
ys = np.linspace(1e-3, 200, 200000)
ratio = (1 - np.sin(ys) / ys) / (ys ** 2 / (1 + ys ** 2))
check_true("1 - sin y/y >= c0 y^2/(1+y^2) with c0 > 0 (min ratio on (0,200])", ratio.min() > 0.1)
check_true("1 - sin y/y >= 1/2 for |y| >= 2", np.all(1 - np.sin(ys[ys >= 2]) / ys[ys >= 2] >= 0.5))
# Example ex:lkexamples (c): Gaussian part of theta = sigma^2/6
check("t^2 - (1/2) int_{-1}^1 (t+s)^2 ds = -1/3 (t=0.7)", 0.7 ** 2 - 0.5 * integrate.quad(lambda s: (0.7 + s) ** 2, -1, 1)[0], -1 / 3, 1e-12)

# --- numbers added in the Volume 1 style rewrite ---
from scipy.special import i0, gamma as G
from scipy.stats import binom, poisson
check("opening: P(|N(0,1/100)|>1)", 2 * stats.norm.sf(10), 1.524e-23, 1e-25)
check("opening: Cauchy P(|X|>1)", 1 - 2 / math.pi * math.atan(1), 0.5, 1e-15)
check("spiral: |phi(pi/3)| = e^{-pi^2/72}", math.exp(-math.pi ** 2 / 72), 0.872, 5e-4)
check("spiral: sqrt of it", math.exp(-math.pi ** 2 / 144), 0.934, 5e-4)
check("Poisson(3): P(N=0), P(N=1)", math.exp(-3) + 3 * math.exp(-3), 0.0498 + 0.1494, 2e-4)
check("+-1 jumps at rate 2: P(X=0) = e^-2 I0(2)", math.exp(-2) * sum(1 / math.factorial(m) ** 2 for m in range(30)), 0.3085, 5e-5)
check("same, via Bessel", math.exp(-2) * i0(2), 0.3085, 5e-5)
check("compensation: rate and mean at eps=1e-4", (1e4 - 1) + math.log(1e4), 9999 + 9.21, 0.005)
k = np.arange(0, 200)
check("TV(Bin(5,.4), Poi(2))", 0.5 * np.abs(binom.pmf(k, 5, 0.4) - poisson.pmf(k, 2)).sum(), 0.125, 5e-4)
check("TV(Bin(100,.02), Poi(2))", 0.5 * np.abs(binom.pmf(k, 100, 0.02) - poisson.pmf(k, 2)).sum(), 0.0046, 5e-5)
check("Bin(5,.4) at 0 and 2", binom.pmf(0, 5, .4) + binom.pmf(2, 5, .4), 0.0778 + 0.3456, 1e-4)
def medabs(a):
    from scipy import optimize
    F = lambda q: 2 / math.pi * integrate.quad(lambda t: math.sin(q * t) / t * math.exp(-t ** a), 0, 200, limit=2000)[0] - 0.5
    return optimize.brentq(F, 0.05, 10)
for a, val in [(0.5, 20.5), (1.0, 1.0), (1.5, 0.38), (2.0, 0.24)]:
    check(f"median |S_16/16| for alpha={a}", medabs(a) * 16 ** (1 / a - 1), val, 0.06)
check("Pareto: Cauchy(pi/2) P(|Y|<=1)", 2 / math.pi * math.atan(2 / math.pi), 0.361, 5e-4)
check("think: a_2=4 gives alpha=1/2, a_3=9", 3 ** (1 / (math.log(2) / math.log(4))), 9.0, 1e-12)
check("P(tau_1>5) = 5/16", 1 - 1 / 2 - 1 / 8 - 1 / 16, 5 / 16, 1e-15)
check("P(tau_1=5) = (1/5) P(S_5=1)", math.comb(5, 3) / 32 / 5, 2 / 32, 1e-15)
check_true("P(tau_1>2m) = P(S_2m=0) for m<200 (from the hitting-time formula)",
           all(abs(1 - sum(math.comb(2 * j + 1, j + 1) / (2 * j + 1) / 2 ** (2 * j + 1) for j in range(m)) - math.comb(2 * m, m) / 4 ** m) < 1e-12 for m in range(200)))
check("P(tau_1>100)", math.comb(100, 50) / 2 ** 100, 0.0796, 5e-5)
check("P(tau_1>1000)", math.comb(1000, 500) / 2 ** 1000, 0.0252, 5e-5)
check("P(tau_10 <= 220) ~ 1/2", sum(10 / kk * math.comb(kk, (kk + 10) // 2) / 2 ** kk for kk in range(10, 221, 2)), 0.501, 5e-4)
cub = lambda x: integrate.quad(lambda t: math.cos(t * x) * math.exp(-t ** 3), 0, 40, limit=400)[0] / math.pi
check("workshop: f(0) = Gamma(4/3)/pi", cub(0), 0.284, 5e-4)
check("workshop: f(4.55)", cub(4.55), -0.016, 5e-4)
check_true("workshop: f changes sign near 3.57 and 7.83", cub(3.55) > 0 > cub(3.59) and cub(7.81) < 0 < cub(7.85))
check_true("workshop: f negative again beyond 8.15 (caption does not claim the dip ends)", cub(8.4) < 0 and cub(12) < 0)
check("workshop: Laplace density cf at t=0.7", integrate.quad(lambda x: math.cos(0.7 * x) * math.exp(-x), 0, np.inf)[0], 1 / (1 + 0.49), 1e-10)
check("ex c5:bernoulli: L(pi) = log(1/2)", math.log(0.75 - 0.25), -0.693, 5e-4)
finish()
