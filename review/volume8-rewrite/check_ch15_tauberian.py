#!/usr/bin/env python3
r"""Volume 8, Chapter 15: Ces\`aro means of the Abel-not-Ces\`aro example, Karamata on powers, the Fejer pair, the trapezoid,
the sinc bound 2/pi, the Landau-Ramanujan constant, the partition bound, quicksort (exact formula, monotonicity, the
million-item numbers), the oscillating example of Wiener-Ikehara, Wiener on Z, and Tauber's age."""
from math import pi, sqrt, log, lgamma, gamma, sin, cos, isclose
import numpy as np
from scipy.integrate import quad
from sympy import primerange
from common import check, check_true, finish
a = [(-1)**n*(n + 1) for n in range(2000)]; s = np.cumsum(a); sig = np.cumsum(s)/np.arange(1, 2001)
check("sigma_{2m} -> 1/2 (m = 999)", sig[1998], 0.5, 1e-3); check("sigma_{2m+1} = 0", abs(sig[1999]), 0, 0)
for rho in (0.5, 2.0):
    for k in (0, 3): check(f"I(y^{k}) = (k+1)^-rho for rho = {rho}", quad(lambda v: np.exp(-(k + 1)*v)*v**(rho - 1), 0, np.inf)[0]/gamma(rho), (k + 1)**-rho, 1e-8)
F = lambda x: (np.sinc(x))**2
for xi in (0.0, 0.3, 0.8, 1.5):
    check(f"Fejer transform at {xi} = (1-|xi|)_+", quad(lambda x: F(x)*np.cos(2*pi*x*xi), -400, 400, limit=4000)[0], max(0, 1 - abs(xi)), 3e-3)
Lam = lambda x: max(0.0, 1 - abs(x))
check_true("2 Lambda(xi/2) - Lambda(xi) is the trapezoid", all(isclose(2*Lam(x/2) - Lam(x), 1 if abs(x) <= 1 else (2 - abs(x) if abs(x) <= 2 else 0), abs_tol=1e-12) for x in np.linspace(-3, 3, 121)))
check_true("sin(pi x)/(pi x) >= 2/pi on |x| <= 1/2", min(np.sinc(np.linspace(-0.5, 0.5, 1001))) >= 2/pi - 1e-12)
P = 1.0
for q in primerange(3, 10**7):
    if q % 4 == 3: P *= 1/(1 - q**-2)
check("Landau-Ramanujan K = (1/sqrt2) prod (1-q^-2)^(-1/2)", sqrt(P/2), 0.7642236535, 1e-7)
check("(pi/4) * 2 * P(1) = pi K^2", pi/4*2*P, pi*(sqrt(P/2))**2, 1e-12)
check("Gamma(3/2) = sqrt(pi)/2", gamma(1.5), sqrt(pi)/2, 1e-15)
pp = [1] + [0]*300
for part in range(1, 301):
    for m in range(part, 301): pp[m] += pp[m - part]
check_true("log p(n) <= pi sqrt(2n/3) for n = 1..300", all(log(pp[n]) <= pi*sqrt(2*n/3) for n in range(1, 301)))
C = [0.0]
for n in range(1, 60): C.append(n - 1 + 2/n*sum(C))
H = lambda n: sum(1/k for k in range(1, n + 1))
check_true("C_n = 2(n+1)H_n - 4n for n < 60", all(abs(C[n] - (2*(n + 1)*H(n) - 4*n)) < 1e-9 for n in range(60)))
check_true("C_n non-decreasing", all(C[n + 1] >= C[n] for n in range(59)))
n = 10**6; Hn = log(n) + 0.5772156649 + 1/(2*n)
check("C_(10^6)", 2*(n + 1)*Hn - 4*n, 2.48e7, 2e5); check("log2(10^6!)", lgamma(n + 1)/log(2), 1.85e7, 1e5)
check("2 ln 2", 2*log(2), 1.39, 5e-3)
# 1 + cos(log n): partial sums over x near peaks and troughs
for target, val in ((2*pi*2 + pi/4, 1 + 1/sqrt(2)), (2*pi*2 + pi/4 + pi, 1 - 1/sqrt(2))):
    x = int(np.exp(target))
    k = np.arange(1, x + 1, dtype=float); A = (1 + np.cos(np.log(k))).sum()
    check(f"(1/x) sum_(n<=x) (1+cos log n) at log x = {target:.3f}", A/x, val, 1e-3)
