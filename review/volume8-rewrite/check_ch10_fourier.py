#!/usr/bin/env python3
"""Volume 8, Chapter 10: the Gaussian and Cauchy transforms, the Hermite norms and eigenvalues, the coth sum, the sharpness of
Hausdorff-Young on Gaussians, the hexagonal theta identity and its derivative at the fixed point, the sinc sampling formula."""
from math import pi, sqrt, exp, log, cosh, sinh
import numpy as np, mpmath as mp
from scipy.integrate import quad
from common import check, check_true, finish
def ft(f, xi, L=40):
    return complex(quad(lambda x: f(x)*np.cos(2*pi*x*xi), -L, L, limit=400)[0], -quad(lambda x: f(x)*np.sin(2*pi*x*xi), -L, L, limit=400)[0])
for xi in (0, 0.7, 1.3): check(f"Gaussian transform at {xi}", ft(lambda x: exp(-pi*x*x), xi).real, exp(-pi*xi*xi), 1e-10)
a = 0.8
for xi in (0, 0.5, 2.0): check(f"transform of e^(-2 pi a|x|) at {xi}", ft(lambda x: exp(-2*pi*a*abs(x)), xi).real, a/(pi*(a*a + xi*xi)), 1e-8)
# Hermite: g_n = (A^dagger)^n e^{-pi x^2}, norms and F g_n = (-i)^n g_n
def g(n):
    import sympy as sp
    t = sp.symbols("t"); e = sp.exp(-sp.pi*t**2)
    for _ in range(n): e = sp.simplify(2*sp.pi*t*e - sp.diff(e, t))
    return sp.lambdify(t, e, "mpmath"), e
for n in range(5):
    f, e = g(n); nrm = mp.quad(lambda t: f(t)**2, [-mp.inf, mp.inf])
    check(f"||g_{n}||^2 = (4 pi)^n n!/sqrt 2", float(nrm), float((4*mp.pi)**n*mp.factorial(n)/mp.sqrt(2)), 1e-8*float(nrm))
    for xi in (0.3, 1.1):
        F = mp.quad(lambda t: f(t)*mp.exp(-2j*mp.pi*t*xi), [-mp.inf, mp.inf])
        check(f"F g_{n} = (-i)^{n} g_{n} at {xi}", abs(complex(F) - complex((-1j)**n*f(xi))), 0, 1e-9)
# coth sum
for aa in (0.3, 1.0, 2.5):
    check(f"sum 1/(n^2+a^2) = (pi/a) coth(pi a), a = {aa}", float(mp.nsum(lambda n: 1/(n*n + aa*aa), [-mp.inf, mp.inf])), pi/aa*cosh(pi*aa)/sinh(pi*aa), 1e-10)
# Hausdorff-Young on Gaussians
for p in (1.2, 1.5, 1.9):
    q = p/(p - 1); r = q**(-1/(2*q)) / p**(-1/(2*p))
    check_true(f"p = {p}: ||gamma^||_p' / ||gamma||_p = {r:.4f} < 1, equals sqrt(p^(1/p)/p'^(1/p'))", r < 1 and abs(r - sqrt(p**(1/p)/q**(1/q))) < 1e-12)
