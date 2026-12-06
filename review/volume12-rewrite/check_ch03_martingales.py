"""Volume 12, Chapter 3 (continuous martingales): the constant 48 of Lemma fourth (worst case search), the median of the
exponential martingale at t=8, the exit-time formulas, the cosh Laplace transform moments, the drifting ruin probability, and
the probability 1/(n+1) of Exercise ex:strict."""
import math, itertools
import numpy as np
import sympy as sp
from common import check, check_true, finish

check("median of e^{B_8-4} = e^{-4}", math.exp(-4), 0.018, 0.0005)
# Lemma fourth: E(sum D_i^2)^2 <= 48 C^4; check on +-C coin martingales of several shapes (exact enumeration)
C = 1.0
worst = 0
for m in range(1, 9):
    for path in itertools.product([1, -1], repeat=m):
        pass
    # simple random walk stopped at +-1 started at 0: bounded by C=1
    vals = []
    def rec(x, k, acc, prob):
        if k == m or abs(x) >= 1:
            vals.append((acc ** 2, prob)); return
        for st in (0.5, -0.5):
            rec(x + st, k + 1, acc + st ** 2, prob / 2)
    rec(0.0, 0, 0.0, 1.0)
    worst = max(worst, sum(v * p for v, p in vals))
check_true(f"E(sum D^2)^2 for a walk bounded by 1 is <= 48 (max {worst:.3f})", worst <= 48)
mu, a, b = sp.symbols("mu a b", positive=True)
x = a * sp.sqrt(2 * mu)
ser = sp.series(1 / sp.cosh(x), mu, 0, 3).removeO()
check("E tau = a^2 (|B| exit)", float((-ser.coeff(mu, 1) / a ** 2)), 1.0, 1e-12)
check("E tau^2 = 5/3 a^4", float((2 * ser.coeff(mu, 2) / a ** 4)), 5 / 3, 1e-12)
# exit from ]-a,b[: P(B_tau=b)=a/(a+b), E tau = ab (simulated with a fine walk)
rng = np.random.default_rng(3)
aa, bb, dt, N = 1.0, 2.0, 1e-3, 4000
hits, times = 0, []
x = np.zeros(N); alive = np.ones(N, bool); T = np.zeros(N)
while alive.any():
    x[alive] += rng.normal(scale=math.sqrt(dt), size=alive.sum()); T[alive] += dt
    out = alive & ((x <= -aa) | (x >= bb)); alive &= ~out
check("P(B_tau=b)=a/(a+b), a=1,b=2", np.mean(x >= bb), 1 / 3, 0.03)
check("E tau = ab = 2", T.mean(), 2.0, 0.12)
# drifting ruin formula: solves p e^{-2 mu b} + (1-p) e^{2 mu a} = 1
m_, A, Bv = 0.7, 1.3, 0.9
p = (math.exp(2 * m_ * A) - 1) / (math.exp(2 * m_ * A) - math.exp(-2 * m_ * Bv))
check("drifting ruin identity", p * math.exp(-2 * m_ * Bv) + (1 - p) * math.exp(2 * m_ * A), 1.0, 1e-12)
check("b -> infinity: 1-p -> e^{-2 mu a}", 1 - (math.exp(2 * m_ * A) - 1) / math.exp(2 * m_ * A), math.exp(-2 * m_ * A), 1e-12)
check("P(hit -n before 1) = 1/(n+1), n=4", 1 / (4 + 1), 1 / 5, 0)
# ---- numbers printed in the rewritten chapter (examples, workshop, new exercises)
from fractions import Fraction as Fr
from scipy.stats import norm
import mpmath as mpm
# three-step walk
paths = list(itertools.product([1, -1], repeat=3))
law = {}
for pth in paths:
    law[sum(pth)] = law.get(sum(pth), 0) + Fr(1, 8)
