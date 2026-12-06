"""Volume 12, Chapter 6 (SDEs): the Picard constant, the OU stationary law, Black--Scholes (formula, PDE, delta, vega, parity),
Bessel scale functions, McKean's drift identities for Dyson's Lyapunov function, the 2x2 gap, and the Euler--Maruyama
probabilities of Exercise ex:emgbm."""
import math, itertools
import numpy as np
from scipy import stats
from common import check, check_true, finish

# OU: variance sigma^2/(2 theta)(1-e^{-2 theta t}); figure: theta=1, sigma=1, stationary sd 1/sqrt2, 2 sd = 2/sqrt2
check("OU stationary 2 sd for dX=-X dt+dB", 2 * math.sqrt(0.5), 2 / math.sqrt(2), 1e-15)
# Black-Scholes
def C(t, s, K=1.0, r=0.03, sig=0.25, T=1.0):
    tau = T - t
    dp = (math.log(s / K) + (r + sig ** 2 / 2) * tau) / (sig * math.sqrt(tau)); dm = dp - sig * math.sqrt(tau)
    return s * stats.norm.cdf(dp) - K * math.exp(-r * tau) * stats.norm.cdf(dm)
t, s, r, sig = 0.3, 1.1, 0.03, 0.25
h = 1e-4
Ct = (C(t + h, s) - C(t - h, s)) / (2 * h); Cs = (C(t, s + h) - C(t, s - h)) / (2 * h); Css = (C(t, s + h) - 2 * C(t, s) + C(t, s - h)) / h ** 2
check("Black-Scholes PDE residual", Ct + r * s * Cs + sig ** 2 * s ** 2 / 2 * Css - r * C(t, s), 0.0, 1e-5)
tau = 0.7; dp = (math.log(s) + (r + sig ** 2 / 2) * tau) / (sig * math.sqrt(tau)); dm = dp - sig * math.sqrt(tau)
check("delta = Phi(d+)", Cs, stats.norm.cdf(dp), 1e-6)
check("s phi(d+) = K e^{-r tau} phi(d-)", s * stats.norm.pdf(dp), math.exp(-r * tau) * stats.norm.pdf(dm), 1e-12)
vega = (C(t, s, sig=sig + h) - C(t, s, sig=sig - h)) / (2 * h)
check("vega = s phi(d+) sqrt(tau)", vega, s * stats.norm.pdf(dp) * math.sqrt(tau), 1e-6)
Z = np.random.default_rng(6).normal(size=2_000_000)
mc = math.exp(-r * tau) * np.mean(np.maximum(s * np.exp(sig * math.sqrt(tau) * Z + (r - sig ** 2 / 2) * tau) - 1, 0))
check("C as a discounted risk-neutral expectation (MC)", mc, C(t, s), 2e-3)
# Bessel scale functions: L z^p = 0 for p = 1 - delta/2, L log z = (delta-2)/z
for delta in (0.5, 1, 3, 4.5):
    p = 1 - delta / 2; z = 1.7
    check(f"L s = 0, delta={delta}", delta * p * z ** (p - 1) + 2 * z * p * (p - 1) * z ** (p - 2), 0.0, 1e-12)
# McKean: sum b_i^2 = S, and drift of sum x_i^2 = n^2
rng = np.random.default_rng(7)
for n in (2, 3, 5, 8):
    x = np.sort(rng.normal(size=n) * 3)
    b = np.array([sum(1 / (x[i] - x[k]) for k in range(n) if k != i) for i in range(n)])
    S = sum(1 / (x[i] - x[k]) ** 2 for i in range(n) for k in range(n) if i != k)
    check(f"sum b_i^2 = S (n={n})", float(np.sum(b ** 2)), S, 1e-9 * S)
    check(f"n + 2 sum x_i b_i = n^2 (n={n})", n + 2 * float(np.sum(x * b)), n * n, 1e-9)
