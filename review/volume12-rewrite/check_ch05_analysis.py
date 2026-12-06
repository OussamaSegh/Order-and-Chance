"""Volume 12, Chapter 5 (Brownian motion and analysis): Cameron--Martin's (cosh)^{-1/2} (ODE and Karhunen--Loeve product),
the annulus and ball-exit formulas, the finite-horizon maximum with drift, the strip decay rate, and the Cauchy exit law."""
import math
import numpy as np
from scipy import stats, integrate
from common import check, check_true, finish

lam, t = 1.3, 0.8
b = lambda s: lam * math.tanh(lam * s)
# b' = lam^2 - b^2 and a'/a = -b/2 with a = cosh^{-1/2}
h = 1e-6
check("b' = lam^2 - b^2", (b(t + h) - b(t - h)) / (2 * h), lam ** 2 - b(t) ** 2, 1e-6)
a = lambda s: math.cosh(lam * s) ** -0.5
check("a'/a = -b/2", (a(t + h) - a(t - h)) / (2 * h) / a(t), -b(t) / 2, 1e-6)
# KL product at t=1: prod (1 + lam^2/((n-1/2)^2 pi^2))^{-1/2} = cosh(lam)^{-1/2}
n = np.arange(1, 2_000_001)
check("prod (1+lam^2/((n-1/2)pi)^2) = cosh lam", float(np.exp(np.sum(np.log1p(lam ** 2 / ((n - 0.5) * math.pi) ** 2)))), math.cosh(lam), 1e-6)
# Monte Carlo of E exp(-lam^2/2 int_0^1 B^2)
rng = np.random.default_rng(5)
N, m = 20000, 1000
B = np.cumsum(rng.normal(scale=math.sqrt(1 / m), size=(N, m)), axis=1)
I = (B ** 2).mean(axis=1)
check("MC E exp(-lam^2/2 int B^2) vs cosh^{-1/2}", np.exp(-lam ** 2 / 2 * I).mean(), math.cosh(lam) ** -0.5, 0.01)
# annulus d=3: P_x(T_r<T_R) = (|x|^-1 - R^-1)/(r^-1 - R^-1); transience (r/|x|)^{d-2}
r, R, x = 1.0, 4.0, 2.0
check("d=3 annulus at R->infinity gives r/|x|", (x ** -1 - 0) / (r ** -1 - 0), r / x, 1e-15)
check("d=2 annulus formula at |x|=sqrt(rR) is 1/2", (math.log(R) - math.log(math.sqrt(r * R))) / (math.log(R) - math.log(r)), 0.5, 1e-15)
check_true("n^{2(2-d)} <= n^-2 for d>=3", all(k ** (2 * (2 - d)) <= k ** -2 for k in range(2, 50) for d in range(3, 7)))
# finite-horizon maximum with drift, against simulation
mu, A, T = -0.4, 0.7, 2.0
form = stats.norm.sf((A - mu * T) / math.sqrt(T)) + math.exp(2 * mu * A) * stats.norm.sf((A + mu * T) / math.sqrt(T))
steps = 2000
X = np.cumsum(rng.normal(scale=math.sqrt(T / steps), size=(20000, steps)) + mu * T / steps, axis=1)
check("P(max_{t<=T}(B_t+mu t) >= a) formula vs simulation", np.mean(X.max(axis=1) >= A), form, 0.02)
check("T -> infinity limit e^{2 mu a}", stats.norm.sf((A - mu * 1e6) / 1e3) + math.exp(2 * mu * A) * stats.norm.sf((A + mu * 1e6) / 1e3), math.exp(2 * mu * A), 1e-9)
# strip: v = e^{-pi^2 t/8a^2} cos(pi x/2a) solves v_t = v''/2
aa = 1.5
v = lambda t, x: math.exp(-math.pi ** 2 * t / (8 * aa ** 2)) * math.cos(math.pi * x / (2 * aa))
t0, x0 = 0.3, 0.4
vt = (v(t0 + h, x0) - v(t0 - h, x0)) / (2 * h)
vxx = (v(t0, x0 + 1e-4) - 2 * v(t0, x0) + v(t0, x0 - 1e-4)) / 1e-8
check("heat equation for the first strip mode", vt, vxx / 2, 1e-5)
check_true("sin x >= 2x/pi on [0, pi/2]", all(math.sin(u) >= 2 * u / math.pi - 1e-15 for u in np.linspace(0, math.pi / 2, 1000)))
# ball exit time E tau = (R^2-|x|^2)/d: d=2, R=1, x=0 -> 1/2 (simulation)
d, dt = 2, 1e-3
pos = np.zeros((4000, d)); alive = np.ones(4000, bool); T_ = np.zeros(4000)
while alive.any():
    pos[alive] += rng.normal(scale=math.sqrt(dt), size=(alive.sum(), d)); T_[alive] += dt
    alive &= (pos ** 2).sum(axis=1) < 1
