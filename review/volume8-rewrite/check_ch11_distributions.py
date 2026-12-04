#!/usr/bin/env python3
"""Volume 8, Chapter 11: the integral of psi_1 in Newton's potential, the H^1 norm identity, the Sobolev constant, the
sharp Poincare constant, the Gagliardo equality case, the convection-diffusion solution and its boundary layer,
the heat kernel equation, the principal value transform, and the order-1 lower bound."""
from math import pi, sqrt, exp, log, inf
import numpy as np, sympy as sp
from scipy.integrate import quad
from common import check, check_true, finish
r, u, t, x, b = sp.symbols("r u t x b", positive=True)
check_true("3 int r^2/(1+r^2)^(5/2) = 1", sp.simplify(3*sp.integrate(r**2/(1 + r**2)**sp.Rational(5, 2), (r, 0, sp.oo))) == 1)
eps = sp.symbols("epsilon", positive=True); g = -1/(4*sp.pi*sp.sqrt(r**2 + eps**2))
check_true("Laplacian of E_eps is 3 eps^2/(4 pi (r^2+eps^2)^(5/2))", sp.simplify(sp.diff(g, r, 2) + 2/r*sp.diff(g, r) - 3*eps**2/(4*sp.pi*(r**2 + eps**2)**sp.Rational(5, 2))) == 0)
# Sobolev constant C_s^2 = int (1+xi^2)^-s
for s in (0.75, 1.0, 2.0): check(f"C_s^2 for s = {s}", quad(lambda z: (1 + z*z)**-s, -inf, inf)[0], float(sp.sqrt(sp.pi)*sp.gamma(s - sp.Rational(1, 2))/sp.gamma(s)), 1e-8)
# Poincare: ||sin pi x||_2 / ||(sin pi x)'||_2 = 1/pi
check("Poincare ratio for sin(pi x)", sqrt(quad(lambda z: np.sin(pi*z)**2, 0, 1)[0] / quad(lambda z: (pi*np.cos(pi*z))**2, 0, 1)[0]), 1/pi, 1e-12)
# Gagliardo: e^{-|x|}
check("||e^-|x|||_2^2", quad(lambda z: exp(-2*abs(z)), -inf, inf)[0], 1, 1e-10)
# convection-diffusion with f = 1
for bb in (1.0, 20.0):
    r1 = (bb - sqrt(bb*bb + 4))/2; r2 = (bb + sqrt(bb*bb + 4))/2
    M = np.array([[1, 1], [np.exp(r1), np.exp(r2)]]); A, B = np.linalg.solve(M, [-1, -1])
    U = lambda z: 1 + A*np.exp(r1*z) + B*np.exp(r2*z)
    zz = np.linspace(0, 1, 11); h = 1e-4
    res = max(abs(-(U(z + h) - 2*U(z) + U(z - h))/h**2 + bb*(U(z + h) - U(z - h))/(2*h) + U(z) - 1) for z in zz[1:-1])
    check(f"b = {bb}: -u'' + b u' + u = 1", res, 0, 1e-4)
    if bb == 20.0:
        check_true("b = 20: away from x = 1, u is close to 1 - e^(-x/b)", abs(U(0.5) - (1 - exp(-0.5/bb))) < 1e-3)
        check_true("b = 20: u drops to 0 within a layer of width about 1/b at x = 1", U(1 - 3/bb) > 0.8*U(0.9) and abs(U(1)) < 1e-12)
# heat kernel
K = sp.exp(-x**2/(4*t))/sp.sqrt(4*sp.pi*t)
check_true("d_t K = d_x^2 K = (x^2/(4t^2) - 1/(2t)) K", sp.simplify(sp.diff(K, t) - sp.diff(K, x, 2)) == 0 and sp.simplify(sp.diff(K, t) - (x**2/(4*t**2) - 1/(2*t))*K) == 0)
# principal value transform: -2i int_eps^{1/eps} sin(2 pi x xi)/x dx -> -i pi sgn xi
from scipy.special import sici
for xi in (0.5, 3.0):
    e = 1e-6; val = -2*(sici(2*pi*xi/e)[0] - sici(2*pi*e*xi)[0])
    check(f"truncated p.v. transform at xi = {xi} (imaginary part)", val, -pi, 1e-3)
# p.v. is not of order 0: 2 int_{1/n}^{1/2} dx/x = 2 log(n/2)
for n in (10, 1000): check(f"2 int_(1/n)^(1/2) dx/x for n = {n}", 2*quad(lambda z: 1/z, 1/n, 0.5)[0], 2*log(n/2), 1e-9)
# --- numbers introduced in the rewrite ---
psi = lambda z: exp(-1/(1 - z*z)) if abs(z) < 1 else 0.0
for e, v in ((0.5, 0.3348), (0.1, 0.3666), (0.01, 0.36787)):
    check(f"ramp average at eps={e}", quad(psi, 0, e)[0]/e, v, 1e-4)
