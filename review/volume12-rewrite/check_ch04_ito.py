"""Volume 12, Chapter 4 (the Ito integral): Doeblin's age in February 1940, the Burkholder constant (derivation and growth),
the three Riemann-sum conventions on a simulated path, moments of B_t, E L_t, and the exponential-martingale bound."""
import math
import numpy as np
from scipy import stats, special
from common import check, check_true, finish

# Doeblin: born 17 March 1915; pli cachete sent February 1940
check("Doeblin's age in February 1940", 1940 - 1915 - 1, 24, 0)
def Cp(p): return (p / 2 * (p - 1)) ** (p / 2) * (p / (p - 1)) ** (p * p / 2)
# derivation: (E M*^p)^{2/p} <= (p/(p-1))^p * p(p-1)/2 * (E<M>^{p/2})^{2/p}
for p in (2, 3, 4, 7):
    check(f"C_p from the derivation, p={p}", ((p / (p - 1)) ** p * p * (p - 1) / 2) ** (p / 2), Cp(p), 1e-9 * Cp(p))
check("C_2 = 4 (Doob)", Cp(2), 4.0, 1e-12)
rootCp = lambda p: math.sqrt(p / 2 * (p - 1)) * (p / (p - 1)) ** (p / 2)
r = [rootCp(p) / p for p in (20, 40, 80, 160)]
check_true(f"p-th root of C_p grows like p ({[round(x, 3) for x in r]})", max(r) / min(r) < 1.3)
br = [math.exp((p / 2 * math.log(2) + special.gammaln((p + 1) / 2) - 0.5 * math.log(math.pi)) / p) / math.sqrt(p / math.e) for p in (40, 160, 640)]
check_true(f"(E|B_1|^p)^(1/p) ~ sqrt(p/e) ({[round(x, 3) for x in br]})", abs(br[-1] - 1) < 0.05)
# Riemann sums along one path on [0,2] with 2^12 steps
rng = np.random.default_rng(4)
n, T = 2 ** 12, 2.0
dB = rng.normal(scale=math.sqrt(T / n), size=n); B = np.concatenate([[0], np.cumsum(dB)])
ito = np.sum(B[:-1] * dB); strat = np.sum(0.5 * (B[:-1] + B[1:]) * dB); right = np.sum(B[1:] * dB)
check("Stratonovich sum = B_T^2/2 exactly", strat, B[-1] ** 2 / 2, 1e-10)
check("Ito sum ~ (B_T^2 - T)/2", ito, (B[-1] ** 2 - T) / 2, 0.1)
check("right sum ~ (B_T^2 + T)/2", right, (B[-1] ** 2 + T) / 2, 0.1)
# moments: E B_t^4 = 3t^2 from the recursion; E L_t = sqrt(2t/pi)
t = 1.7
m2 = t; m4 = 2 * 3 * (t ** 2 / 2)
check("E B_t^4 by the recursion", m4, 3 * t ** 2, 1e-12)
check("E|B_t| = sqrt(2t/pi)", math.sqrt(t) * math.sqrt(2 / math.pi), math.sqrt(2 * t / math.pi), 1e-15)
# exponential bound: 2 P(B_c >= a) <= e^{-a^2/2c}? (sharp up to polynomial factor)
for a, c in [(1, 1), (3, 1), (5, 2)]:
    check_true(f"P(max B >= a) <= exp(-a^2/2c), a={a}, c={c}", 2 * stats.norm.sf(a / math.sqrt(c)) <= math.exp(-a * a / (2 * c)))

