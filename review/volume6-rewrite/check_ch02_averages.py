#!/usr/bin/env python3
"""Chapter 2 (Arithmetic Functions on Average): every printed number that the page does not prove."""
import math
import numpy as np
from mpmath import mp, zeta, findroot, diff, mpf
from common import *
mp.dps = 25
N = 10**6

# divisor counts up to 10^6
tau = np.zeros(N + 1, dtype=np.int32)
for d in range(1, N + 1): tau[d::d] += 1
check("tau(720720)", int(tau[720720]), 240, 0)
check("mean of tau, n<=10^6 (formula)", math.log(N) + 2 * GAMMA - 1, 13.97, 6e-3)
check("mean of tau, n<=10^6 (exact)", tau[1:].mean(), 13.97, 6e-3)
check("median of tau", float(np.median(tau[1:])), 8, 0)
check("share with tau>=14", float((tau[1:] >= 14).mean()), 0.34, 5e-3)
check("(log 10^6)^log 2", math.log(N) ** math.log(2), 6.2, 0.05)

# Figure 2.1: coprime pairs in [1,24]^2
vis = sum(1 for a in range(1, 25) for b in range(1, 25) if math.gcd(a, b) == 1)
check("coprime pairs in 24x24", vis, 359, 0)
check("proportion", vis / 576, 0.623, 5e-4)
check("6/pi^2", 6 / math.pi**2, 0.6079, 1e-4)

# three-fold divisor function: constant term of P_3 (Stieltjes gamma_1 = -0.0728158...)
g1 = float(mp.stieltjes(1))
check("constant term of P_3", 3 * GAMMA**2 - 3 * GAMMA - 3 * g1 + 1, 0.4863, 1e-4)
# divisor problem remark
check("131/416", 131 / 416, 0.3149, 1e-4)
check("Cramer's constant", float(zeta(1.5)**4 / zeta(3) / (6 * mp.pi**2)), 0.6543, 1e-4)
check("x^(1/4) at 400", 400**0.25, 4.5, 0.05); check("x^(1/4) at 1600", 1600**0.25, 6.3, 0.05)
cs = np.cumsum(tau[1:401 * 4].astype(np.int64))
D = lambda x: int(cs[x - 1]) - x * math.log(x) - (2 * GAMMA - 1) * x
rms = math.sqrt(np.mean([(D(x) / x**0.25) ** 2 for x in range(400, 1601)]))
check_true(f"rms of Delta/x^(1/4) on [400,1600] is close to 1 (computed {rms:.3f}; Cramer predicts sqrt(c*3/2)... order 1)", 0.5 < rms < 1.5)

# Exercises
check("zeta(2)zeta(3)/zeta(6)", float(zeta(2) * zeta(3) / zeta(6)), 1.9435, 1e-4)
phi = np.arange(N + 1, dtype=np.int64)
for p in primes_upto(N).tolist(): phi[p::p] -= phi[p::p] // p
n = np.arange(1, N + 1)
check("mean of n/phi(n), n<=10^6", float((n / phi[1:]).mean()), 1.94358, 2e-5)
check("mean of phi(n)/n", float((phi[1:] / n).mean()), 0.608, 5e-4)
check("1/zeta(3)", float(1 / zeta(3)), 0.8319, 1e-4)
mu = np.ones(1001, dtype=np.int64)
for p in primes_upto(1000).tolist():
    mu[p::p] *= -1; mu[p * p::p * p] = 0