# 2x2: gap of a traceless Hermitian matrix is 2 sqrt(a^2+|c|^2)
a, c = 0.3, 0.4 - 0.2j
ev = np.linalg.eigvalsh(np.array([[a, c], [np.conj(c), -a]]))
check("2x2 gap", ev[1] - ev[0], 2 * math.sqrt(a * a + abs(c) ** 2), 1e-12)
# Exercise ex:emgbm probabilities
check_true(f"P(B_1 >= 1/2 - log 2) = {stats.norm.sf(0.5 - math.log(2)):.4f} > 0.57", stats.norm.sf(0.5 - math.log(2)) > 0.57)
q = 2 * (stats.norm.cdf(2 / math.sqrt(0.5)) - stats.norm.cdf(0.5 / math.sqrt(0.5)))
check_true(f"P(|N(0,1/2)| in [1/2,2]) = {q:.4f} > 0.47", q > 0.47)
check_true("0.57 + 0.47 + 0.99 - 2 >= 0.03", 0.57 + 0.47 + 0.99 - 2 >= 0.03 - 1e-12)
check("E (dB)^6 = 15 h^3", 15.0, float(np.prod([5, 3, 1])), 0)
# Euler-Maruyama error order for GBM (simulated): E|X_1 - X^h_1|^2 / h roughly constant
errs = []
for hh in (1 / 64, 1 / 256):
    m = int(1 / hh); dB = rng.normal(scale=math.sqrt(hh), size=(20000, m))
    errs.append(np.mean((np.exp(dB.sum(1) - 0.5) - np.prod(1 + dB, axis=1)) ** 2) / hh)
check_true(f"E|X_1-X^h_1|^2/h stable across h ({errs[0]:.3f}, {errs[1]:.3f})", 0.6 < errs[0] / errs[1] < 1.6)
# Langevin 1908 to Ornstein-Uhlenbeck 1930; Black died 1995, Nobel 1997
check("Langevin's paper three years after Einstein's", 1908 - 1905, 3, 0)
# ---- rewrite (Volume 1 style): numbers printed in the new examples, workshop, figures and exercises
import sympy as sp
e = math.e
# opening coin walk: X_{k+1} = (3/4) X_k + xi/2 from 2 with H,T,T,H
x = 2.0; xs = []
for xi in (1, -1, -1, 1):
    x = 0.75 * x + 0.5 * xi; xs.append(x)
