#!/usr/bin/env python3
"""Volume 8, Chapter 14: the elementary factor bound, Stirling on vertical lines, the convexity exponent, M(1-e^-x) = -Gamma,
Mellin inversion for e^-x, the theta sum, the maximum of geometric levels (constant, wobble bound, numerical mean),
the Lambert series of d(n), |Gamma(iy)|^2, the doubly exponential example and the sine product."""
import mpmath as mp
from common import check, check_true, finish
mp.mp.dps = 30
# E_p bound
ok = True
for p in range(0, 5):
    E = lambda z: (1 - z)*mp.exp(sum(z**k/k for k in range(1, p + 1)))
    for r in (0.1, 0.5, 0.9, 1.0):
        for th in mp.linspace(0, 2*mp.pi, 25):
            z = r*mp.e**(1j*th); ok &= abs(1 - E(z)) <= abs(z)**(p + 1) + 1e-20
check_true("|1 - E_p(z)| <= |z|^(p+1) on |z| <= 1, p = 0..4", ok)
# Stirling on vertical lines
for sig in (-0.5, 0.25, 2.0):
    t = mp.mpf(200); check(f"|Gamma(sigma+it)| / (sqrt(2pi) t^(sigma-1/2) e^(-pi t/2)) at sigma = {sig}, t = 200", abs(mp.gamma(sig + 1j*t))/(mp.sqrt(2*mp.pi)*t**(sig - 0.5)*mp.e**(-mp.pi*t/2)), 1, 1e-2)
# convexity: zeta(1/2+it) / t^(1/4) stays bounded on a sample
vals = [abs(mp.zeta(0.5 + 1j*t))/t**0.25 for t in (100, 1000, 10000)]
check_true(f"|zeta(1/2+it)|/t^(1/4) bounded on samples: {[float(v) for v in vals]}", max(vals) < 3)
# M(1 - e^-x) = -Gamma(s) for -1 < sigma < 0
for s in (-0.5, -0.3 + 2j):
    check(f"M(1-e^-x)({s}) = -Gamma", abs(mp.quad(lambda x: (1 - mp.e**-x)*x**(s - 1), [0, 1, mp.inf]) + mp.gamma(s)), 0, 1e-9)
# Mellin inversion for e^-x at c = 1
x = mp.mpf("0.7")
inv = mp.quad(lambda tau: mp.gamma(1 + 1j*tau)*x**(-(1 + 1j*tau)), [-mp.inf, 0, mp.inf])/(2*mp.pi)
check("Mellin inversion recovers e^-0.7", abs(inv - mp.e**-x), 0, 1e-12)
# theta sum
for x in (0.1, 0.01):
    G = mp.nsum(lambda k: mp.e**(-k*k*x), [1, mp.inf])
    check(f"G({x}) - (1/2 sqrt(pi/x) - 1/2) = sqrt(pi/x) sum e^(-pi^2 k^2/x)", G - (mp.sqrt(mp.pi/x)/2 - mp.mpf(1)/2), mp.sqrt(mp.pi/x)*mp.nsum(lambda k: mp.e**(-mp.pi**2*k*k/x), [1, mp.inf]), 1e-25)
# maximum of geometric levels
c0 = mp.euler/mp.log(2) - mp.mpf(1)/2
check("gamma/ln2 - 1/2", c0, 0.3327, 1e-4)
yk = lambda k: 2*mp.pi*k/mp.log(2)
check("y_1 = 2 pi / ln 2", yk(1), 9.06, 5e-3)
bound = 2/mp.log(2)*mp.nsum(lambda k: mp.sqrt(mp.pi/(yk(k)*mp.sinh(mp.pi*yk(k)))), [1, mp.inf])
check_true(f"wobble bound {float(bound):.4g} < 1.6e-6", bound < 1.6e-6)
for y in (1.3, 9.06): check(f"|Gamma(iy)|^2 = pi/(y sinh pi y) at y = {y}", abs(mp.gamma(1j*y))**2, mp.pi/(y*mp.sinh(mp.pi*y)), 1e-25)
for x in (mp.mpf(10)**6, mp.mpf(3)*10**7):
    EH = mp.nsum(lambda k: 1 - mp.e**(-x*2**-k), [1, mp.inf])
    P = -2/mp.log(2)*mp.re(sum(mp.gamma(1j*yk(k))*mp.e**(-2j*mp.pi*k*mp.log(x, 2)) for k in range(1, 6)))
    check(f"E[H] at x = {float(x):.0e} equals log2 x + gamma/ln2 - 1/2 + P(log2 x)", EH, mp.log(x, 2) + c0 + P, 1e-15)