check("E tau for the unit disc = 1/2", T_.mean(), 0.5, 0.03)
# half-plane exit point from (0,1): Cauchy; E exp(-xi^2 tau/2) = e^{-|xi|}
xi = 0.9
dens = lambda s: 1 / math.sqrt(2 * math.pi * s ** 3) * math.exp(-1 / (2 * s))
check("E exp(-xi^2 tau_1/2) = e^{-|xi|}", integrate.quad(lambda s: math.exp(-xi ** 2 * s / 2) * dens(s), 0, np.inf)[0], math.exp(-xi), 1e-8)

# ---- numbers printed in the rewritten chapter (Volume 1 style) ----
from fractions import Fraction as Fr
# opening coin game on {0,1,2,3}: p(1)=1/3, p(2)=2/3
p1, p2 = np.linalg.solve([[1, -0.5], [-0.5, 1]], [0, 0.5])
check("coin corridor p(1)", p1, 1 / 3, 1e-12); check("coin corridor p(2)", p2, 2 / 3, 1e-12)
# cosine modes
check("e^{-0.05}", math.exp(-0.05), 0.95, 0.002); check("e^{-5}", math.exp(-5), 0.0067, 0.0001)
check("e^{50}", math.exp(50), 5e21, 0.2e21)
# killed walk with survival 2^{-x^2}: v_2(0) = 17/64
def v(n, x):
    if n == 0: return Fr(1)
    return Fr(1, 2) * (Fr(1, 2 ** ((x + 1) ** 2)) * v(n - 1, x + 1) + Fr(1, 2 ** ((x - 1) ** 2)) * v(n - 1, x - 1))
check_true("killed walk v_2(0) = 17/64", v(2, 0) == Fr(17, 64))
check_true("killed walk v_1(1) = 17/32", v(1, 1) == Fr(17, 32))
check("(cosh 1)^{-1/2}", math.cosh(1) ** -0.5, 0.805, 0.001)
# tilt example and Girsanov think box
check("P(X>2)", stats.norm.sf(2), 0.0228, 0.0001); check("P(X>4)", stats.norm.sf(4), 3.2e-5, 0.05e-5)
check("P(N(0,1) >= 5)", stats.norm.sf(5), 3e-7, 0.2e-7)
# 4x4 grid: 3/8 and 1/8
A = np.array([[3, -1], [-1, 3]]); sol = np.linalg.solve(A, [1, 0])
check("grid upper value 3/8", sol[0], 3 / 8, 1e-12); check("grid lower value 1/8", sol[1], 1 / 8, 1e-12)
# 5x5 grid: centre value 1/4 (exercise)
idx = {(i, j): k for k, (i, j) in enumerate((i, j) for i in range(1, 4) for j in range(1, 4))}
M = np.zeros((9, 9)); rhs = np.zeros(9)
for (i, j), k in idx.items():
    M[k, k] = 1
    for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        q = (i + di, j + dj)
        if q in idx: M[k, idx[q]] -= 0.25
        elif q[1] == 4: rhs[k] += 0.25
check("5x5 grid centre value 1/4", np.linalg.solve(M, rhs)[idx[(2, 2)]], 0.25, 1e-12)
# circle averages: x^2-y^2 at (1,0) -> 1; x^2+y^2 -> 1+r^2
rr = 0.37; ph = np.linspace(0, 2 * math.pi, 100001)[:-1]
check("mean of x^2-y^2 on circle", np.mean((1 + rr * np.cos(ph)) ** 2 - (rr * np.sin(ph)) ** 2), 1, 1e-12)
check("mean of x^2+y^2 on circle", np.mean((1 + rr * np.cos(ph)) ** 2 + (rr * np.sin(ph)) ** 2), 1 + rr ** 2, 1e-12)
# Dirichlet data x^2 on the unit circle: u = 1/2 + (x^2-y^2)/2; u(1/2,0) = 5/8
check("u(1/2,0) for data x^2", 0.5 + 0.5 * 0.25, 5 / 8, 1e-15)
check("mean of cos^2 on the circle", np.mean(np.cos(ph) ** 2), 0.5, 1e-12)
# exit time from ]-1,2[: u=(x+1)(2-x), u(0)=2, max 9/4 at 1/2
check("E_0 tau for ]-1,2[", (0 + 1) * (2 - 0), 2, 0); check("max exit time 9/4", 1.5 * 1.5, 9 / 4, 0)
# annulus numbers and a tiny disc
check("d=3, |x|=10, r=1, R=100 gives 1/11", (0.1 - 0.01) / (1 - 0.01), 1 / 11, 1e-15)
check("d=2, |x|=10, r=1, R=100 gives 1/2", math.log(100 / 10) / math.log(100), 0.5, 1e-15)
check("tiny disc r=1e-100", math.log(2) / (math.log(2) + 100 * math.log(10)), 0.0030, 0.00005)
check("100 log 10", 100 * math.log(10), 230.26, 0.005)
# corridor workshop
def surv(N, n):
    p = {0: Fr(1)}; out = []
    for _ in range(n):
        q = {}
        for x, w in p.items():
            for y in (x - 1, x + 1):
                if abs(y) < N: q[y] = q.get(y, 0) + w / 2
        p = q; out.append(sum(p.values()))
    return out
