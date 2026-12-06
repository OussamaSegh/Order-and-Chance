#!/usr/bin/env python3
"""Recompute the printed numbers of Chapter 10 (ch10-moments.tex, ra-moments.tex)."""
import math, numpy as np
from common import check, check_true, finish, primes_upto
from rs_zeta import Z
from fig_ch10_ratios import ratios, ak, G
g = 0.5772156649015329
# a_k
check("a_1 = 1", ak(1), 1, 1e-9)
check("a_2 = 6/pi^2", ak(2), 6 / math.pi ** 2, 1e-7)
def ak_real(k, P=10 ** 6):
    s = 0.0
    for p in primes_upto(P):
        u = 1 / p; c = 1.0; tot = 0.0
        for r in range(80):
            tot += c * c * u ** r; c *= (k + r) / (r + 1)
        s += k * k * math.log1p(-u) + math.log(tot)
    return math.exp(s)
check("a_{1/2} = 0.988", ak_real(0.5), 0.988, 5e-4)
# h_0 expansion: coefficient of u^2 is -k^2(k-1)^2/4
for k in [0.5, 1, 2, 3, 1.7]:
    u = 1e-4; c = 1.0; tot = 0.0
    for r in range(10):
        tot += c * c * u ** r; c *= (k + r) / (r + 1)
    h0 = (1 - u) ** (k * k) * tot
    check(f"h_0 u^2 coefficient, k={k}", (h0 - 1) / u ** 2, -k * k * (k - 1) ** 2 / 4, 2e-3 * max(1, k ** 4))
check("exp(-1/64 sum p^-2)", math.exp(-sum(p ** -2.0 for p in primes_upto(10 ** 6)) / 64), math.exp(-0.007), 3e-4)
# g_k
for k, gk in [(1, 1), (2, 2), (3, 42), (4, 24024)]:
    check(f"g_{k}", G(k + 1) ** 2 / G(2 * k + 1) * math.factorial(k * k), gk, 1e-6)
    check(f"G-ratio as prod j!/(j+k)!, k={k}", G(k + 1) ** 2 / G(2 * k + 1), math.prod(math.factorial(j) / math.factorial(j + k) for j in range(k)), 1e-12 * G(k + 1) ** 2 / G(2 * k + 1))
check("a_2/12 = 1/(2pi^2)", 6 / math.pi ** 2 / 12, 1 / (2 * math.pi ** 2), 1e-15)
# ex:ak generating function
u = 0.3
check("sum (r+1)^2 u^r = (1+u)/(1-u)^3", sum((r + 1) ** 2 * u ** r for r in range(200)), (1 + u) / (1 - u) ** 3, 1e-12)
# ex:lognormal numbers at T=10^6
L = math.log(1e6)
for k, pr in [(1, 0.07), (2, 3e-5), (3, 6e-11)]:
    check(f"(log 10^6)^(-k^2), k={k}", L ** (-k * k), pr, 0.35 * pr)
# lem:dk2 shape for k=2: sum d(n)^2/n over (log x)^4 bounded and positive
x = 10 ** 6
d = np.zeros(x + 1, dtype=np.int64)
for i in range(1, x + 1): d[i::i] += 1
S = np.sum(d[1:] ** 2 / np.arange(1, x + 1))
print("   sum_{n<=1e6} d(n)^2/n / (log x)^4 =", round(S / math.log(x) ** 4, 4), " (limit 1/(4 pi^2) =", round(1 / (4 * math.pi ** 2), 4), ")")
check_true("lem:dk2, k=2: ratio between 0.02 and 0.2 at x=1e6", 0.02 < S / math.log(x) ** 4 < 0.2)
# figure ch08-share at T=10^6
rng = np.random.default_rng(5); t = rng.uniform(1e6, 2e6, 400000); z = np.abs(Z(t))
for k, top1, top01 in [(1, .31, .07), (2, .77, .33), (3, .95, .60)]:
    w = np.sort(z ** (2 * k))[::-1]; tot = w.sum()
    check(f"share of top 1%, k={k}", w[:4000].sum() / tot, top1, 0.012)
    check(f"share of top 0.1%, k={k}", w[:400].sum() / tot, top01, 0.03)
# figure ch08-ratios at T=10^6, and k=1 against Theorem ingham
r = ratios(1e6, 400000, 7)
Lt = np.log(t / (2 * math.pi))
check("k=1 ratio 1.09 (Monte Carlo)", r[1], 1.09, 0.025)
check("theory: mean(L+2gamma)/mean(L)", np.mean(Lt + 2 * g) / np.mean(Lt), 1.09, 0.005)
check("log(t/2pi) ~ 12.4 on [1e6,2e6]", np.mean(Lt), 12.4, 0.05)
check("k=2 ratio about 2.5", r[2], 2.5, 0.12)
check("k=3 ratio about 45", r[3], 45, 4)
# ---- numbers added in the Volume-1-style rewrite ----
import cmath, mpmath as mp
from math import comb, factorial
ind = {}; a = 1
for j in range(6): ind[a] = j; a = a * 3 % 7
check_true("powers of 3 mod 7 are 1,3,2,6,4,5", [pow(3, j, 7) for j in range(6)] == [1, 3, 2, 6, 4, 5])
for N, vals, tot in [(3, [9, 4, 0, 1, 0, 4], 18), (10, [81, 4, 0, 1, 0, 4], 90)]:
    got = [abs(sum(cmath.exp(2j * math.pi * r * ind[n % 7] / 6) for n in range(1, N + 1) if n % 7)) ** 2 for r in range(6)]
    for r in range(6): check(f"|S_{r}({N})|^2 mod 7", got[r], vals[r], 1e-9)
    pairs = sum(1 for m in range(1, N + 1) for n in range(1, N + 1) if m % 7 and (m - n) % 7 == 0)
    check(f"6 * congruent pairs, N={N}", 6 * pairs, tot, 0)
