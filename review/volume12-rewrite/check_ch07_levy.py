"""Chapter 7 numbers: half-stable subordinator, gamma subordinator, excursion counts."""
import mpmath as mp
from common import check, check_true, finish

lam = mp.mpf('1.7')
# int_0^inf (1-e^{-lam x}) x^{-3/2} dx = 2 sqrt(pi lam)
I = mp.quad(lambda x: (1 - mp.e**(-lam*x)) * x**mp.mpf(-1.5), [0, 1, mp.inf])
check("int (1-e^{-lx}) x^{-3/2}", I, 2*mp.sqrt(mp.pi*lam), 1e-7)
# Phi(lam) = sqrt(2 lam) with Pi = dx/(sqrt(2pi) x^{3/2})
check("Laplace exponent", I/mp.sqrt(2*mp.pi), mp.sqrt(2*lam), 1e-7)
# Pi(]x,inf[) = sqrt(2/(pi x))
x = mp.mpf('0.3')
tail = mp.quad(lambda y: 1/(mp.sqrt(2*mp.pi)*y**mp.mpf(1.5)), [x, mp.inf])
check("tail of Pi", tail, mp.sqrt(2/(mp.pi*x)), 1e-7)
# E e^{-lam T_a} = e^{-a sqrt(2 lam)}: hitting density a/sqrt(2 pi t^3) e^{-a^2/2t}
a = mp.mpf('0.8')
L = mp.quad(lambda t: a/mp.sqrt(2*mp.pi*t**3)*mp.e**(-a*a/(2*t) - lam*t), [0, 1, mp.inf])
check("Laplace of T_a", L, mp.e**(-a*mp.sqrt(2*lam)), 1e-7)
# Gamma subordinator: int (1-e^{-lam x}) e^{-x}/x dx = log(1+lam)
G = mp.quad(lambda y: (1 - mp.e**(-lam*y))*mp.e**(-y)/y, [0, 1, mp.inf])
check("gamma Laplace exponent", G, mp.log(1+lam), 1e-7)
# Poisson process triple: psi = i lam xi + lam(e^{i xi}-1-i xi) = lam(e^{i xi}-1)
xi = mp.mpf('0.9'); r = mp.mpf(2)
psi = 1j*r*xi + r*(mp.e**(1j*xi) - 1 - 1j*xi)
check("Poisson exponent", abs(psi - r*(mp.e**(1j*xi)-1)), 0, 1e-7)
# E J^beta finite iff beta<1/2: P(J>x) ~ sqrt(2/pi) x^{-1/2}
X = mp.mpf(10)**8
check("tail of J", (1-mp.e**(-mp.sqrt(2/(mp.pi*X))))*mp.sqrt(X), mp.sqrt(2/mp.pi), tol=1e-3)

# ---- numbers added in the Volume 1 style rewrite ----
import sympy as sp
t, s_, x_, u_ = sp.symbols('t s x u', positive=True)
# opening: E N_t^2 = 2t+4t^2 for Poisson rate 2; slopes 1 and 2 at 0
k = sp.symbols('k', integer=True, nonnegative=True)
EN2 = sp.summation(k**2*sp.exp(-2*t)*(2*t)**k/sp.factorial(k), (k, 0, sp.oo))
check_true("E N_t^2 = 2t+4t^2", sp.simplify(EN2 - (2*t + 4*t**2)) == 0)
check_true("Dynkin identity int_0^t 2(4s+1) ds = 4t^2+2t", sp.simplify(sp.integrate(2*(4*s_+1), (s_, 0, t)) - (4*t**2+2*t)) == 0)
# lamp: P_t = exp(tQ), rates 1 and 2
Q = sp.Matrix([[-1, 1], [2, -2]])
Pt = sp.simplify((Q*t).exp())
check_true("lamp P_t", sp.simplify(Pt - sp.Matrix([[sp.Rational(2,3)+sp.exp(-3*t)/3, sp.Rational(1,3)-sp.exp(-3*t)/3],
                                                  [sp.Rational(2,3)-2*sp.exp(-3*t)/3, sp.Rational(1,3)+2*sp.exp(-3*t)/3]])) == sp.zeros(2))