# Lambert series
for x in (mp.mpf("0.05"), mp.mpf("0.01")):
    L = mp.nsum(lambda k: 1/(mp.e**(k*x) - 1), [1, mp.inf])
    approx = (mp.log(1/x) + mp.euler)/x + mp.mpf(1)/4 - x/144
    check_true(f"Lambert series at x = {float(x)}: error {float(abs(L - approx)):.2e} is O(x^(3/2))", abs(L - approx) < x**1.5)
# exp(exp(-is))
s = mp.pi/2 + 3j; check("|exp(exp(-is))| on sigma = pi/2", abs(mp.e**(mp.e**(-1j*s))), 1, 1e-20)
check("|exp(exp(-i(it)))| = exp(e^t) at t = 2", abs(mp.e**(mp.e**(-1j*(2j)))), mp.e**(mp.e**2), 1e-15)
# sine product
z = mp.mpf("0.3"); check("sin(pi z) = pi z prod (1 - z^2/n^2)", mp.sin(mp.pi*z), mp.pi*z*mp.nprod(lambda n: 1 - z*z/n**2, [1, mp.inf]), 1e-15)
check("zeros of cos sqrt z at ((k+1/2) pi)^2", abs(mp.cos(mp.sqrt(((2 + 0.5)*mp.pi)**2))), 0, 1e-25)
# --- numbers added in the rewrite ---
check("winding-number example: residues -2/3, 2/3 give 4 pi i/3", mp.quad(lambda th: (lambda z: 1/(z*(z-1.5))*1j*z)(2*mp.e**(1j*th)), [0, 2*mp.pi]) - mp.quad(lambda th: (lambda z: 1/(z*(z-1.5))*1j*z)(mp.e**(1j*th)), [0, 2*mp.pi]), 4j*mp.pi/3, 1e-12)
for t, r in ((1, 0.99907), (2, 0.999998)):
    check(f"|Gamma(1/2+it)| / (sqrt(2pi) e^(-pi t/2)) at t = {t}", abs(mp.gamma(0.5 + 1j*t))/(mp.sqrt(2*mp.pi)*mp.e**(-mp.pi*t/2)), r, 1e-5)
check("|Gamma(1/2+10i)| = 3.78e-7", abs(mp.gamma(0.5 + 10j)), 3.78e-7, 1e-9)
check("|zeta(1/2+it)| at t = 108.985 (max on [100,110])", abs(mp.zeta(0.5 + 108.985j)), 5.19, 1e-2)
check("1 - E_1(0.1)", 1 - 0.9*mp.e**0.1, 0.00535, 1e-5); check("1 - E_2(0.1)", 1 - 0.9*mp.e**(0.1 + 0.005), 0.00036, 1e-5)
for N, v in ((10, 3.70), (100, 11.33), (1000, 35.70)):
    check(f"prod_(n<=N)(1+1/(2n)) at N = {N}", mp.nprod(lambda n: 1 + 1/(2*n), [1, N]), v, 5e-3)
for N, v in ((10, 0.85546), (100, 0.84655), (1000, 0.84561)):
    check(f"corrected product at N = {N}", mp.nprod(lambda n: (1 + 1/(2*n))*mp.e**(-1/(2*n)), [1, N]), v, 5e-5)
check("limit 2/(sqrt(pi) e^(gamma/2))", 2/(mp.sqrt(mp.pi)*mp.e**(mp.euler/2)), 0.84550, 5e-6)
for N, v in ((1, 0.75), (2, 0.70313), (5, 0.66618), (10, 0.65195), (100, 0.63821)):
    check(f"Wallis partial product N = {N}", mp.nprod(lambda n: 1 - 1/(4*n*n), [1, N]), v, 1e-5)