check("coin walk X_4", xs[-1], 0.6875, 1e-12)
check("coin walk mean E X_4 = 2 (3/4)^4", 2 * 0.75 ** 4, 0.633, 5e-4)
# Picard: E(X_t - X^n_t)^2 = sum_{k>n} t^k/k!, by simulation at t=1, n=2
rngp = np.random.default_rng(11); Bp = rngp.normal(size=2_000_000)
X2 = 1 + Bp + 0.5 * (Bp ** 2 - 1)
check("Picard MSE n=2 at t=1 (MC)", float(np.mean((np.exp(Bp - 0.5) - X2) ** 2)), e - 2.5, 5e-3)
check("Picard error n=5 at t=1", e - sum(1 / math.factorial(k) for k in range(6)), 0.0016, 5e-5)
check("Picard error n=6 at t=1", e - sum(1 / math.factorial(k) for k in range(7)), 0.00023, 5e-6)
# OU example from 3
check("OU mean at t=1", 3 / e, 1.104, 5e-4)
check("OU variance at t=1", (1 - e ** -2) / 2, 0.432, 5e-4)
check("OU sd at t=1", math.sqrt((1 - e ** -2) / 2), 0.658, 5e-4)
check("OU band width 4/sqrt2", 4 / math.sqrt(2), 2.83, 5e-3)
check("OU same noise, outer gap at t=3 (Euler h=1/80)", 6 * (1 - 1 / 80) ** 240, 0.3, 0.01)
# GBM mu=0.05, sigma=0.4, 40 years
check("GBM mean 100e^2", 100 * e ** 2, 739, 0.5)
check("GBM median 100e^{-1.2}", 100 * math.exp(-1.2), 30.1, 0.05)
check("GBM P(S_40 > 100)", stats.norm.sf(1.2 / (0.4 * math.sqrt(40))), 0.32, 5e-3)
check("GBM P(S_40 < 100) about 0.7", stats.norm.cdf(1.2 / (0.4 * math.sqrt(40))), 0.7, 0.02)
check("z-score 1.2/(0.4 sqrt 40)", 1.2 / (0.4 * math.sqrt(40)), 0.474, 5e-4)
# Kelly
mu, sg = 0.05, 0.4
check("Kelly f* = mu/sigma^2", mu / sg ** 2, 0.3125, 1e-12)
check("Kelly rate mu^2/(2 sigma^2) in %", 100 * mu ** 2 / (2 * sg ** 2), 0.78, 0.005)
check("Kelly f=1 rate in %", 100 * (mu - sg ** 2 / 2), -3, 1e-9)
check("Kelly zero crossing 2 mu/sigma^2", 2 * mu / sg ** 2, 0.625, 1e-12)
# one-step replication 120/80 and 130/90
a_, c_ = np.linalg.solve([[120, 1], [80, 1]], [20, 0]); check("one-step a", a_, 0.5, 1e-12); check("one-step price", 100 * a_ + c_, 10, 1e-9)
a_, c_ = np.linalg.solve([[130, 1], [90, 1]], [30, 0]); check("exercise one-step a", a_, 0.75, 1e-12); check("exercise one-step c", c_, -67.5, 1e-9)
check("exercise one-step price", 100 * a_ + c_, 7.5, 1e-9); check("q * 30", 0.25 * 30, 7.5, 0)
check("Black-Scholes s=K=100, r=0, sigma=0.2, T=1", 100 * (stats.norm.cdf(0.1) - stats.norm.cdf(-0.1)), 7.97, 5e-3)
# Bessel hitting examples
eps = 1e-12
check("dimension 1 limit 1/2", (2 - 1) / (2 - math.sqrt(eps)), 0.5, 1e-5)
check("dimension 3, r=0.1", (0.5 - 1) / (0.5 - 10), 0.053, 5e-4)
check("dimension 3 via s(z)=z^{-1/2}, eps=r^2", (4 ** -0.5 - 1) / (4 ** -0.5 - 0.01 ** -0.5), 0.5 / 9.5, 1e-15)
# real symmetric 2x2 with sqrt(2/beta) noise, beta=1: gap/2 is Bessel of dimension 2: (delta-1)/2 = 1/2
check("beta=1 gap dimension", 2 * 0.5 + 1, 2, 0)
# 2x2 example
ev = np.linalg.eigvalsh(np.array([[1, 0.2], [0.2, 0]]))
check("2x2 example top eigenvalue", ev[1], 1.0385, 5e-5); check("2x2 example bottom eigenvalue", ev[0], -0.0385, 5e-5)
check("2x2 example gap", ev[1] - ev[0], 1.077, 5e-4)
ev = np.linalg.eigvalsh(np.array([[0, 0.1], [0.1, 1]]))
check("perturbation eps=0.1", ev[0], -0.009902, 5e-7)
# workshop: E(X_1 - X^h_1)^2 = e - (1+h)^{1/h}
for h, v, r_ in ((1, 0.718, 0.718), (0.5, 0.468, 0.937), (0.25, 0.277, 1.108), (0.125, 0.152, 1.220), (1 / 16, 0.080, 1.286)):
    m = e - (1 + h) ** (1 / h)
    check(f"workshop MSE h={h}", m, v, 6e-4); check(f"workshop MSE/h h={h}", m / h, r_, 6e-4)
check("e/2", e / 2, 1.359, 5e-4); check("sqrt(e/2)", math.sqrt(e / 2), 1.17, 5e-3)
hs_ = sp.symbols('h', positive=True)
check("series of e-(1+h)^{1/h} / h at 0", float(sp.limit((sp.E - (1 + hs_) ** (1 / hs_)) / hs_, hs_, 0)), e / 2, 1e-12)
check("series of e-(1+h+h^2/2)^{1/h} / h^2 at 0", float(sp.limit((sp.E - (1 + hs_ + hs_ ** 2 / 2) ** (1 / hs_)) / hs_ ** 2, hs_, 0)), e / 6, 1e-12)
check("sqrt(e/6)", math.sqrt(e / 6), 0.67, 5e-3)
# the one-step moments, by Gaussian quadrature
gx, gw = np.polynomial.hermite_e.hermegauss(60); gw = gw / gw.sum()
for h in (0.3, 0.05):
    dB = math.sqrt(h) * gx; M = 1 + dB + 0.5 * (dB ** 2 - h); E1 = 1 + dB
    check(f"E(1+dB)^2 = 1+h (h={h})", float(gw @ E1 ** 2), 1 + h, 1e-12)
    check(f"E e^(dB-h/2)(1+dB) = 1+h (h={h})", float(gw @ (np.exp(dB - h / 2) * E1)), 1 + h, 1e-12)
    check(f"E M^2 = 1+h+h^2/2 (h={h})", float(gw @ M ** 2), 1 + h + h * h / 2, 1e-12)
    check(f"E e^(dB-h/2) M = 1+h+h^2/2 (h={h})", float(gw @ (np.exp(dB - h / 2) * M)), 1 + h + h * h / 2, 1e-12)