for k, got, lim in ((2, 0.60838, 0.60793), (3, 0.83205, 0.83191), (4, 0.92399, 0.92394)):
    Ck = sum(int(mu[d]) * (1000 // d) ** k for d in range(1, 1001))
    check(f"C_{k}(1000)/1000^{k}", Ck / 1000**k, got, 6e-6)
    check(f"1/zeta({k})", float(1 / zeta(k)), lim, 6e-6)
r = 1000
Nr = sum(2 * math.isqrt(r * r - a * a) + 1 for a in range(-r, r + 1))
check("N(1000) - pi 10^6", Nr - math.pi * r * r, -43.65, 6e-3)
check("bound pi(sqrt2 r + 1/2)", math.pi * (math.sqrt(2) * r + 0.5), 4444, 1)
zp = float(diff(zeta, 2) / zeta(2))
check("C for 2^omega", 6 / math.pi**2 * (2 * GAMMA - 1 - 2 * zp), 0.7869, 1e-4)
check("tau(12)^2 = 36", int(tau[12])**2, 36, 0)
check_true("tau(n) <= sqrt(3n) with equality only at 12", all((tau[m]**2 < 3 * m) or m == 12 for m in range(1, N + 1)) and tau[12]**2 == 36)
check("720720 = 2^4 3^2 5 7 11 13", 2**4 * 3**2 * 5 * 7 * 11 * 13, 720720, 0)
# phi(n)/n: proportion with phi(n) <= n/2
check("share with phi(n)<=n/2", float((2 * phi[1:] <= n).mean()), 0.511, 1e-3)
check("phi(105)", int(phi[105]), 48, 0)
# ordered factorisations
rho = float(findroot(lambda s: zeta(s) - 2, 1.7))
check("rho", rho, 1.7286, 1e-4)
H = [0, 1] + [0] * 2000
for m in range(2, 2002): H[m] = sum(H[d] for d in range(1, m) if m % d == 0)
check("H(12)", H[12], 8, 0)
check_true("H(p^a) = 2^(a-1)", all(H[2**a] == 2**(a - 1) for a in range(1, 11)))
check_true("Fubini numbers 1,3,13,75", [H[2], H[6], H[30], H[210]] == [1, 3, 13, 75])
check_true("H(n) <= n^rho for n<=2001", all(H[m] <= m**rho for m in range(1, 2002)))
check("Kalmar's constant", float(-1 / (rho * diff(zeta, rho))), 0.3181, 1e-4)
# remainders on average
check("1 - pi^2/12", 1 - math.pi**2 / 12, 0.1775, 1e-4)
Nn = 10**5
check_true("sum (N mod n) ~ (1-pi^2/12) N^2 at N=10^5", abs(sum(Nn % k for k in range(1, Nn + 1)) / Nn**2 - (1 - math.pi**2 / 12)) < 1e-4)
check_true("sum {x/n} ~ (1-gamma) x at x=10^5", abs(sum((Nn % k) / k for k in range(1, Nn + 1)) / Nn - (1 - GAMMA)) < 1e-3)
# radical
P = primes_upto(10**7).astype(float)
C = float(np.prod(1 - 1 / (P * (P + 1))))
check("C = prod(1-1/(p(p+1)))", C, 0.70444, 1e-5)
M7 = 10**7
rad = np.ones(M7 + 1, dtype=np.int64)
for p in primes_upto(M7).tolist(): rad[p::p] *= p
check("2/x^2 sum rad(n), x=10^7", 2 * float(rad[1:].sum()) / M7**2, 0.704446, 2e-6)
check("C to six places", C, 0.704442, 2e-6)
check("zeta(3/2)", float(zeta(1.5)), 2.612, 1e-3)
# ---- numbers added in the rewrite ----
check("sum tau(n), n<=10", int(tau[1:11].sum()), 27, 0)
sqf = np.ones(N + 2, dtype=bool); sqf[0] = False
for q in primes_upto(1001).tolist(): sqf[q * q::q * q] = False
check("Q(100)", int(sqf[1:101].sum()), 61, 0)
check("Q(100) by formula", sum(int(mu[k]) * (100 // (k * k)) for k in range(1, 11)), 61, 0)
check("600/pi^2", 600 / math.pi**2, 60.79, 5e-3)
check("phi sum to 10", int(phi[1:11].sum()), 32, 0)
check("300/pi^2", 300 / math.pi**2, 30.40, 5e-3)
check("16/25", 16 / 25, 0.640, 0)
check("mean of g on a period of 6", (1 + 1/2 + 2/3 + 1/2 + 1 + 1/3) / 6, 2 / 3, 1e-12)
check("mean phi(n)/n to 1000", float((phi[1:1001] / n[:1000]).mean()), 0.6082, 5e-5)
check("min phi(n)/n, n<=200", float((phi[1:201] / n[:200]).min()), 0.27, 5e-3)
check("hyperbola 5 columns at 30", sum(30 // d for d in range(1, 6)), 68, 0)
check("sum_{k<=30} tau(k)", int(tau[1:31].sum()), 111, 0)
t3 = lambda m: sum(int(tau[d]) for d in range(1, m + 1) if m % d == 0)
check("tau_3(12)", t3(12), 18, 0)
check("sum tau_3 to 30", sum(t3(m) for m in range(1, 31)), 276, 0)
check("tau_3 main terms at 30", 0.5 * 30 * math.log(30)**2 + (3 * GAMMA - 1) * 30 * math.log(30), 248.18, 5e-3)
share = lambda k: float((tau[1:] == k).mean())
check("share tau<=8", float((tau[1:] <= 8).mean()), 0.557, 5e-4)
check_true("tallest bars at 8,4,16,12 in that order", share(8) > share(4) > share(16) > share(12) > max(share(k) for k in range(1, 49) if k not in (4, 8, 12, 16)))
G = lambda x: sum(int(phi[d]) * (x // d)**2 for d in range(1, x + 1))
check("sum of gcds to 10, direct", sum(math.gcd(a, b) for a in range(1, 11) for b in range(1, 11)), 189, 0)
check("sum of gcds to 10, formula", G(10), 189, 0)
check("coprime pairs to 10", sum(1 for a in range(1, 11) for b in range(1, 11) if math.gcd(a, b) == 1), 63, 0)
check("avg gcd 100", G(100) / 100**2, 3.11, 5e-3)
check("avg gcd 1000", G(1000) / 1000**2, 4.45, 5e-3)
check("6/pi^2 log 1000", 6 / math.pi**2 * math.log(1000), 4.20, 5e-3)
check("gap avg gcd at 10^4", G(10**4) / 1e8 - 6 / math.pi**2 * math.log(1e4), 0.24, 0.01)
check("6/pi^2", 6 / math.pi**2, 0.61, 5e-3)
check("sum gcd(a,12)", sum(math.gcd(a, 12) for a in range(1, 13)), 40, 0)
check("sum gcd(a,6)/6", sum(math.gcd(a, 6) for a in range(1, 7)) / 6, 2.5, 0)
check("primes = 1 mod 4 up to 1000", int(sum(1 for q in primes_upto(1000).tolist() if q % 4 == 1)), 80, 0)
check("primes = 3 mod 4 up to 1000", int(sum(1 for q in primes_upto(1000).tolist() if q % 4 == 3)), 87, 0)
cubefree = np.ones(N + 1, dtype=bool)
for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97):
    cubefree[q**3::q**3] = False
check("cube-free to 100", int(cubefree[1:101].sum()), 85, 0)
check("cube-free share to 10^6", float(cubefree[1:].mean()), 0.83191, 5e-6)
check("83.2", 100 / float(zeta(3)), 83.2, 0.05)
both = int((sqf[1:N] & sqf[2:N + 1]).sum())
check("consecutive squarefree to 10^6", both, 322619, 0)
Pp = primes_upto(N).astype(float)
check("prod(1-2/p^2)", float(np.prod(1 - 2 / Pp**2)), 0.3226, 5e-5)
check("(6/pi^2)^2", (6 / math.pi**2)**2, 0.3696, 5e-5)
finish()