check("1 - 1/sqrt 2", 1 - 1/sqrt(2), 0.29, 5e-3)
check_true("|2 + e^(it)|/3 > 0 everywhere", min(abs(2 + np.exp(1j*np.linspace(0, 2*pi, 1000)))/3) > 0.3)
check("Tauber's age in June 1942 (born 5 November 1866)", 1942 - 1866 - 1, 75, 0)
# --- numbers added in the rewrite ---
check("Grandi at x = 0.9", 1/1.9, 0.526, 5e-4); check("Grandi at x = 0.99", 1/1.99, 0.5025, 5e-5)
for N, v in ((10, 0.096), (100, 0.634), (1000, 0.99996)): check(f"Abel mass on n < {N} at x = 0.99", 1 - 0.99**N, v, 5e-4 if N < 1000 else 5e-6)
aa = lambda n: (-1)**n/(n + 1)**2
sN = sum(aa(n) for n in range(101)); fx = sum(aa(n)*0.99**n for n in range(20000))
check("s_100", sN, 0.822516, 1e-6); check("f(0.99)", fx, 0.823764, 1e-6); check("pi^2/12", pi**2/12, 0.822467, 1e-6)
check("mu_100", sum(n*abs(aa(n)) for n in range(1, 101))/100, 0.0356, 1e-4); check("eta_100", 101/102**2, 0.0097, 1e-4)
for x, v in ((0.9, 0.7132), (0.99, 0.6951), (0.999, 0.6933)): check(f"log(1+x)/x at {x}", log(1 + x)/x, v, 1e-4)
w = lambda t: np.exp(-t)/(1 - np.exp(-t))**2
check("omega(0.01)", w(0.01), 9999.92, 1e-2); check("omega(2t)/omega(t)", w(0.02)/w(0.01), 0.249994, 1e-6); check("omega(3t)/omega(t)", w(0.03)/w(0.01), 0.111104, 1e-6)
check("|Gaussian transform at 1| = e^-pi", np.exp(-pi), 0.0432, 1e-4)
M = 10**6
from sympy import primerange as _pr
lam = np.zeros(M + 1)
for p in _pr(2, M + 1):
    q = p
    while q <= M: lam[q] = log(p); q *= p
psi = np.cumsum(lam)
for x, v in ((10, 0.783), (100, 0.940), (1000, 0.997), (10**4, 1.0013), (10**5, 1.00052), (10**6, 0.99959)): check(f"psi(x)/x at {x}", psi[x]/x, v, 6e-4 if x < 10**4 else 6e-5)
check("psi(10^6)", psi[M], 999586.6, 0.05)
b = np.zeros(M + 1, dtype=bool); r = int(sqrt(M)) + 1
for i in range(r):
    for j in range(i, r):
        n = i*i + j*j
        if 1 <= n <= M: b[n] = True
B = np.cumsum(b); K = 0.7642236535892206
check("sums of two squares up to 50", int(B[50]), 24, 0); check_true("21 missing, 45 present", (not b[21]) and b[45])
for x, v in ((100, 43), (10**4, 2749), (10**6, 216341)): check(f"B({x})", int(B[x]), v, 0)
check("K 10^6/sqrt(log 10^6)", K*M/sqrt(log(M)), 205607, 1)
Wt = np.cumsum(np.where(b, 1.0/np.maximum(np.arange(M + 1), 1), 0.0))
for x, v in ((10, 0.986), (100, 0.973), (10**6, 0.993)): check(f"weighted ratio at {x}", Wt[x]/(2*K*sqrt(log(x))), v, 1e-3)
check("weighted sum at 10^6", Wt[M], 5.642, 1e-3); check("2K sqrt(log 10^6)", 2*K*sqrt(log(M)), 5.681, 1e-3)
check("forward error 0.003 * 2^20", 0.003*2**20, 3145.7, 0.1)
check("backward inverse coefficients sum to 1", sum((-1)**(k - 1)*3/2**k for k in range(1, 80)), 1, 1e-12)
xs = np.random.default_rng(1).uniform(-1, 1, 400); ys = (xs + 2*np.roll(xs, 1))/3
n0 = 100; rec = sum((-1)**(k - 1)*3/2**k*ys[n0 + k] for k in range(1, 60))
check("backward formula recovers x_n", rec, xs[n0], 1e-12)
check_true("three-term average blind to cos(2 pi n/3)", all(abs(sum(cos(2*pi*m/3) for m in (n - 1, n, n + 1))) < 1e-12 for n in range(10)))
check_true("sum_(n<=N) (-1)^n n^2 = (-1)^N N(N+1)/2", all(sum((-1)**n*n*n for n in range(1, N + 1)) == (-1)**N*N*(N + 1)//2 for N in range(1, 50)))
bk = {k: -1.5*(-0.5)**k for k in range(0, 80)}; bk.update({-m: 6*(-1)**(m - 1)*2.0**-m for m in range(1, 80)})
a = {0: 2/9, 1: 5/9, 2: 2/9}
conv = lambda n: sum(a[j]*bk.get(n - j, 0) for j in a)
check_true("two-sided inverse: a*b = delta_0", all(abs(conv(n) - (1 if n == 0 else 0)) < 1e-12 for n in range(-20, 21)))
check("two-sided inverse sums to 1", sum(bk.values()), 1, 1e-12)
check_true("(-2)^n is killed by 2,5,2", all(2*(-2)**n + 5*(-2)**(n - 1) + 2*(-2)**(n - 2) == 0 for n in range(2, 30)))
check("zeta(2) - 1", pi**2/6 - 1, 0.645, 5e-4)
# round 2 additions
check("cosine example: amplitude |1/(1+i)|", abs(1/(1 + 1j)), 1/2**0.5, 1e-12)
check("workshop: x_20 change 0.003*2^20 > 3000", 0.003*2**20, 3145.728, 1e-6)
check("workshop: backward coefficients sum", sum((-1)**(k - 1)*3/2**k for k in range(1, 80)), 1, 1e-12)
check("workshop: backward coefficients absolute sum", sum(3/2**k for k in range(1, 80)), 3, 1e-12)
finish()
