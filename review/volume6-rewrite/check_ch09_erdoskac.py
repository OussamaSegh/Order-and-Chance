"""Number checks for Volume 6, Chapter 9 (Erdos-Kac)."""
import math
import numpy as np
from common import primes_upto, check, check_true, finish

X = 10 ** 7
om = np.zeros(X + 1, dtype=np.int8)
P = primes_upto(X)
for p in P:
    om[p::p] += 1
w = om[1:].astype(np.float64)
L = math.log(math.log(X))
check("log log 10^7", L, 2.78, 5e-3)
check("mean of omega up to 10^7", w.mean(), 3.01, 5e-3)
check("variance of omega up to 10^7", w.var(), 1.10, 5e-3)
check("1/sqrt(log log 10^7)", 1 / math.sqrt(L), 0.6, 5e-3)
check("proportion with omega(n) <= log log x", (w <= L).mean(), 0.32, 5e-3)
check("log log 10^9", math.log(math.log(1e9)), 3.0, 0.05)
check("log log 10^99 (a hundred digits)", math.log(99 * math.log(10)), 5.4, 0.05)
check("1.4 log 2", 1.4 * math.log(2), 0.9704, 5e-5)
check("1/log 2", 1 / math.log(2), 1.4427, 5e-5)
# model skewness with all primes up to 10^7
pf = P.astype(np.float64)
v = (1 / pf) * (1 - 1 / pf)
m3 = (1 / pf) * (1 - 1 / pf) * (1 - 2 / pf)
check("model skewness, primes up to 10^7", m3.sum() / v.sum() ** 1.5, 0.49, 5e-3)
# multiplication table
for N, printed in ((100, 0.29), (1000, 0.25), (2000, 0.24)):
    a = np.arange(1, N + 1, dtype=np.int64)
    D = len(np.unique(np.outer(a, a)))
    check("D(%d)/N^2" % N, D / N ** 2, printed, 5e-3)
check("Ford's exponent", 1 - (1 + math.log(math.log(2))) / math.log(2), 0.086, 5e-4)
check("log 2", math.log(2), 0.693, 5e-4)
# Gaussian moments
check("m_6 = 15", 5 * 3 * 1, 15, 0)

# ---- numbers added in the rewrite
om30 = om[1:31].astype(int)
check("sum omega n<=30", om30.sum(), 43, 0)
check("sum omega^2 n<=30", (om30**2).sum(), 73, 0)
check("variance n<=30", om30.var(), 0.379, 5e-4)
P30 = P[P <= 30].astype(float)
check("coins mean p<=30", (1/P30).sum(), 1.533, 5e-4)
check("coins var p<=30", ((1/P30)*(1-1/P30)).sum(), 1.088, 5e-4)
check("Chebyshev example: P(|w-mean|>=2)", (np.abs(w - w.mean()) >= 2).mean(), 0.074, 5e-4)
check("number of n<=10^7 with omega>=8", int((om[1:] >= 8).sum()), 1, 0)
check("number of n<=10^7 with omega=7", int((om[1:] == 7).sum()), 1716, 0)
check("number of n<=10^7 with omega=3", int((om[1:] == 3).sum()), 3642766, 0)
check("loglog 10^9", math.log(math.log(1e9)), 3.03, 5e-3)
check("loglog 10^99", math.log(99*math.log(10)), 5.43, 5e-3)
tau = np.zeros(X + 1, dtype=np.int32)
for d in range(1, X + 1):
    tau[d::d] += 1
t = tau[1:]
check("mean tau to 10^7", t.mean(), 16.27, 5e-3)
check("log x + 2gamma - 1", math.log(X) + 2*0.5772156649 - 1, 16.27, 5e-3)
check("median tau", float(np.median(t)), 8, 0)
check("quartile tau", float(np.quantile(t, 0.25)), 4, 0)
check("(log 10^7)^log 2", math.log(X)**math.log(2), 6.87, 5e-3)
check("share of n with tau>=32", (t >= 32).mean(), 0.15, 5e-3)
check("share of sum from tau>=32", t[t >= 32].sum()/t.sum(), 0.47, 5e-3)
check("2/35", 2/35, 0.0571, 5e-5)
check("247/210", 247/210, 1.176, 5e-4)
# cut-off at 10^100
Lc = math.log(100*math.log(10)); bc = Lc**0.25
check("L at 10^100", Lc, 5.439, 5e-4)
check("beta at 10^100", bc, 1.527, 5e-4)
check("z exponent 100/beta", 100/bc, 65.5, 0.05)
check("sqrt L", math.sqrt(Lc), 2.33, 5e-3)
check("L^-1/4", 1/bc, 0.65, 5e-3)
# model moments at z=10^8 and sigma^2
P8 = primes_upto(10**8).astype(np.float64); p = 1/P8; q = 1-p
k2 = (p*q).sum(); k3 = (p*q*(1-2*p)).sum(); k4 = (p*q*(1-6*p*q)).sum(); k6 = (p*q*(1-30*p*q+120*(p*q)**2)).sum()
check("sigma_z^2 at 10^8", k2, 2.72, 5e-3)
check("m4 at 10^8", 3 + k4/k2**2, 3.22, 5e-3)
check("m6 at 10^8", 15 + 15*k4/k2**2 + 10*k3**2/k2**3 + k6/k2**3, 20.7, 0.05)
# workshop table and T(x)
o8 = np.zeros(10**8 + 1, dtype=np.int8)
for pp in P8.astype(np.int64): o8[pp::pp] += 1
c1 = np.cumsum(o8[1:].astype(np.int64)); c2 = np.cumsum(o8[1:].astype(np.int64)**2)
for e, var_p, ll_p, coin_p in ((3,0.548,1.933,1.746),(4,0.700,2.220,2.031),(5,0.846,2.443,2.253),(6,0.981,2.626,2.435),(7,1.103,2.780,2.589),(8,1.214,2.913,2.723)):
    x = 10**e; m = c1[x-1]/x; v = c2[x-1]/x - m*m
    pp = P8[P8 <= x]
    check(f"variance of omega to 10^{e}", v, var_p, 5e-4)
    check(f"loglog 10^{e}", math.log(math.log(x)), ll_p, 5e-4)
    check(f"coins variance to 10^{e}", ((1/pp)*(1-1/pp)).sum(), coin_p, 5e-4)
x = 10**7; pp = P8[P8 <= x]; inv = 1/pp; ci = np.cumsum(inv); S1 = inv.sum()
idx = np.searchsorted(pp, x/pp, side="right")
T = float(np.sum(inv*(S1 - np.where(idx > 0, ci[np.maximum(idx-1, 0)], 0))))
check("S1(10^7)", S1, 3.041, 5e-4)
check("sum 1/p^2 to 10^7", (inv**2).sum(), 0.452, 5e-4)
check("T(10^7)", T, 1.467, 5e-4)
check("S1 - s2 - T", S1 - (inv**2).sum() - T, 1.122, 5e-4)
check("M - sum 1/p^2 - pi^2/6", 0.2614972128 - 0.4522474200 - math.pi**2/6, -1.836, 5e-4)
check("e^{e^3}", math.exp(math.e**3), 5.3e8, 5e6)
check("three-point m6", 2*(1/6)*27, 9, 0)
finish()