check("one step h=1: e - 4 + 2", e - 4 + 2, 0.718, 5e-4)
check("Euler RMS error h=2^-10", math.sqrt(e - (1 + 2 ** -10) ** (2 ** 10)), 0.036, 5e-4)
check("Milstein RMS error h=2^-10", math.sqrt(e - (1 + 2 ** -10 + 2 ** -21) ** (2 ** 10)), 0.00066, 5e-6)
# two particles with independent noise: E D_t^2 = (x-y)^2 e^{-2t} + 1 - e^{-2t}  (MC at t=1, x-y=2)
rng2 = np.random.default_rng(12); n2, T2 = 200, 1.0; dt2 = T2 / n2
D = np.full(100000, 2.0)
for _ in range(n2):
    D = D * math.exp(-dt2) + math.sqrt(2) * math.sqrt((1 - math.exp(-2 * dt2)) / 2) * rng2.normal(size=D.size)
check("two particles E D_1^2 (exact OU steps, MC)", float(np.mean(D ** 2)), 4 * e ** -2 + 1 - e ** -2, 0.02)
# review pass 2: Picard figure caption ("X^2 stays close until about t=3/4"), from the figure's own coordinates
import re, os
_fig = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../volume12-random-motion/figures/c06-picard.tex")).read()
_P = [[tuple(map(float, m)) for m in re.findall(r"\(([-\d.]+),([-\d.]+)\)", l)] for l in _fig.split("\n") if l.count("--") > 50]
_first = min(x / 10 for (x, y), (_, z) in zip(_P[1], _P[3]) if abs(y - z) / 1.222 > 0.05)
check("Picard figure: X^2 leaves the solution (by 0.05) near t", _first, 0.75, 0.05)
# bridge: Poisson rate 2, E N_t^2 = 2t + 4t^2 has slope 2 at 0, while (1/2) f''(0) = 1
_t = sp.symbols("t")
check("Poisson E N_t^2 slope at 0", float(sp.diff(2*_t + 4*_t**2, _t).subs(_t, 0)), 2, 1e-12)
# nonunique exercise: x^{2/3} is 1/2-Hoelder for |x-y| <= 1 (sampled)
_r = np.random.default_rng(5); _x = _r.uniform(-1, 1, 20000); _y = _x + _r.uniform(-1, 1, 20000)
check_true("|x^{2/3}-y^{2/3}| <= |x-y|^{1/2} for |x-y|<=1", bool(np.all(np.abs(np.cbrt(_x)**2 - np.cbrt(_y)**2) <= np.abs(_x - _y)**0.5 + 1e-12)))
# OU covariance: Cov(X_s,X_t) = e^{-a(t-s)} Var X_s, by quadrature of sigma^2 int_0^s e^{-a(s-r)} e^{-a(t-r)} dr
import math as _m
for (a_, sg, s_, t_) in ((0.7, 1.3, 0.8, 2.1), (2.0, 0.5, 1.5, 1.5)):
    n_ = 40000; h_ = s_ / n_
    q = sg**2 * sum(_m.exp(-a_ * (s_ - (k + .5) * h_)) * _m.exp(-a_ * (t_ - (k + .5) * h_)) for k in range(n_)) * h_
    check(f"OU covariance a={a_}, s={s_}, t={t_}", q, sg**2 / (2 * a_) * (_m.exp(-a_ * (t_ - s_)) - _m.exp(-a_ * (t_ + s_))), 1e-8)
check("OU covariance limit", 1.3**2 / 1.4 * _m.exp(-0.7 * 1.3), 1.3**2 / (2 * 0.7) * _m.exp(-0.7 * 1.3), 1e-15)
finish()