check_true("corridor N=2: 1,1/2,1/2,1/4,1/4,1/8", surv(2, 6) == [1, Fr(1, 2), Fr(1, 2), Fr(1, 4), Fr(1, 4), Fr(1, 8)])
check_true("corridor N=3: P(tau>2k) = (3/4)^{k-1}", all(surv(3, 20)[2 * k - 1] == Fr(3, 4) ** (k - 1) for k in range(1, 11)))
s10 = surv(10, 300); c = math.cos(math.pi / 20)
check("c = cos(pi/20)", c, 0.98769, 0.000005); check("sin(pi/20)", math.sin(math.pi / 20), 0.156, 0.0005)
check("1/sin(pi/20) about 6.4", 1 / math.sin(math.pi / 20), 6.4, 0.01)
check("P_0(tau>300) about 0.031", float(s10[299]), 0.031, 0.0005)
check("e^{-3}", math.exp(-3), 0.050, 0.0005)
check("-log c", -math.log(c), 0.01239, 0.000005)
check_true("c^n <= P_0(tau>n) <= c^n / sin(pi/20)", all(c ** n <= s10[n - 1] <= c ** n / math.sin(math.pi / 20) + 1e-12 for n in range(1, 301)))
check_true("cos(a+b)+cos(a-b) = 2 cos a cos b on the corridor", all(abs(0.5 * (math.cos(math.pi * (x + 1) / 20) + math.cos(math.pi * (x - 1) / 20)) - c * math.cos(math.pi * x / 20)) < 1e-14 for x in range(-9, 10)))
check("N^2 log cos(pi/2N) -> -pi^2/8", 1000 ** 2 * math.log(math.cos(math.pi / 2000)), -math.pi ** 2 / 8, 1e-5)
# importance sampling exercise
a_ = 4.0; p_ = stats.norm.sf(a_)
check("p = P(X>4)", p_, 3.17e-5, 0.005e-5)
check("E_Q Y^2 = e^{a^2} P(X>2a) (quadrature)", integrate.quad(lambda x: stats.norm.pdf(x) * math.exp(-a_ * x + a_ ** 2 / 2), a_, np.inf)[0], math.exp(a_ ** 2) * stats.norm.sf(2 * a_), 1e-14)
ratio = math.exp(a_ ** 2) * stats.norm.sf(2 * a_) / p_ ** 2
check("second moment ratio 5.51", ratio, 5.51, 0.005)
check("plain relative variance 31600", (1 - p_) / p_, 31600, 50)
check("draws needed, reweighted", (ratio - 1) / 1e-4, 45000, 200)
check("draws needed, plain", (1 - p_) / p_ / 1e-4, 3.2e8, 0.05e8)
# girsanovL2: p/2 th^2 = (p th)^2/2 - p(p-1)/2 th^2, and p = 2 gives C^2 T
for pp in (1.5, 2.0, 3.0):
    th = 0.7
    check(f"girsanovL2 exponent split p={pp}", pp / 2 * th**2, (pp * th)**2 / 2 - pp * (pp - 1) / 2 * th**2, 1e-14)
check("girsanovL2 p=2 exponent", 2 * 1 / 2, 1, 0)
# girsanovL2 bound for constant theta = C (equality case): E exp(pCB_T - pC^2T/2)
C, T, pp = 0.8, 1.5, 3.0
check("girsanovL2 equality for constant theta", math.exp(-pp * C**2 * T / 2) * math.exp(pp**2 * C**2 * T / 2), math.exp(pp * (pp - 1) * C**2 * T / 2), 1e-12)
finish()
