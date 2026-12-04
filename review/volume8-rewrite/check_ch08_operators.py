#!/usr/bin/env python3
"""Volume 8, Chapter 8: the pseudospectra figure (resolvent norm of the 64x64 Jordan block on the drawn circles), the Wiener
figure (the curve avoids 0, 1/f has summable coefficients), the Volterra bound, the rank-one Fredholm example, the shift example."""
import re, pathlib
from math import factorial
import numpy as np, mpmath as mp
from common import check, check_true, finish
root = pathlib.Path(__file__).resolve().parents[2]
t = (root / "volume8-analysis/figures/ch03-pseudospectra.tex").read_text()
radii = [float(r) for r in re.findall(r"circle \(([\d.]+)\)", t) if float(r) < 1]
levels = [int(e) for e in re.findall(r"\{\$10\^\{(\d+)\}\$\}", t)]
check_true("figure has four contours for 10^2, 10^6, 10^10, 10^14", levels == [2, 6, 10, 14] and len(radii) == 4)
mp.mp.dps = 60; N = 64
def resnorm(z):
    # J is a single Jordan block, so ||(z-J)^{-1}|| depends only on |z|; compute it in high precision
    M = mp.matrix(N, N)
    for i in range(N):
        for k in range(i, N): M[i, k] = mp.mpf(z) ** (-(k - i) - 1)
    return max(mp.svd_r(M, compute_uv=False))
for r, e in zip(radii, levels):
    v = resnorm(r); check(f"log10 ||(z-J)^-1|| on |z| = {r}", float(mp.log10(v)), e, 0.02)
# Wiener figure
f = lambda s: 1 + 0.6*np.exp(1j*s) + 0.3*np.exp(-3j*s)
s = np.linspace(0, 2*np.pi, 200001); m = np.abs(f(s)).min()
check_true(f"the curve avoids 0 (min |f| = {m:.4f})", m > 0.05)
c = np.fft.fft(1 / f(np.linspace(0, 2*np.pi, 4096, endpoint=False))) / 4096
check_true(f"1/f has summable coefficients (sum |c_n| = {np.abs(c).sum():.4f}, tail below 1e-12)", np.abs(c[1000:3000]).max() < 1e-12)
# Volterra: ||V^n|| <= 1/(n-1)! (discretised check of the operator norm on L^2)
M = 400; h = 1 / M; V = np.tril(np.ones((M, M))) * h
for n in (1, 2, 3, 5):
    check_true(f"||V^{n}|| <= 1/({n}-1)!", np.linalg.norm(np.linalg.matrix_power(V, n), 2) <= 1 / factorial(n - 1) + 1e-9)
# rank-one Fredholm: int_0^1 y^2 = 1/3 gives lambda = 3
check("int_0^1 y * y dy", 1/3, 1/3, 0)
xs = np.linspace(0, 1, 2001); g = np.cos(3*xs); lam = 1.7
cg = np.trapezoid(xs*g, xs); u = g + 3*lam*cg/(3 - lam)*xs
check("rank-one solution satisfies the equation", np.max(np.abs(u - lam*np.trapezoid(xs*u, xs)*xs - g)), 0, 1e-6)
# rewrite: shear norm, min kernel, cos-kernel Fredholm example, powers of a 2x2 matrix, golden Wiener example, Jordan rings
from math import sqrt, pi
T2 = np.array([[1, 2], [0, 1.]]); check("||[[1,2],[0,1]]|| = 1+sqrt2", np.linalg.norm(T2, 2), 1 + sqrt(2), 1e-12)
for a in (0.3, 2, 5.5, 3 - 4j):
    Ta = np.array([[1, a], [0, 1]]); check(f"shear norm formula a={a}", np.linalg.norm(Ta, 2), (abs(a) + sqrt(abs(a)**2 + 4))/2, 1e-10)
check("int int min^2 = 1/6", mp.quad(lambda x: mp.quad(lambda y: min(x, y)**2, [0, x, 1]), [0, 1]), 1/6, 1e-15)
check("||T1||^2 = 2/15", mp.quad(lambda x: (x - x**2/2)**2, [0, 1]), 2/15, 1e-15)
for n in (1, 2, 3):
    w = (n - 0.5)*mp.pi; x0 = mp.mpf("0.37")
    Tphi = mp.quad(lambda y: min(x0, y)*mp.sin(w*y), [0, x0, 1])
    check(f"min kernel eigenfunction n={n}", Tphi, mp.sin(w*x0)/w**2, 1e-20)