# lamp exercise: Q^2 = -(a+b) Q and e^{tQ} = I + (1-e^{-(a+b)t})/(a+b) Q
a, b = sp.symbols('alpha beta', positive=True)
Qg = sp.Matrix([[-a, a], [b, -b]])
check_true("Q^2 = -(a+b)Q", sp.simplify(Qg**2 + (a+b)*Qg) == sp.zeros(2))
E = sp.eye(2) + (1-sp.exp(-(a+b)*t))/(a+b)*Qg
check_true("e^{tQ} solves P'=PQ, P(0)=I", sp.simplify(E.diff(t) - E*Qg) == sp.zeros(2) and E.subs(t, 0) == sp.eye(2))
# heat on a bump: d/dt P_t f at 0 = f''/2, and P_t f = (1+t)^{-1/2} exp(-x^2/(2(1+t)))
Ptf = (1+t)**sp.Rational(-1,2)*sp.exp(-x_**2/(2*(1+t)))
check_true("heat equation for P_t f", sp.simplify(Ptf.diff(t) - Ptf.diff(x_, 2)/2) == 0)
for tv, pk in [(0.5, 0.82), (2, 0.58), (8, 0.33)]:
    check(f"peak at t={tv}", (1+tv)**-0.5, pk, 0.005)
# rectangle: P(N(A)=1,N(B)=0) = 2 e^{-6}
check("rectangle joint", 6*mp.e**-6/3, 2*mp.e**-6, 1e-15)
# positions: mean 3/2, variance 1
check("positions mean", 3*mp.mpf(1)/2, 1.5, 1e-12)
check("positions variance", mp.mpf(3)/12 + mp.mpf(3)/4, 1, 1e-12)
# small jumps: 2(eps^{-1/2}-1) and 2(1-sqrt eps)
for e, m1, m2 in [(0.01, 18, 1.8), (0.0001, 198, 1.98)]:
    check(f"count/mean at eps={e}", 2*(e**-0.5-1), m1, 1e-9)
    check(f"total at eps={e}", 2*(1-e**0.5), m2, 1e-9)
# Poisson-clock walk: P(X_1=0) = e^{-2} sum 1/(k!)^2 = e^{-2} I_0(2)
p0 = mp.e**-2*mp.nsum(lambda j: 1/mp.factorial(j)**2, [0, mp.inf])
check("P(X_1=0)", p0, 0.3085, 5e-5)
check("P(X_1=0) = e^-2 I_0(2)", p0, mp.e**-2*mp.besseli(0, 2), 1e-12)
# clock example: X_t = t/2 + N_t has b = 3/2, d = 1/2
xi = mp.mpf('0.7')
lhs = 1j*xi/2 + (mp.e**(1j*xi)-1)
rhs = 1.5j*xi + (mp.e**(1j*xi)-1-1j*xi)
check("clock triple b=3/2", abs(lhs-rhs), 0, 1e-12)
# excursion counts sqrt(2/(pi x)) at x = 1, 0.01, 1e-4
for xv, pr in [(1, 0.80), (0.01, 8.0), (1e-4, 80)]:
    check(f"excursion count x={xv}", mp.sqrt(2/(mp.pi*xv)), pr, 0.005*pr)
# workshop: walk tail binom(2m,m)/4^m, ratios, n=48
from math import comb
tails = [mp.mpf(comb(2*m, m))/4**m for m in range(1, 5)]
check_true("walk tails 1/2,3/8,5/16,35/128", tails == [mp.mpf(1)/2, mp.mpf(3)/8, mp.mpf(5)/16, mp.mpf(35)/128])
# brute-force the tails by enumeration
import itertools
for m in (1, 2, 3, 4):
    n = 2*m; c = 0
    for steps in itertools.product((1, -1), repeat=n):
        pos = 0; ok = True
        for st in steps:
            pos += st
            if pos >= 1: ok = False; break
        c += ok
    check(f"walk tail P(tau>{n}) by enumeration", mp.mpf(c)/2**n, tails[m-1], 1e-15)