# ---- numbers added in the Volume 1 style rewrite ----
from fractions import Fraction as Fr
import itertools
# opening: four observations of a path
Bo = [Fr(0), Fr(1, 2), Fr(-1, 10), Fr(3, 10), Fr(4, 5)]
d = [Bo[i + 1] - Bo[i] for i in range(4)]
check("opening left-point sum", float(sum(Bo[i] * d[i] for i in range(4))), -0.19, 1e-12)
check("opening right-point sum", float(sum(Bo[i + 1] * d[i] for i in range(4))), 0.83, 1e-12)
check("opening sum of squared increments", float(sum(x * x for x in d)), 1.02, 1e-12)
check("opening identity B1^2/2 - QV/2", float(Bo[4] ** 2 / 2 - sum(x * x for x in d) / 2), -0.19, 1e-12)
# cube along four steps
c1 = sum(3 * Bo[i] ** 2 * d[i] for i in range(4)); c2 = sum(3 * Bo[i] * d[i] ** 2 for i in range(4)); c3 = sum(x ** 3 for x in d)
check("cube: first-order terms", float(c1), -0.303, 1e-12)
check("cube: second-order terms", float(c2), 0.717, 1e-12)
check("cube: third-order terms", float(c3), 0.098, 1e-12)
check("cube: total = 0.8^3", float(c1 + c2 + c3), 0.512, 1e-12)
# two-point Ito sum: second moment 1/4; right-point mean 1/2; E|B_1|
check("two-point sum second moment", 0.5 * 0.5, 0.25, 0)
check("E|B_1| = sqrt(2/pi)", math.sqrt(2 / math.pi), 0.80, 0.005)
# correlated example: |1.2| <= sqrt(2*2)
check_true("correlated example 0.6*2 <= 2", 0.6 * 2 <= math.sqrt(2 * 2))
# exponential bound, a=3, c=1
check("2P(B_1>=3)", 2 * stats.norm.sf(3), 0.0027, 5e-5)
check("exp(-9/2)", math.exp(-4.5), 0.0111, 5e-5)
# histogram figure: 20000 left-point sums with 1000 steps, seed 2024
rng = np.random.default_rng(2024)
dB = rng.normal(scale=math.sqrt(1 / 1000), size=(20000, 1000)); Bp = np.cumsum(dB, axis=1)
Bl = np.hstack([np.zeros((20000, 1)), Bp[:, :-1]]); J = (Bl * dB).sum(axis=1)
check("histogram sample mean (two decimals)", J.mean(), 0.00, 0.005)
check("histogram: share of sums below -1/2 is about one in fourteen", (J < -0.5).mean(), 1 / 14, 0.006)
check("histogram sample variance", J.var(), 0.50, 0.005)
check("Var (Z^2-1)/2", 0.25 * 2, 0.5, 0)
# fourth moments of int B dB at time 1
m = {2: 1, 4: 3, 6: 15, 8: 105}
EM4 = Fr(m[8] - 4 * m[6] + 6 * m[4] - 4 * m[2] + 1, 16)
check("E M_1^4 = 15/4", float(EM4), 3.75, 0)
import sympy as sp
s_, u_ = sp.symbols('s u', positive=True)
EC2 = 2 * sp.integrate(sp.integrate(s_ * u_ + 2 * s_ ** 2, (s_, 0, u_)), (u_, 0, 1))
check("E <M>_1^2 = 7/12", float(EC2), 7 / 12, 1e-15)
check("ratio about 6.4", float(EM4) / float(EC2), 6.4, 0.05)
check("C_4 ~ 359.6", Cp(4), 359.6, 0.01)
check("C_4 * 7/12 ~ 210", Cp(4) * 7 / 12, 210, 0.5)
check("(4/3)^4 * 15/4 ~ 11.9", (4 / 3) ** 4 * 3.75, 11.9, 0.05)
# discrete Tanaka on the ten-step walk
X = [1, -1, -1, 1, 1, 1, -1, -1, -1, -1]
S = [0]
for x in X: S.append(S[-1] + x)
mart = sum(((S[j] > 0) - (S[j] < 0)) * X[j] for j in range(10))
ell = sum(1 for j in range(10) if S[j] == 0)
check_true(f"walk path {S}", S == [0, 1, 0, -1, 0, 1, 2, 1, 0, -1, -2])
check("discrete Tanaka: signed sum", mart, -2, 0)
check("discrete Tanaka: visits", ell, 4, 0)
check_true("discrete Tanaka identity |S_10| = -2 + 4", abs(S[-1]) == mart + ell)
# Hermite polynomials solve the backward heat equation
x_, t_, l_ = sp.symbols('x t l')
g = sp.exp(l_ * x_ - l_ ** 2 * t_ / 2)
Hs = [sp.expand(sp.diff(g, l_, n).subs(l_, 0)) for n in range(1, 5)]
check_true(f"Hermite H1..H4 = {Hs}", Hs == [x_, x_ ** 2 - t_, x_ ** 3 - 3 * t_ * x_, x_ ** 4 - 6 * t_ * x_ ** 2 + 3 * t_ ** 2])
check_true("H_n solve d_t + 1/2 d_xx = 0", all(sp.simplify(sp.diff(H, t_) + sp.diff(H, x_, 2) / 2) == 0 for H in Hs))
check_true("E[B_t^3|F_s] = B_s^3 + 3B_s(t-s)", sp.expand((x_ + sp.Symbol('D')) ** 3).coeff(sp.Symbol('D'), 2) == 3 * x_)
# exit from ]-1,1[: E tau = 1, E tau^2 = 5/3; simple random walk check
for n, printed in [(20, 1.665), (80, 1.6666)]:
    N = 2 * n - 1; A = np.eye(N)
    for i in range(N):
        if i > 0: A[i, i - 1] -= .5
        if i < N - 1: A[i, i + 1] -= .5
    m1 = np.linalg.solve(A, np.ones(N)); m2 = np.linalg.solve(A, 2 * m1 - 1)
    check(f"walk exit mean / n^2, n={n}", m1[n - 1] / n ** 2, 1.0, 1e-9)
    check(f"walk exit second moment / n^4, n={n}", m2[n - 1] / n ** 4, printed, 6e-5)