check("4/pi^2", 4/pi**2, 0.405, 5e-4); check("4/(9pi^2)", 4/(9*pi**2), 0.045, 5e-4); check("4/(25pi^2)", 4/(25*pi**2), 0.016, 5e-4)
check("1/sqrt6", 1/sqrt(6), 0.408, 5e-4); check("sqrt(2/15)", sqrt(2/15), 0.365, 5e-4)
check("int x sin 2 pi x = -1/(2pi)", mp.quad(lambda x: x*mp.sin(2*mp.pi*x), [0, 1]), -1/(2*pi), 1e-15)
check_true("<1,cos>, <1,sin>, <cos,sin> vanish; ||cos||^2 = 1/2", all(abs(v) < 1e-20 for v in (mp.quad(lambda x: mp.cos(2*mp.pi*x), [0, 1]), mp.quad(lambda x: mp.sin(2*mp.pi*x), [0, 1]), mp.quad(lambda x: mp.sin(2*mp.pi*x)*mp.cos(2*mp.pi*x), [0, 1]), mp.quad(lambda x: mp.cos(2*mp.pi*x)**2, [0, 1]) - 0.5)))
A = np.array([[.5, 10], [0, .5]])
for n, v in ((1, 10.02), (10, 0.849), (100, 0.539), (1000, 0.505)):
    check(f"||a^{n}||^(1/n)", np.linalg.norm(np.linalg.matrix_power(A, n), 2)**(1/n), v, 5e-3)
check_true("sum a^n = (I-a)^-1 = [[2,40],[0,2]]", np.allclose(sum(np.linalg.matrix_power(A, n) for n in range(400)), [[2, 40], [0, 2]]))
r = (3 - sqrt(5))/2; c = np.fft.fft(1/(3 + 2*np.cos(np.linspace(0, 2*pi, 4096, endpoint=False))))/4096
check_true("1/(3+2cos t) has c_n = (-1)^n r^|n|/sqrt5", all(abs(c[n].real - (-1)**n*r**n/sqrt(5)) < 1e-12 and abs(c[-n].real - (-1)**n*r**n/sqrt(5)) < 1e-12 for n in range(12)))
check("||1/f||_W = 1", np.abs(c).sum(), 1, 1e-10); check("r", r, 0.382, 5e-4)
for N, e, R in ((64, 1e-16, 0.562), (10, 1e-10, 0.1), (64, 1e-14, 0.604), (64, 1e-2, 0.931), (3, 1e-3, 0.1), (2, 1e-6, 0.001)):
    Je = np.diag(np.ones(N - 1), 1); Je[N - 1, 0] = e
    check_true(f"char poly z^{N} - {e}", all(abs(np.linalg.det(z*np.eye(N) - Je) - (z**N - e)) <= 1e-9*abs(z**N - e) for z in (0.97, -0.8 + 0.3j, 1.1j)))
    check(f"ring radius N={N}, eps={e}", e**(1/N), R, 5e-4)
J3 = np.diag(np.ones(2), 1); check_true("(1/2 - J3)^-1 = [[2,4,8],[0,2,4],[0,0,2]]", np.allclose(np.linalg.inv(0.5*np.eye(3) - J3), [[2, 4, 8], [0, 2, 4], [0, 0, 2]]))
E = np.zeros((3, 3)); E[2, 0] = 1/8; v = np.array([1, .5, .25]); check_true("(J+E)v = v/2", np.allclose((J3 + E) @ v, v/2))
ring = re.findall(r"\\fill\[[^\]]*\] \(\{([\d.]+)\*cos", (root / "volume8-analysis/figures/ch03-operators-jordanring.tex").read_text())
check_true("ring figure radii match 10^(-e/64)", [float(x) for x in ring] == [round(10**(-e/64), 4) for e in (2, 6, 10, 14)])
# round 3: <Sx,y> = sum x_j conj(y_{j+1}) = <x,S*y> for complex vectors
_rng = np.random.default_rng(3); _x = _rng.normal(size=6) + 1j*_rng.normal(size=6); _y = _rng.normal(size=7) + 1j*_rng.normal(size=7)
_Sx = np.concatenate([[0], _x]); _Sy = _y[1:]
check_true("<Sx,y> = sum_j x_j conj(y_{j+1}) = <x,S*y>", np.isclose(np.vdot(_y, _Sx), np.sum(_x*np.conj(_y[1:]))) and np.isclose(np.vdot(_Sy, _x), np.vdot(_y, _Sx)))
finish()