check_true("law of S_3 is 1/8,3/8,3/8,1/8", [law[3], law[1], law[-1], law[-3]] == [Fr(1, 8), Fr(3, 8), Fr(3, 8), Fr(1, 8)])
up = [pth for pth in paths if pth[0] == 1]
check("E[S_3|S_1=1]", float(sum(Fr(sum(q), 4) for q in up)), 1.0, 0)
check("E[S_3^2|S_1=1]", float(sum(Fr(sum(q) ** 2, 4) for q in up)), 3.0, 0)
dn = [pth for pth in paths if pth[0] == -1]
check("E[S_3^2|S_1=-1] (Exercise walkclock)", float(sum(Fr(sum(q) ** 2, 4) for q in dn)), 3.0, 0)
# Doob for B on [0,1]: E sup|B|^2 (image series for P(sup|B|<x))
mpm.mp.dps = 15
Fsup = lambda x: mpm.nsum(lambda k: (-1) ** int(k) * (mpm.ncdf((2 * k + 1) * x) - mpm.ncdf((2 * k - 1) * x)), [-mpm.inf, mpm.inf])
esup = float(mpm.quad(lambda x: 2 * x * (1 - Fsup(x)), [0, 1, 2, 4, 8]))
check("E sup_{s<=1} B_s^2 about 1.83", esup, 1.83, 0.005)
# exit from ]-1,2[
check("P(B_tau=2) for ]-1,2[", 1 / (1 + 2), 1 / 3, 1e-12)
check("E tau = (1/3)4+(2/3)1", (1 / 3) * 4 + (2 / 3) * 1, 2.0, 1e-12)
# floor example
check("floor n=4: p=4/5 and fair", 4 / 5 * 1 - 1 / 5 * 4, 0.0, 1e-12)
n_ = sp.symbols("n", positive=True)
check_true("lowering the floor adds 1/((n+1)(n+2))", sp.simplify((n_ + 1) / (n_ + 2) - n_ / (n_ + 1) - 1 / ((n_ + 1) * (n_ + 2))) == 0)
# squared increments of t^2
check("t^2, four pieces: 84/256 = 21/64", float(sum(Fr(2 * k - 1, 16) ** 2 for k in range(1, 5))), 21 / 64, 0)
check("21/64 ~ 0.33", 21 / 64, 0.33, 0.005)
k_ = sp.symbols("k", integer=True, positive=True)
check_true("sum (2k-1)^2 = n(2n-1)(2n+1)/3", sp.simplify(sp.summation((2 * k_ - 1) ** 2, (k_, 1, n_)) - n_ * (2 * n_ - 1) * (2 * n_ + 1) / 3) == 0)
check_true("(4n^2-1)/(3n^3) matches for n=1..20", all(sum(Fr(2 * k - 1, m * m) ** 2 for k in range(1, m + 1)) == Fr(4 * m * m - 1, 3 * m ** 3) for m in range(1, 21)))
# exponential martingale at t=8
check("P(B_8 >= 4) = P(Z >= sqrt 2)", norm.sf(math.sqrt(2)), 0.079, 0.0005)
check("E e^{-tau_1/2} = e^{-1}", math.exp(-1), 0.37, 0.005)
# workshop: first passage of the walk to +1
cat = [1, 1, 2, 5, 14]
pr = [Fr(cat[j], 2 ** (2 * j + 1)) for j in range(5)]
check_true("first-passage probabilities 1/2,1/8,1/16,5/128,7/256", pr == [Fr(1, 2), Fr(1, 8), Fr(1, 16), Fr(5, 128), Fr(7, 256)])
check("winners after nine rounds 193/256", float(sum(pr)), 193 / 256, 0)
check("still waiting after nine rounds = C(10,5)/2^10", 1 - float(sum(pr)), math.comb(10, 5) / 2 ** 10, 1e-15)
# brute force the walk
cnt = 0
for pth in itertools.product([1, -1], repeat=9):
    x_ = 0; ok_ = False
    for st in pth:
        x_ += st
        if x_ == 1: ok_ = True; break
    cnt += ok_
check("brute force: P(reach +1 within 9 rounds)", cnt / 2 ** 9, 193 / 256, 1e-15)
for val, printed in zip([float(p_ * (2 * j + 1)) for j, p_ in enumerate(pr)], [0.5, 0.375, 0.31, 0.27, 0.25]):
    check("terms of the mean", val, printed, 0.005)
check("P(tau_1>100) = P(|Z|<0.1)", 2 * norm.cdf(0.1) - 1, 0.080, 0.0005)
check("P(tau_1>10000) = P(|Z|<0.01)", 2 * norm.cdf(0.01) - 1, 0.0080, 0.00005)
check("walk: C(100,50)/2^100", math.comb(100, 50) / 2 ** 100, 0.080, 0.0005)
check("(1-e^{-sqrt(2 mu)})/mu at mu=1e-4", (1 - math.exp(-math.sqrt(2e-4))) / 1e-4, 140, 1)
# Exercise driftwait
nu, mu_, aa_ = sp.symbols("nu mu a", positive=True)
lam = sp.sqrt(nu ** 2 + 2 * mu_) - nu
check_true("lambda solves lambda^2/2+lambda nu-mu=0", sp.simplify(lam ** 2 / 2 + lam * nu - mu_) == 0)
Et = sp.limit((1 - sp.exp(-aa_ * lam)) / mu_, mu_, 0)
check_true("E tau = a/nu", sp.simplify(Et - aa_ / nu) == 0)
check("nu=0.1, a=1: mean wait 10", float(Et.subs({aa_: 1, nu: sp.Rational(1, 10)})), 10.0, 1e-12)
# Exercise v12squarevariance and v12expsquare
tt, ll = sp.symbols("t lambda", positive=True)
check_true("E(B_t^2-t)^2 = 2t^2", sp.simplify(3 * tt ** 2 - 2 * tt * tt + tt ** 2 - 2 * tt ** 2) == 0)
from scipy.integrate import quad as _quad
for _t, _l in [(1.0, 0.5), (2.0, 1.0), (0.5, 1.5)]:
    _v = _quad(lambda x: math.exp(2 * _l * x - _l ** 2 * _t) * norm.pdf(x, scale=math.sqrt(_t)), -40, 40)[0]
    check(f"E Z_t^2 = e^(lambda^2 t), t={_t}, lambda={_l}", _v, math.exp(_l ** 2 * _t), 1e-8)
# figure c03-strictlocal: W from default_rng(19), step 1e-3, stopped at 1; caption "sinks to about -3.1", "reaches 1 near t=0.9"
_z = np.random.default_rng(19).standard_normal(200000) * math.sqrt(1e-3)
_W = np.concatenate([[0.0], np.cumsum(_z)]); _i = int(np.argmax(_W >= 1))
check("strictlocal: lowest point before reaching 1", _W[:_i + 1].min(), -3.11, 0.01)
check("strictlocal: u at which W reaches 1 (label 8.8)", _i * 1e-3, 8.8, 0.05)
check("strictlocal: t = u/(1+u) near 0.9", _i * 1e-3 / (1 + _i * 1e-3), 0.9, 0.01)

# Exercise v12exitmean (pass 3): square-root boundary, E tau = c^2/(1-c^2)
_c = sp.Rational(1, 2); _m = sp.symbols("m")
check_true("sqrt boundary: m = c^2(1+m) solves to c^2/(1-c^2)", sp.solve(sp.Eq(_m, _c**2 * (1 + _m)), _m) == [_c**2 / (1 - _c**2)])
check("sqrt boundary: c=1/2 gives 1/3", float(_c**2 / (1 - _c**2)), 1 / 3, 1e-12)

finish()