check("E tau^2 from 1 - 6 E tau + 3 E tau^2 = 0", (6 * 1 - 1) / 3, 5 / 3, 1e-15)
check("sd of tau = sqrt(2/3)", math.sqrt(2 / 3), 0.82, 0.005)
# exit-time figure: three seeds, dt = 1/4000
dt = 1 / 4000; seed = 0; taus = []
for (a, b) in [(0.2, 0.6), (0.9, 1.3), (2.0, 2.9)]:
    while True:
        seed += 1; r = np.random.default_rng(seed); p = [0.0]
        while abs(p[-1]) < 1 and len(p) < 48000: p.append(p[-1] + r.normal(scale=math.sqrt(dt)))
        tau = (len(p) - 1) * dt
        if a < tau < b: break
    taus.append(tau)
for tau, printed in zip(taus, [0.26, 1.17, 2.21]):
    check("exit time in figure", tau, printed, 0.005)
# skorokhod zigzag: ell = max(-y): 1 at t=1, still 1 at t=4, 2 at t=5
tt = np.linspace(0, 5, 501); y = np.interp(tt, [0, 1, 2.5, 5], [0, -1, 0.5, -2]); ell_s = np.maximum.accumulate(-y)
check("zigzag: ell at 1", float(np.interp(1, tt, ell_s)), 1, 1e-9)
check("zigzag: ell at 4", float(np.interp(4, tt, ell_s)), 1, 1e-9)
check("zigzag: ell at 5", float(np.interp(5, tt, ell_s)), 2, 1e-9)
check("zigzag: y=-1 again at t=4", float(np.interp(4, tt, y)), -1, 1e-9)
# bridge: Brownian motion from 1 leaves ]0,3[ at 3 with probability 1/3
check("P_1(exit at 3)", 1 / 3, 1 / 3, 0)
# exercises
check("v12itoisometry: correlation at t=1", (1 / 2) / math.sqrt(1 / 3), 0.87, 0.005)
check("v12itosquare: (3-2+1)/4", (3 - 2 + 1) / 4, 0.5, 0)
tot = 0; tl = 0
for st in itertools.product([1, -1], repeat=10):
    sw = 0; lv = 0
    for xx in st:
        if sw == 0: lv += 1
        sw += xx
    tot += abs(sw); tl += lv
check("E|S_10| by listing", tot / 1024, 10 * math.comb(10, 5) / 1024, 1e-12)
check("E ell_10 by listing", tl / 1024, 2.461, 0.0005)
check("sqrt(20/pi)", math.sqrt(20 / math.pi), 2.523, 0.0005)
# gbm: E<X>_t = int_0^t e^s ds = e^t - 1 = Var X_t, at t = 1 and t = 3
for tt in (1.0, 3.0):
    sq = sum(math.exp(tt * (k + 0.5) / 20000) for k in range(20000)) * tt / 20000
    check(f"gbm E<X>_{tt} by midpoint rule", sq, math.exp(tt) - 1, 1e-6)
    check(f"gbm Var X_{tt}", math.exp(-tt) * math.exp(2 * tt) - 1, math.exp(tt) - 1, 1e-12)
check("gbm tail bound: 2(s/4) - s = -s/2", 2 * 0.25 - 1, -0.5, 0)
pt = Fr(1, 3); EB3 = 8 * pt + (-1) * (1 - pt)
check("conditional exit: E B_tau^3", float(EB3), 2, 0)
u = (Fr(2) + EB3 / 3) / 3; v = 2 - u
check("conditional exit: u = 8/9", float(u), 8 / 9, 1e-15)
check("conditional exit: E[tau|top] = 8/3", float(u / pt), 8 / 3, 1e-15)
check("conditional exit: E[tau|bottom] = 5/3", float(v / (1 - pt)), 5 / 3, 1e-15)
# check the 8/3 with the scaled random walk on ]-n, 2n[
n = 40; a, b = n, 2 * n; N = a + b - 1; A = np.zeros((N, N))
for k in range(-a + 1, b):
    i = k + a - 1; A[i, i] = 1
    for j in (k - 1, k + 1):
        if -a < j < b: A[i, j + a - 1] -= 0.5
pp = np.linalg.solve(A, np.array([0.5 if k + 1 == b else 0 for k in range(-a + 1, b)]))
ff = np.linalg.solve(A, pp)
check("walk: E[T; top]/n^2 -> 8/9", ff[a - 1] / n ** 2, 8 / 9, 1e-6)
check("finite clock: e^{-1}", math.exp(-1), 0.368, 0.0005)
check("finite clock: P(Z >= sqrt 2)", stats.norm.sf(math.sqrt(2)), 0.079, 0.0005)
check("finite clock: 2P(Z >= sqrt 2)", 2 * stats.norm.sf(math.sqrt(2)), 0.157, 0.0005)
check("finite clock: ratio", math.exp(-1) / (2 * stats.norm.sf(math.sqrt(2))), 2.3, 0.05)
finish()