check("walk tail n=48", mp.mpf(comb(48, 24))/4**24, 0.1146, 5e-5)
check("sqrt(2/(pi 48))", mp.sqrt(2/(mp.pi*48)), 0.1152, 5e-5)
# workshop scaling: density k y^{-3/2} gives Phi = 2k sqrt(pi lam); k = 1/sqrt(2 pi)
kk = 1/mp.sqrt(2*mp.pi)
check("k from Phi", 2*kk*mp.sqrt(mp.pi*lam), mp.sqrt(2*lam), 1e-12)
# mission: int (1-e^{-lam x}) alpha x^{-1-alpha} dx = Gamma(1-alpha) lam^alpha
al = mp.mpf('0.3')
I2 = lam*mp.quad(lambda y: mp.e**(-lam*y)*y**(-al), [0, 1, mp.inf])  # after integrating by parts (boundary terms vanish)
check("stable subordinator constant", I2, mp.gamma(1-al)*lam**al, 1e-6)
check("alpha=1/2 density constant", sp.sqrt(2)/(2*sp.sqrt(sp.pi)), 1/mp.sqrt(2*mp.pi), 1e-12)
# exit-time exercise with drift: mu E tau = E X_tau, a = b = 1 gives tanh(mu)/mu
mu_ = sp.symbols('mu', positive=True)
pd = (sp.exp(2*mu_) - 1)/(sp.exp(2*mu_) - sp.exp(-2*mu_))   # Exercise driftruin with a = b = 1
check_true("drift exit p = 1/(1+e^{-2mu})", sp.simplify(pd - 1/(1 + sp.exp(-2*mu_))) == 0)
check_true("drift exit E X_tau = tanh mu", sp.simplify((2*pd - 1 - sp.tanh(mu_)).rewrite(sp.exp)) == 0)
check("drift exit E tau at mu=1", mp.tanh(1), 0.76, 0.005)
check("drift exit E tau at mu=1 (solution)", mp.tanh(1), 0.762, 0.0005)
check_true("drift exit limit mu->0 is 1", sp.limit(sp.tanh(mu_)/mu_, mu_, 0) == 1)
# Monte Carlo of E tau for mu = 1 on ]-1,1[ (Euler, small step)
import numpy as _np
_rng = _np.random.default_rng(7); _n = 20000; _h = 1e-3
_x = _np.zeros(_n); _t = _np.zeros(_n); _alive = _np.ones(_n, bool)
while _alive.any():
    k = _alive.sum()
    _x[_alive] += _h + _np.sqrt(_h)*_rng.standard_normal(k); _t[_alive] += _h
    _alive &= _np.abs(_x) < 1
check("drift exit E tau by simulation", _t.mean(), float(mp.tanh(1)), 0.03)
# negative binomial exercise
ss = mp.mpf('0.37'); tt = mp.mpf('1.3')
check("E s^Y_t", mp.quad(lambda g: mp.e**(-(1-ss)*g)*g**(tt-1)*mp.e**(-g)/mp.gamma(tt), [0, mp.inf]), (2-ss)**(-tt), 1e-10)
check("geometric", sum(mp.mpf(2)**(-j-1)*ss**j for j in range(200)), 1/(2-ss), 1e-15)
check("sum 1/(k 2^k) = log 2", mp.nsum(lambda j: 1/(j*mp.mpf(2)**j), [1, mp.inf]), mp.log(2), 1e-15)
check("-t log(2-s) expansion", -tt*mp.log(2-ss), tt*mp.nsum(lambda j: (ss**j-1)/(j*mp.mpf(2)**j), [1, mp.inf]), 1e-12)
check("Frullani rate log 2", mp.quad(lambda g: (1-mp.e**(-g))*mp.e**(-g)/g, [0, 1, mp.inf]), mp.log(2), 1e-10)
check("log 2 printed", mp.log(2), 0.693, 5e-4)
# compensation figure: (2/3)(eps^{-3/2}-1) jumps above 1e-4
check("number of jumps above 1e-4", mp.mpf(2)/3*(mp.mpf(10)**6-1), 670000, 5000)
# review pass 2: exercise ex:v12levyintegrals, 1-e^{-x} >= x/2 on ]0,1]
check_true("1-e^{-x} >= x/2 on ]0,1]", all(1-mp.e**(-x) >= x/2 for x in [mp.mpf(k)/1000 for k in range(1, 1001)]))
# think box: compensating drift for x^{-2} dx on ]eps,1] is log(1/eps)
check("int_eps^1 x * x^-2 dx, eps=1e-3", mp.quad(lambda x: 1/x, [mp.mpf('1e-3'), 1]), mp.log(1000), 1e-10)
# lamp: P(X_1=0) for the Poisson-clock walk
check("P(X_1=0) Poisson walk", mp.e**-2*mp.nsum(lambda k: 1/mp.factorial(k)**2, [0, mp.inf]), 0.3085, 5e-5)
finish()