ind5 = {1: 0, 2: 1, 4: 2, 3: 3}
got = [abs(sum(1j ** (r * ind5[n % 5]) for n in range(1, 7) if n % 5)) ** 2 for r in range(4)]
check("c10:ex:mod5 total 28", sum(got), 28, 1e-9)
# two poles at T=1000
T = 1000
for s_, dg, du, sm in [(0.55, 10.58, -5.47, 5.12), (0.52, 25.58, -19.64, 5.94), (0.51, 50.58, -44.32, 6.26)]:
    d = float(mp.zeta(2 * s_)); dual = float(mp.zeta(2 - 2 * s_)) * float(mp.quad(lambda t: (t / (2 * mp.pi)) ** (1 - 2 * s_), [T, 2 * T])) / T
    check(f"diagonal sigma={s_}", d, dg, 0.006); check(f"dual sigma={s_}", dual, du, 0.006); check(f"sum sigma={s_}", d + dual, sm, 0.006)
main1000 = (2 * T * math.log(2 * T / (2 * math.pi)) - 2 * T - (T * math.log(T / (2 * math.pi)) - T)) / T + 2 * g
check("main term per unit length on [1000,2000]", main1000, 6.611, 5e-4)
tt = np.linspace(1000, 2000, 2000001)
check("Riemann-Siegel average of |zeta|^2 on [1000,2000]", np.trapezoid(Z(tt) ** 2, tt) / 1000, 6.618, 1e-3)
check("long-sum guess on [1000,2000]", (2 * T * math.log(2 * T) - 2 * T - (T * math.log(T) - T)) / T + g, 7.87, 5e-3)
check("log 2pi - gamma", math.log(2 * math.pi) - g, 1.26, 5e-3)
# opening integral on [0,100]
mp.mp.dps = 15
I = float(mp.quad(lambda t: abs(mp.zeta(0.5 + 1j * t)) ** 2, mp.linspace(0, 100, 201)))
check("int_0^100 |zeta|^2", I, 295.6, 0.05)
check("T log(T/2pi)+(2gamma-1)T at 100", 100 * math.log(100 / (2 * math.pi)) + (2 * g - 1) * 100, 292.2, 0.05)
check("T log T at 100", 100 * math.log(100), 460.5, 0.05)
# tilt at T=10^6
v = 0.5 * math.log(math.log(1e6))
check("log 10^6", math.log(1e6), 13.82, 5e-3); check("v", v, 1.313, 5e-4)
for k, m, z in [(1, 2.63, 13.8), (2, 5.25, 191), (3, 7.88, 2637)]:
    check(f"tilt mean k={k}", 2 * k * v, m, 5e-3); check(f"e^(2kv) k={k}", math.exp(2 * k * v), z, 0.5)
check("6 sqrt v", 6 * math.sqrt(v), 6.87, 5e-3)
check("(log 10^6)^-9", math.log(1e6) ** -9, 6e-11, 0.6e-11)
# d(n)^2/n
for x, S0, r0 in [(10, 15.22, 0.54), (1000, 237.3, 0.104), (10 ** 6, 2083.0, 0.057)]:
    dd = np.zeros(x + 1, dtype=np.int64)
    for i in range(1, x + 1): dd[i::i] += 1
    Sx = float(np.sum(dd[1:] ** 2 / np.arange(1, x + 1)))
    check(f"sum d^2/n, x={x}", Sx, S0, 0.05); check(f"ratio to log^4, x={x}", Sx / math.log(x) ** 4, r0, 0.005)
check("1/(4pi^2)", 1 / (4 * math.pi ** 2), 0.0253, 5e-5)
# circle, KS exact, Barnes
for k, val in [(1, 2), (2, 6), (3, 20)]:
    check(f"E|1-e^(i theta)|^{2*k}", float(mp.quad(lambda th: (2 - 2 * mp.cos(th)) ** k, [0, 2 * mp.pi]) / (2 * mp.pi)), val, 1e-9)
    check(f"binom(2k,k) k={k}", comb(2 * k, k), val, 0)
def ks(n, m):
    p = 1.0
    for l in range(m):
        for i in range(1, m + 1): p *= (n + l + i) / (l + i)
    return p
check("KS n=2 m=1", ks(2, 1), 3, 1e-12); check("KS n=2 m=2", ks(2, 2), 20, 1e-12)
for k, ov in [(1, 1), (2, 12), (3, 8640), (4, 870912000)]:
    check(f"overshoot (k^2)!/g_k k={k}", G(2 * k + 1) / G(k + 1) ** 2, ov, 1e-6 * ov)
check("G(7)", G(7), 34560, 1e-6); check("G(9)", G(9), 125411328000, 1e-3)
check("c10:ex:smooth k=2 y=2", sum((r + 1) ** 2 * 2.0 ** -r for r in range(200)), 12, 1e-12)
# exercises ex:v15-10-1 and ex:v15-10-3
check("local factor of a_3 at 2", 0.5 ** 9 * sum(comb(r + 2, 2) ** 2 * 0.5 ** r for r in range(400)), 13 / 64, 1e-12)
_eg = math.exp(0.5772156649015329)
check("GHK matrix size, T=1e6, y=100", math.log(1e6) / (_eg * math.log(100)), 1.68, 5e-3)
check("GHK matrix size, T=1e6, y=1000", math.log(1e6) / (_eg * math.log(1000)), 1.12, 5e-3)
finish()