# hexagonal lattice theta
A = np.array([[1, 0.5], [0, sqrt(3)/2]])
pts = [A @ np.array([m, n]) for m in range(-30, 31) for n in range(-30, 31)]
r2 = np.array([v @ v for v in pts])
theta = lambda t: float(np.exp(-pi*t*r2).sum())
check("covolume", abs(np.linalg.det(A)), sqrt(3)/2, 1e-12)
for t in (0.4, 1.0, 2.0): check(f"theta(t) = 2/(sqrt3 t) theta(4/(3t)) at t = {t}", theta(t), 2/(sqrt(3)*t)*theta(4/(3*t)), 1e-10)
t0 = 2/sqrt(3); h = 1e-5; d = (theta(t0 + h) - theta(t0 - h))/(2*h)
check("t0 theta'(t0) = -theta(t0)/2", t0*d, -theta(t0)/2, 1e-7)
D = np.linalg.inv(A).T
check_true("dual basis has |w|^2 = 4/3 and angle 120 degrees", np.allclose([D[:, 0] @ D[:, 0], D[:, 1] @ D[:, 1], D[:, 0] @ D[:, 1]], [4/3, 4/3, -2/3]))
# sampling: reconstruct a band-limited function from its samples
W = 1.0; f = lambda x: np.sinc(W*(x - 0.3))**2   # its transform is a triangle supported in [-W, W]
xs = np.linspace(-3, 3, 13); n = np.arange(-4000, 4001)
rec = [np.sum(f(n/(2*W))*np.sinc(2*W*xx - n)) for xx in xs]
check("sampling formula error", max(abs(np.array(rec) - f(xs))), 0, 1e-3)
# Paley-Wiener (b): F(iy) for the indicator of [-R, R]
R = 0.7
for y in (0.5, 2.0): check(f"F(iy) = sinh(2 pi R y)/(pi y) at y = {y}", quad(lambda x: np.exp(2*pi*x*y), -R, R)[0], sinh(2*pi*R*y)/(pi*y), 1e-9*sinh(2*pi*R*y))
# --- numbers introduced in the rewrite ---
from scipy.special import sici
sc = lambda x: np.sinc(x)
check("int sinc^2 over [-10,10]", 2*quad(lambda x: sc(x)**2, 0, 10, limit=2000)[0], 0.9899, 1e-4)
check("int sinc^2 over [-100,100]", 2*quad(lambda x: sc(x)**2, 0, 100, limit=4000)[0], 0.9990, 1e-4)
check("int |sinc| over [-10,10]", 2*quad(lambda x: abs(sc(x)), 0, 10, limit=2000)[0], 2.11, 5e-3)
check("int |sinc| over [-100,100]", 2*quad(lambda x: abs(sc(x)), 0, 100, limit=4000)[0], 3.04, 5e-3)
check("each factor ten adds (4/pi^2) log 10", 4/pi**2*log(10), 0.93, 5e-3)
Tr = lambda x, R: (sici(pi*R*(1+2*x))[0] + sici(pi*R*(1-2*x))[0])/pi
for R, e in ((5, 0.0202), (20, 0.0051)):
    check(f"L2 truncation error^2 at R={R} equals tail energy of sinc", 1 - 2*quad(lambda x: sc(x)**2, 0, R, limit=4000)[0], e, 1e-4)
check("Gibbs limit 1/2 + Si(pi)/pi", 0.5 + sici(pi)[0]/pi, 1.0895, 1e-4)
check("Gibbs peak at R=20", max(Tr(np.linspace(0, .5, 20001), 20)), 1.092, 1e-3)
check("Plancherel for e^(-2 pi|x|)", quad(lambda x: (1/(pi*(1+x*x)))**2, -np.inf, np.inf)[0], 1/(2*pi), 1e-10)
check("int x^2 e^(-pi x^2) = 1/(2 pi)", quad(lambda x: x*x*exp(-pi*x*x), -np.inf, np.inf)[0], 1/(2*pi), 1e-12)
check("hat g_2(0) = 4 pi", quad(lambda x: (16*pi**2*x*x - 4*pi)*exp(-pi*x*x), -np.inf, np.inf)[0], 4*pi, 1e-9)
check("int sinc^4 = 2/3", quad(lambda x: sc(x)**4, -400, 400, limit=8000)[0], 2/3, 1e-6)
check("int sinc^3 = 3/4", quad(lambda x: sc(x)**3, -2000, 2000, limit=20000)[0], 3/4, 1e-6)
check("||sinc||_4 = (2/3)^(1/4)", (2/3)**0.25, 0.904, 5e-4)
check("Beckner constant at p=4/3", sqrt((4/3)**0.75/4**0.25), 0.937, 5e-4)
check("sum over odd n of n^-4 = pi^4/96", float(mp.nsum(lambda k: 1/(2*k+1)**4, [0, mp.inf])), pi**4/96, 1e-12)
check("pi^4/96", pi**4/96, 1.01468, 1e-5)
check("sinc^2 sample energy at W=1", 0.5*sum(sc(n/2)**4 for n in range(-20000, 20001)), 2/3, 1e-9)
th = lambda t: float(mp.nsum(lambda n: mp.e**(-mp.pi*t*n*n), [-mp.inf, mp.inf]))
check("theta(0.1) = sqrt(10) theta(10)", th(0.1), sqrt(10)*th(10), 1e-13)
check("theta(0.1) agrees with sqrt10 to 13 digits", th(0.1), sqrt(10), 1e-12)
check("2 e^(-10 pi)", 2*exp(-10*pi), 4.5e-14, 1e-15)
check("term n=8 of theta(0.1)", exp(-0.1*pi*64), 1.85e-9, 1e-11)
Ad = np.array([[2, 1], [0, 1]]); Dd = np.linalg.inv(Ad).T
check_true("dual basis (1/2,-1/2),(0,1) and det 2", np.allclose(Dd, [[.5, 0], [-.5, 1]]) and abs(np.linalg.det(Ad) - 2) < 1e-12)
def ratio(f, fp, L=np.inf):
    n = quad(lambda x: f(x)**2, -L, L, limit=500)[0]; xf = quad(lambda x: (x*f(x))**2, -L, L, limit=500)[0]; d = quad(lambda x: fp(x)**2, -L, L, limit=500)[0]
    return sqrt(xf*d)/(2*pi)/(n/(4*pi)), n, xf