check("psi(0) = 1/e", psi(0), 0.36788, 1e-5); check("psi(1/2) = e^(-4/3)", psi(0.5), 0.264, 5e-4); check("int psi", quad(psi, -1, 1)[0], 0.444, 5e-4)
for n, v in ((1, 0.410), (10, 0.0146), (50, -0.00007)):
    check(f"<cos {n}x, psi>", quad(lambda z: np.cos(n*z)*psi(z), -1, 1, limit=1000)[0], v, 5e-4 if n == 1 else 5e-5 if n == 10 else 5e-6)
d2 = lambda z: (psi(z + 1e-4) - 2*psi(z) + psi(z - 1e-4))/1e-8
check("||psi''||_1", quad(lambda z: abs(d2(z)), -1, 1, limit=500)[0], 3.19, 1e-2)
X = sp.symbols("X", real=True); y = sp.symbols("y", real=True)
uin = sp.integrate((X - y)/2, (y, -1, X)) + sp.integrate((y - X)/2, (y, X, 1))
check_true("E*1_[-1,1] = (x^2+1)/2 inside", sp.simplify(uin - (X**2 + 1)/2) == 0)
check_true("E*1_[-1,1] = x for x>1", sp.simplify(sp.integrate((X - y)/2, (y, -1, 1)) - X) == 0)
check("C_1^2 = pi", quad(lambda z: 1/(1 + z*z), -inf, inf)[0], pi, 1e-10)
check("sin^4 average 3/8", quad(lambda z: np.sin(pi*z)**4, 0, 1)[0], 3/8, 1e-12)
check("|x| on (-1,1): ||u||^2", quad(lambda z: z*z, -1, 1)[0], 2/3, 1e-12)
check("two hats energy error", 1/12 - 2/27, 1/108, 1e-15)
for nn in (2, 3, 5):
    h = 1/nn; nodes = np.arange(1, nn)*h
    K = (2*np.eye(nn - 1) - np.eye(nn - 1, k=1) - np.eye(nn - 1, k=-1))/h; F = h*np.ones(nn - 1)
    uh = np.linalg.solve(K, F)
    check(f"Galerkin nodal exactness n={nn}", max(abs(uh - nodes*(1 - nodes)/2)), 0, 1e-12)
    eng = 1/12 - uh @ K @ uh
    check(f"energy error h^2/12 at n={nn}", eng, h*h/12, 1e-12)
check("log log(e/r) at 1e-6", log(1 - log(1e-6)), 2.70, 5e-3); check("log log(e/r) at 1e-100", log(1 - log(1e-100)), 5.44, 5e-3)
R = sp.symbols("R", positive=True)
check_true("2D: int_0^1 dr/(r L^2) = 1", sp.simplify(sp.limit(1/(1 - sp.log(1)) - 1/(1 - sp.log(R)), R, 0, "+")) == 1)
check_true("3D alpha=1/4: int u^2 = 8 pi/5, int |grad u|^2 = pi/2",
           sp.simplify(4*sp.pi*sp.integrate(r**(2 - sp.Rational(1, 2)), (r, 0, 1)) - 8*sp.pi/5) == 0 and
           sp.simplify(4*sp.pi*sp.Rational(1, 16)*sp.integrate(r**(-sp.Rational(1, 2)), (r, 0, 1)) - sp.pi/2) == 0)
check("Gauss sum mod 5", abs(sum(np.exp(2j*pi*k*k/5) for k in range(5)) - sqrt(5)), 0, 1e-12)
check("box: sinc^2 tail average on [k,k+1] >= 1/(2 pi^2 (k+1))", quad(lambda z: np.sin(pi*z)**2, 7, 8)[0], 0.5, 1e-12)
# round 2: bump averages and oscillation pairings, loglog values, finite-group bridge
from scipy.integrate import quad as _q
import numpy as _np
_psi = lambda x: _np.exp(-1/(1-x*x)) if abs(x) < 1 else 0.0
for _e, _v in [(.5, .3348), (.1, .3666), (.01, .36787)]: check(f"bump average on (0,{_e})", _q(_psi, 0, _e)[0]/_e, _v, 6e-5)
check("bump integral", _q(_psi, -1, 1)[0], 0.444, 5e-4)
for _n, _v in [(1, .410), (10, .0146), (50, -.00007)]: check(f"int cos({_n}x) psi", _q(lambda x: _np.cos(_n*x)*_psi(x), -1, 1, limit=500)[0], _v, 5e-5 if _n > 1 else 5e-4)
check("loglog at r=1e-6", _np.log(1+6*_np.log(10)), 2.70, 5e-3); check("loglog at r=1e-100", _np.log(1+100*_np.log(10)), 5.44, 5e-3)
check_true("indicator of {0,4} on Z/8: odd frequencies vanish", _np.allclose([abs(1+_np.exp(-1j*_np.pi*b))/8 for b in range(8)], [.25, 0]*4))
check_true("two points of Z/7: at most one frequency vanishes", all(sum(abs(1+c*_np.exp(-2j*_np.pi*a*b/7)) < 1e-9 for b in range(7)) <= 1 for a in range(1, 7) for c in _np.exp(2j*_np.pi*_np.arange(12)/12)))
finish()
