#!/usr/bin/env python3
"""Volume 8, Chapter 16: Welch equality cases, equiangular lines in R^2 and R^3, the majorant of the mean value problem,
the constants of its part (c), Ramanujan's sigma(n)/n mean, the Mellin-Plancherel constant, van de Lune's threshold,
the extremes of |zeta(2+it)|, the Cantor measure coefficient, the Bergman norm of z and the Sobolev kernel."""
from math import pi, sqrt, log, cos, sinh, cosh
import numpy as np, mpmath as mp
from scipy.integrate import quad
from sympy import primerange, divisor_sigma
from common import check, check_true, finish
mp.mp.dps = 30
# Welch: three planar vectors, six icosahedron diagonals
U3 = np.array([[cos(2*pi*k/3), np.sin(2*pi*k/3)] for k in range(3)])
eps = max(abs(U3[i] @ U3[j]) for i in range(3) for j in range(3) if i != j)
check("planar triple: eps^2 = (R-n)/(n(R-1))", eps**2, (3 - 2)/(2*2), 1e-12)
phi = (1 + sqrt(5))/2
V = np.array([[0, 1, phi], [0, 1, -phi], [1, phi, 0], [1, -phi, 0], [phi, 0, 1], [-phi, 0, 1]]); V = V/np.linalg.norm(V, axis=1)[:, None]
G = np.abs(V @ V.T); off = G[~np.eye(6, dtype=bool)]
check("icosahedron diagonals: all |<u_i,u_j>| = 1/sqrt5", max(abs(off - 1/sqrt(5))), 0, 1e-12)
check("Welch bound for R = 6, n = 3", 3/(3*5), (1/sqrt(5))**2, 1e-12)
check("angle arccos(1/sqrt5) in degrees", np.degrees(np.arccos(1/sqrt(5))), 63.4, 0.05)
check("Gerzon n(n+1)/2 for n = 3", 6, 3*4//2, 0)
# majorant
Delta, T, Uu = 1.0, 6.0, 2.0
k = lambda v: Delta*np.sinc(Delta*v)**2
w = lambda t: quad(k, t - T - Uu, t + Uu, limit=400)[0]
mn = min(w(t) for t in np.linspace(0, T, 61))
check_true(f"majorant >= 1 - 2/(pi^2 Delta U) = {1 - 2/(pi**2*Delta*Uu):.4f} on [0,T] (min {mn:.4f})", mn >= 1 - 2/(pi**2*Delta*Uu))
check("1 - 2/(pi^2 U) at U = 2", 1 - 2/(pi**2*2), 0.90, 0.005)
check("pi/(pi-1)", pi/(pi - 1), 1.467, 5e-4); check("1.467 * 4/pi", 1.467*4/pi, 1.868, 5e-4)
check_true("1.868 * 1.5 <= 2.81", 1.868*1.5 <= 2.81)
# Ramanujan
N = 2000000; sig = np.zeros(N + 1)
for d in range(1, N + 1): sig[d::d] += d
val = np.mean((sig[1:]/np.arange(1, N + 1))**2)
check("(1/N) sum (sigma(n)/n)^2 at N = 2e6", val, 3.00510, 5e-5)
check("5/2 zeta(3)", 2.5*float(mp.zeta(3)), 3.00514, 1e-5)
# Mellin-Plancherel
check("log(2 pi) - gamma", log(2*pi) - float(mp.euler), 1.2607, 1e-4)
I = mp.quad(lambda t: abs(mp.zeta(0.5 + 1j*t))**2/(0.25 + t*t), [0, 10, 50, 200, 1000])*2/(2*mp.pi)
check_true(f"(1/2pi) int |zeta(1/2+it)|^2/(1/4+t^2) over |t| <= 1000 = {float(I):.4f}, below and close to 1.2607", 1.25 < I < 1.26067)
# van de Lune
f = lambda s: sum(mp.asin(mp.mpf(p)**-s) - mp.mpf(p)**-s for p in primerange(2, 10**5)) + mp.primezeta(s) - mp.pi/2
s0 = mp.findroot(f, 1.19)
check("van de Lune threshold (prime zeta plus arcsin corrections)", s0, mp.mpf("1.19234733718619303"), 1e-15)
# zeta(2+it) extremes
check("zeta(2) = pi^2/6", float(mp.zeta(2)), 1.6449, 1e-4); check("zeta(4)/zeta(2) = pi^2/15", float(mp.zeta(4)/mp.zeta(2)), 0.6579, 1e-4)
check_true("|zeta(2+it)| stays within [pi^2/15, pi^2/6] on a sample", all(pi**2/15 - 1e-12 <= abs(mp.zeta(2 + 1j*t)) <= pi**2/6 + 1e-12 for t in np.linspace(0.1, 200, 400)))
# Cantor measure
check("|mu^(1)| = prod |cos(2 pi 3^-j)|", float(mp.nprod(lambda j: abs(mp.cos(2*mp.pi*mp.mpf(3)**-j)), [1, mp.inf])), 0.37143, 1e-5)
# Bergman: ||z||^2 = pi/2, area of disc
check("int_D |z|^2 dA = pi/2", quad(lambda r: r**2*2*pi*r, 0, 1)[0], pi/2, 1e-12)
# Sobolev kernel on [0, L]
L = 2.0; y = 0.7
K = lambda x: cosh(min(x, y))*cosh(L - max(x, y))/sinh(L)
check("K_y(y) = cosh y cosh(L-y)/sinh L <= coth L", max(K(t) for t in np.linspace(0, L, 201)), max(cosh(t)*cosh(L - t)/sinh(L) for t in [y]), 1e-12)
check("sup_y K_y(y) = coth L (at the ends)", max(cosh(t)*cosh(L - t)/sinh(L) for t in np.linspace(0, L, 2001)), cosh(L)/sinh(L), 1e-12)
check("K_(L/2)(L/2) = (1/2) coth(L/2)", cosh(L/2)**2/sinh(L), 0.5*cosh(L/2)/sinh(L/2), 1e-12)

# --- numbers introduced in the rewrite ---
from math import asin, gcd, floor
check("Dirichlet kernel N=5, theta=1/10", abs(np.sin(5*pi*0.1)/np.sin(pi*0.1)), 3.236, 5e-4)
check_true("Dirichlet kernel bound min(N,1/(2||theta||)) holds for N=8 on a grid",
    all(abs(np.sin(8*pi*th)/np.sin(pi*th)) <= min(8, 1/(2*th)) + 1e-12 for th in np.linspace(1e-4, 0.5, 2000)))
U3 = np.array([[cos(2*pi*r/3), np.sin(2*pi*r/3)] for r in range(3)])
check("three directions: sum u u^T = (3/2) I", np.abs(U3.T @ U3 - 1.5*np.eye(2)).max(), 0, 1e-12)
check("three directions: absolute Gram row sum 2", np.abs(U3 @ U3.T).sum(1).max(), 2, 1e-12)
check("linear kernel: int ((1+3x)/2)^2 = 2", quad(lambda x: ((1+3*x)/2)**2, -1, 1)[0], 2, 1e-12)
check("max p(1) for linear p with int p^2 = 1 is sqrt 2", 4/(2*sqrt(2)), 1.41, 0.005)
check("K_2(x,1) squared norm 9/2", quad(lambda x: ((15*x*x+6*x-3)/4)**2, -1, 1)[0], 4.5, 1e-12)
check("K_2(0,0) = 9/8", 0.5 + 2.5*0.25, 9/8, 1e-15)
B = lambda x: x - floor(x) - 0.5
check("int B(2x)B(3x) = 1/72", quad(lambda x: B(2*x)*B(3*x), 0, 1, points=[j/6 for j in range(7)], limit=200)[0], 1/72, 1e-12)
check("int B(2x)B(4x) = 1/24", quad(lambda x: B(2*x)*B(4*x), 0, 1, points=[j/4 for j in range(5)], limit=200)[0], 1/24, 1e-12)
c4 = [round(sum(np.cos(2*pi*a*n/4) for a in (1, 3))) for n in range(1, 5)]
check_true("c_4(n) = 0,-2,0,2 and mean of c_4^2 is phi(4) = 2", c4 == [0, -2, 0, 2] and sum(c*c for c in c4)/4 == 2)
r = 0.25
check("Euler factor p=2, sigma=2: centre 16/15", 1/(1 - r*r), 16/15, 1e-15); check("radius 4/15", r/(1 - r*r), 4/15, 1e-15)
check("largest turn arcsin(1/4) in degrees", np.degrees(asin(0.25)), 14.5, 0.05)
check("theta_2 = arcsin 2^-sigma0 in degrees", np.degrees(asin(2**-1.19234733718619)), 26, 0.5)
check("zeta(sigma) = 2 at sigma", mp.findroot(lambda s: mp.zeta(s) - 2, 1.7), 1.729, 5e-4)
check("zeta(1.5)", float(mp.zeta(1.5)), 2.612, 5e-4)
A15 = sum(mp.asin(mp.mpf(p)**-1.5) - mp.mpf(p)**-1.5 for p in primerange(2, 10**5)) + mp.primezeta(1.5)
check("A(1.5)", float(A15), 0.859, 5e-4)
def count(s):
    tot = 0.0
    for k, p in enumerate(primerange(2, 10**4), 1):
        tot += asin(p**-s)
        if tot > pi/2: return k, p
check_true("sigma=1: eleven primes, up to 31", count(1.0) == (11, 31))
check_true("sigma=1.1: thirty-three primes, up to 137", count(1.1) == (33, 137))
rng = np.random.default_rng(1); ps = np.array(list(primerange(2, 20000)), dtype=float)
v = np.concatenate([np.abs(np.exp(-np.log(1 - ps**-2*np.exp(2j*pi*rng.random((4000, len(ps))))).sum(1))) for _ in range(10)])
check("random Euler product at sigma=2: P(|Z| > 1.5) about one per cent", (v > 1.5).mean(), 0.01, 0.002)
check("random Euler product at sigma=2: P(|Z| > 1) about 47 per cent", (v > 1).mean(), 0.47, 0.01)
G3 = np.array([[gcd(m, n)**2/(m*n) for n in (1, 2, 3)] for m in (1, 2, 3)])
check("3x3 gcd matrix: det 2/3", np.linalg.det(G3), 2/3, 1e-12)
check("int (B(x)+B(2x)+B(3x))^2 = 5/12", quad(lambda x: (B(x)+B(2*x)+B(3*x))**2, 0, 1, points=[j/6 for j in range(7)], limit=200)[0], 5/12, 1e-12)
w = np.exp(2j*pi/3); Ut = [np.array([1, 0])] + [np.array([1/sqrt(3), sqrt(2/3)*w**k]) for k in (1, 2, 3)]
check("tetrahedron in C^2: all |<u_r,u_s>|^2 = 1/3", max(abs(abs(np.vdot(Ut[s], Ut[r]))**2 - 1/3) for r in range(4) for s in range(4) if r != s), 0, 1e-12)
check("tetrahedron frame operator = 2I", np.abs(sum(np.outer(u, u.conj()) for u in Ut) - 2*np.eye(2)).max(), 0, 1e-12)
A5 = {0, 1}; cor = [len(A5 & {(a - n) % 5 for a in A5}) for n in range(5)]
check_true("cycle m=5, A={0,1}: overlaps 2,1,0,0,1", cor == [2, 1, 0, 0, 1])
# round 2
import mpmath as _mp
_ps = list(primerange(2, 40)); _run = np.cumsum([np.arcsin(1/p) for p in _ps])
check("sigma=1 running sums after 2..29 (max deviation)", float(np.abs(_run[:10] - np.array([0.524, 0.863, 1.065, 1.208, 1.299, 1.376, 1.435, 1.488, 1.531, 1.566])).max()), 0, 6e-4)
check("sigma=1 running sum after 31", _run[10], 1.598, 6e-4)
_ps2 = list(primerange(2, 140)); _r2 = np.cumsum([np.arcsin(p**-1.1) for p in _ps2])
check("sigma=1.1 sum after 131", _r2[_ps2.index(131)], 1.5690, 6e-5); check("sigma=1.1 sum after 137", _r2[_ps2.index(137)], 1.5735, 6e-5)
check_true("mean-value constant (2pi+4)/(pi-1) < 5", (2*pi + 4)/(pi - 1) < 5)
_u, _v = 0.3, 0.45
check("Euler factor sum h_k^2", sum(((_u**(k+1) - _v**(k+1))/(_u - _v))**2 for k in range(200)), (1 + _u*_v)/((1 - _u**2)*(1 - _v**2)*(1 - _u*_v)), 1e-12)
from math import gcd as _g
_N = 3000; _S = sum(_g(m, n)**2/(m*n) for m in range(1, _N + 1) for n in range(1, _N + 1))
check_true(f"Franel: S(N)/N near 3 at N = 3000 ({_S/_N:.3f})", abs(_S/_N - 3) < 0.05)
_IN = lambda N: 2*N + 2 - float(_mp.harmonic(N + 1)) - 2*N*log(N + 1) + 2*float(_mp.loggamma(N + 1))
check("I_N -> log(2 pi) - gamma", _IN(10**6), log(2*pi) - float(_mp.euler), 1e-5)
check("arcsin(p^-sigma0) at p=2 is about 26 degrees", np.degrees(np.arcsin(2**-1.19234733718619)), 25.95, 0.01)

# round 3: Hermite functions of Chapter 10 are He_n(2 sqrt(pi) x) e^{-pi x^2}, up to a constant
import sympy as _sp
_x = _sp.symbols('x', real=True)
_g = _sp.exp(-_sp.pi*_x**2)
for _n in range(1, 6):
    _g = _sp.simplify(2*_sp.pi*_x*_g - _sp.diff(_g, _x))
    _P = _sp.simplify(_g/_sp.exp(-_sp.pi*_x**2))
    _He = _sp.hermite_prob(_n, 2*_sp.sqrt(_sp.pi)*_x)
    _r = _sp.simplify(_P/_He)
    check_true(f"Hermite: P_{_n}(x)/He_{_n}(2 sqrt(pi) x) is constant ({_r})", _r.free_symbols == set())
finish()