x = mp.mpf(0.5); check("Bernoulli check at x = 1/2", 1/(mp.e**x - 1), 1.5414941, 1e-7); check("four terms at 1/2", 1/x - 0.5 + x/12 - x**3/720, 1.5414931, 1e-7)
check("zeta(-3) = 1/120", mp.zeta(-3), mp.mpf(1)/120, 1e-25)
check("G(1) theta", mp.nsum(lambda k: mp.e**(-k*k), [1, mp.inf]), 0.3863186, 1e-7); check("remainder at x = 1", mp.sqrt(mp.pi)*mp.e**(-mp.pi**2), 0.0000917, 1e-7)
amp1 = 2/mp.log(2)*abs(mp.gamma(1j*yk(1))); amp2 = 2/mp.log(2)*abs(mp.gamma(1j*yk(2)))
check("amplitude of k = 1 term", amp1, 1.573e-6, 1e-9); check_true(f"k = 2 term {float(amp2):.2e} below 1e-12", amp2 < 1e-12)
check("E[H] at x = 10^6", mp.nsum(lambda k: 1 - mp.e**(-mp.mpf(10)**6*2**-k), [1, mp.inf]), 20.2643, 1e-4)
En = lambda n: mp.nsum(lambda k: 1 - (1 - mp.mpf(2)**-k)**n, [1, mp.inf])
Gp = lambda x: mp.nsum(lambda k: 1 - mp.e**(-x*mp.mpf(2)**-k), [1, mp.inf])
for n, e, g in ((1, 1, 0.8546), (2, 1.6667, 1.4867), (3, 2.1429, 1.9700), (10, 3.7256, 3.6547), (100, 6.98380, 6.97660), (1000, 10.29925, 10.29853)):
    check(f"E_{n}", En(n), e, 6e-5); check(f"G({n})", Gp(n), g, 6e-5)
    check_true(f"0 <= E_n - G(n) < 13/n at n = {n}", 0 <= En(n) - Gp(n) < mp.mpf(13)/n)
check("n(E_n - G(n)) at 1000 vs 1/(2 ln 2)", 1000*(En(1000) - Gp(1000)), 1/(2*mp.log(2)), 1e-3)
check("doubling-grid bound 64/3 + 3.5 < 25", sum(16*4**i*mp.e**(-2*2**i) for i in range(10)), 3.42, 1e-2)
check("E_4 = 263/105 by the alternating formula", En(4), sum((-1)**(j - 1)*mp.binomial(4, j)/(2**j - 1) for j in range(1, 5)), 1e-20)
check("E_4 = 263/105", En(4), mp.mpf(263)/105, 1e-20)
check("int_C(3) e^z/(z(z-2)) = pi i (e^2-1)", mp.quad(lambda th: (lambda z: mp.e**z/(z*(z - 2))*1j*z)(3*mp.e**(1j*th)), [0, 2*mp.pi]), 1j*mp.pi*(mp.e**2 - 1), 1e-10)
check("M(e^-x^2)(3) = sqrt(pi)/4", mp.quad(lambda x: x*x*mp.e**(-x*x), [0, mp.inf]), mp.sqrt(mp.pi)/4, 1e-20)
r = mp.mpf(2)**20; logM = sum(mp.log(1 + r/mp.mpf(2)**n) for n in range(200))
check_true(f"log M(2^20) = {float(logM):.1f} within O(log r) of 200 ln 2 = 138.6", abs(logM - 200*mp.log(2)) < 3*mp.log(r))
check("psi(10^6) quoted in the bridge", sum(mp.log(p)*int(mp.floor(mp.log(10**6)/mp.log(p) + 1e-12)) for p in __import__('sympy').primerange(2, 10**6 + 1)), 999586.6, 0.1)
# round 2 additions
import numpy as _np
for T, v in ((1000, 9.04), (10000, 5.96)):
    m = max(abs(mp.zeta(0.5 + 1j*t)) for t in _np.arange(T, T + 10.0001, 0.005))
    check(f"max |zeta(1/2+it)| on [{T},{T+10}]", m, v, 1e-2)
check_true("hand certificate: pi^2/ln2 > 7117/500", mp.pi**2/mp.log(2) > mp.mpf(7117)/500)
check_true("hand certificate: truncated exp sum > 50000000/33", mp.fsum([(mp.mpf(7117)/500)**j/mp.factorial(j) for j in range(70)]) > mp.mpf(50000000)/33)
q_ = mp.mpf(33)/50000000
check_true("hand certificate: bound with q < 33/5e7 is below 1.6e-6", 2*q_/(mp.mpf(83)/100*(1 - q_)*mp.sqrt(1 - q_**4)) < mp.mpf(1.6e-6))
# round 3: residues of Gamma(s) x^{-s} at s=-k rebuild e^{-x}
for _k in range(5):
    _res = mp.limit(lambda s: (s + _k)*mp.gamma(s), -_k)
    check(f"Res Gamma at -{_k} = (-1)^k/k!", _res, (-1)**_k/mp.factorial(_k), 1e-8)
finish()