r, n, xf = ratio(lambda x: exp(-pi*x*x), lambda x: -2*pi*x*exp(-pi*x*x)); check("uncertainty ratio Gaussian", r, 1, 1e-9); check("Gaussian ||xf||^2", xf, 1/(4*pi*sqrt(2)), 1e-10)
r, n, xf = ratio(lambda x: max(1-abs(x), 0), lambda x: -np.sign(x)*(abs(x) < 1), 1); check("uncertainty ratio triangle", r, 3*sqrt(2/15), 1e-8); check("triangle ||xf||^2", xf, 1/15, 1e-10)
r, n, xf = ratio(lambda x: exp(-abs(x)), lambda x: -np.sign(x)*exp(-abs(x))); check("uncertainty ratio e^-|x|", r, sqrt(2), 1e-8)
r, n, xf = ratio(lambda x: x*exp(-pi*x*x), lambda x: (1 - 2*pi*x*x)*exp(-pi*x*x)); check("uncertainty ratio h_1", r, 3, 1e-8); check("x e^-pi x^2: ||f||^2", n, 1/(4*sqrt(2)*pi), 1e-10); check("x e^-pi x^2: ||xf||^2", xf, 3/(16*sqrt(2)*pi**2), 1e-10)
check("int xi^2 sinc^4 = 1/(2 pi^2)", 2*quad(lambda x: np.sin(pi*x)**4/(pi**4*x*x), 0, 4000, limit=40000)[0], 1/(2*pi*pi), 1e-5)
check("int xi^2 (2/(1+4pi^2 xi^2))^2 = 1/(4 pi^2)", quad(lambda x: x*x*4/(1+4*pi*pi*x*x)**2, -np.inf, np.inf)[0], 1/(4*pi*pi), 1e-10)
check("Cauchy P(|X|<=1) = 1/2", 2/pi*np.arctan(1), 0.5, 1e-15)
check("uniform sum: triangle density has char. function (sin t/t)^2 at t=1.3", quad(lambda s: (2-abs(s))/4*np.cos(1.3*s), -2, 2)[0], (np.sin(1.3)/1.3)**2, 1e-12)
# round 2: opening integrals, Gibbs, jump value, truncation energy
from scipy.special import erfc as _erfc, sici as _sici
_s = lambda x: np.sinc(x)
check("int_{-10}^{10} sinc^2", quad(lambda x: _s(x)**2, -10, 10, limit=2000)[0], 0.9899, 1e-4)
check("int_{-100}^{100} sinc^2", quad(lambda x: _s(x)**2, -100, 100, limit=4000)[0], 0.9990, 1e-4)
check("int_{-10}^{10} |sinc|", 2*quad(lambda x: abs(_s(x)), 0, 10, limit=2000)[0], 2.11, 5e-3)
check("int_{-100}^{100} |sinc|", 2*quad(lambda x: abs(_s(x)), 0, 100, limit=8000)[0], 3.04, 5e-3)
check("growth per decade (4/pi^2) ln 10", 4/pi**2*log(10), 0.93, 5e-3)
for _R, _v in [(5, .0202), (20, .0051)]: check(f"sinc energy outside [-{_R},{_R}]", 1-quad(lambda x: _s(x)**2, -_R, _R, limit=4000)[0], _v, 1e-4)
check_true("jump value within 2e-10 of 1/2 at eps=0.4", 0.5*_erfc(sqrt(pi)/0.4) < 2e-10)
_xs = np.linspace(0.3, 0.5, 20001)
for _R in (5, 20):
    _v = (_sici(2*pi*_R*(_xs+.5))[0]-_sici(2*pi*_R*(_xs-.5))[0])/pi
    check_true(f"Gibbs peak near 1.09 at R={_R}", 1.085 < _v.max() < 1.105)
check("||sinc||_4 = (2/3)^(1/4)", (2/3)**.25, 0.904, 5e-4)
check("Gaussian ratio at p=4/3", (4/3)**.375/4**.125, 0.937, 5e-4)
check("sum over odd n of n^-4", pi**4/96, 1.01468, 1e-5)
finish()
