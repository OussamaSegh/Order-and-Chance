#!/usr/bin/env python3
"""Volume 8, Chapter 9: the Sturm-Liouville eigenvalues of the figure (q = 60x), the bounds pi^2 n^2 <= lambda_n <= pi^2 n^2 + max q,
the min kernel eigenvalues, the 81% of the first Karhunen-Loeve mode, Basel and zeta(4) from the string, the norm 2/pi of Volterra,
the Poisson trace, and the integral in the proof of the initial value lemma."""
from math import pi, sqrt
import numpy as np, sympy as sp
from scipy.linalg import eigh_tridiagonal
from common import check, check_true, finish
# Sturm-Liouville with q = 60x by a fine finite-difference discretisation
M = 20000; h = 1 / M; x = np.arange(1, M) * h
d = 2 / h**2 + 60 * x; e = -np.ones(M - 2) / h**2
lam = eigh_tridiagonal(d, e, select="i", select_range=(0, 3), eigvals_only=True)
for n, (v, p) in enumerate(zip(lam, [36.2, 70.4, 119.5, 188.3]), 1):
    check(f"lambda_{n} for q = 60x", v, p, 0.05)
    check_true(f"pi^2 n^2 <= lambda_{n} <= pi^2 n^2 + 60", pi**2*n*n <= v <= pi**2*n*n + 60)
for n, p in zip(range(1, 5), [9.9, 39.5, 88.8, 157.9]): check(f"pi^2 {n}^2", pi**2*n*n, p, 0.05)
# min kernel
N = 2000; t = (np.arange(N) + 0.5) / N; K = np.minimum.outer(t, t) / N
ev = np.sort(np.linalg.eigvalsh(K))[::-1][:4]
check_true("min(s,t) eigenvalues 1/((n-1/2)^2 pi^2)", np.allclose(ev, [1/((n - 0.5)**2*pi**2) for n in range(1, 5)], rtol=1e-4))
check("first KL mode share 8/pi^2", 8/pi**2, 0.81, 0.005)
check("sum of lambda_n = int_0^1 t dt", sum(1/((n - 0.5)**2*pi**2) for n in range(1, 200001)), 0.5, 1e-5)
# Basel and zeta(4) from G = min - st
s, u = sp.symbols("s u")
check_true("int_0^1 (x - x^2) = 1/6", sp.integrate(s - s**2, (s, 0, 1)) == sp.Rational(1, 6))
check_true("||G||_2^2 = 1/90", sp.integrate(2*sp.integrate(u**2*(1 - s)**2, (u, 0, s)), (s, 0, 1)) == sp.Rational(1, 90))
# Volterra norm
V = np.tril(np.ones((N, N))) / N - np.eye(N) / (2*N)
check("||V|| = 2/pi", np.linalg.norm(V, 2), 2/pi, 1e-4)
# Poisson trace
r = 0.6; check("sum r^|n| = (1+r)/(1-r)", sum(r**abs(n) for n in range(-200, 201)), (1 + r)/(1 - r), 1e-12)
check("P_r(0) = (1-r^2)/(1-r)^2", (1 - r*r)/(1 - r)**2, (1 + r)/(1 - r), 1e-12)
# integral in Lemma ivp
n = sp.symbols("n", positive=True, integer=True); S = sp.symbols("S", positive=True)
check_true("int_0^s (s-t) t^(2n-2) dt = s^(2n)/((2n-1) 2n)", all(sp.simplify(sp.integrate((S - u)*u**(2*k - 2), (u, 0, S)) - S**(2*k)/((2*k - 1)*2*k)) == 0 for k in range(1, 6)))

# ---- numbers added in the rewrite ----
from math import cos, sin, atan, degrees
# opening and workshop: beads
def beads(n): return [(n+1)**2*(2-2*cos(k*pi/(n+1))) for k in range(1, n+1)]
for v, p in zip(beads(3), [9.37, 32, 54.6]): check("3 beads rescaled", v, p, 0.05)
check("99 beads, k=1", beads(99)[0], 9.8688, 5e-5); check("pi^2", pi**2, 9.8696, 5e-5)
check("99 beads, k=2", beads(99)[1], 39.465, 5e-4); check("4 pi^2", 4*pi**2, 39.478, 5e-4)
check_true("T_n eigenvalues are 2-2cos(k pi/(n+1))", np.allclose(np.sort(np.linalg.eigvalsh(2*np.eye(7)-np.eye(7,k=1)-np.eye(7,k=-1))), np.sort([2-2*cos(k*pi/8) for k in range(1,8)])))
for v, p in zip(beads(2), [9, 27]): check("2 beads rescaled", v, p, 1e-9)
check("1 bead rescaled", beads(1)[0], 8, 1e-9)
check("guess pi^2/9", pi**2/9, 1.10, 0.005); check("guess 4pi^2/9", 4*pi**2/9, 4.39, 0.005)
check("workshop error bound n=99", pi**4/12/100**2, 0.00081, 5e-6)
check("actual gap n=99", pi**2 - beads(99)[0], 0.00081, 5e-6)
check_true("error bound holds for n<=60, all k", all(0 < (pi*k)**2 - b <= (pi*k)**4/(12*(n+1)**2) for n in range(1, 61) for k, b in zip(range(1, n+1), beads(n))))
check("ten beads top vs pi^2 100", pi**2*100/beads(10)[-1], 2.08, 0.01)
for n in range(1, 30):
    Ti = np.linalg.inv(2*np.eye(n)-np.eye(n,k=1)-np.eye(n,k=-1))
    ok = np.allclose(Ti, [[min(i,j)*(n+1-max(i,j))/(n+1) for j in range(1,n+1)] for i in range(1,n+1)]) and abs(np.trace(Ti)-n*(n+2)/6) < 1e-9
    if not ok: break
check_true("T_n^{-1} entries and trace n(n+2)/6, n<30", ok)
# Rayleigh example
A = np.array([[1, 2], [2, -2.]]); ev = np.linalg.eigvalsh(A)
check_true("eigenvalues of [[1,2],[2,-2]] are -3, 2", np.allclose(ev, [-3, 2]))
check("amplitude sqrt(9/4+4)", sqrt(9/4+4), 2.5, 1e-12)
check("norm of A", np.linalg.norm(A, 2), 3, 1e-12)
check_true("A v = 2v, A w = -3w", np.allclose(A@[2,1], [4,2]) and np.allclose(A@[1,-2], [-3,6]))
check("HS sum 13", (A**2).sum(), 13, 1e-12)
# plane example
check("2+1/sqrt3", 2+1/sqrt(3), 2.577, 5e-4); check("2-1/sqrt3", 2-1/sqrt(3), 1.423, 5e-4)
Pp = np.linalg.eigh(np.eye(3)-np.ones((3,3))/3)[1][:,1:]
check_true("compression of diag(3,2,1) to x1+x2+x3=0", np.allclose(np.linalg.eigvalsh(Pp.T@np.diag([3,2,1.])@Pp), [2-1/sqrt(3), 2+1/sqrt(3)]))
# Weyl 2x2
L = np.array([[3,1],[1,1.]]); check_true("eig L = 2 +- sqrt2", np.allclose(np.linalg.eigvalsh(L), [2-sqrt(2), 2+sqrt(2)]))
check("tilt of top eigenvector", degrees(atan(sqrt(2)-1)), 22.5, 1e-9)
# Volterra <Vf,f> for f = e^{2 pi i x}
xs = (np.arange(200000)+0.5)/200000; f = np.exp(2j*pi*xs); Vf = (f-1)/(2j*pi)
check("Im <Vf,f>", (Vf*np.conj(f)).mean().imag, -1/(2*pi), 1e-6); check("Re <Vf,f>", (Vf*np.conj(f)).mean().real, 0, 1e-6)
# rank-two kernel: eigenvalue 1/2 twice
n2 = 400; g = (np.arange(n2)+0.5)/n2; Kc = np.cos(2*pi*(g[:,None]-g[None,:]))/n2
check_true("cos(2pi(x-y)) eigenvalues 1/2, 1/2, 0...", np.allclose(np.sort(np.linalg.eigvalsh(Kc))[::-1][:3], [0.5, 0.5, 0], atol=1e-9))
# tent: u = x(1-x)/2
X = sp.symbols("X"); Y = sp.symbols("Y")
check_true("int G(x,y) dy = x(1-x)/2", sp.simplify(sp.integrate(Y*(1-X), (Y, 0, X)) + sp.integrate(X*(1-Y), (Y, X, 1)) - X*(1-X)/2) == 0)
# counting example q = 60x
check("196 pi^2 + 60", 196*pi**2+60, 1994.4, 0.05); check("225 pi^2", 225*pi**2, 2220.7, 0.05)
check("sqrt(2000)/pi", sqrt(2000)/pi, 14.2, 0.05)
check("sqrt(1e6-60)/pi - 1", sqrt(1e6-60)/pi-1, 317.3, 0.05); check("1000/pi", 1000/pi, 318.3, 0.05)
check_true("count below 2000 is 14 for q=60x (numerics)", (lam_all := eigh_tridiagonal(2/h**2+60*x, -np.ones(M-2)/h**2, select="v", select_range=(0, 2000), eigvals_only=True)).size == 14)
# Mercer diagonal partial sums at x=1 and KL shares
ps = np.cumsum([8/((2*m-1)**2*pi**2) for m in range(1, 17)])
for N_, p in [(1, 0.811), (2, 0.901), (4, 0.950), (16, 0.987)]: check(f"Mercer partial sum N={N_} at x=1", ps[N_-1], p, 5e-4)
check("first three KL modes", ps[2], 0.93, 0.005)
bs = np.cumsum([6/(pi**2*m*m) for m in range(1, 7)])
for N_, p in zip(range(1, 7), [0.608, 0.760, 0.827, 0.865, 0.890, 0.907]): check(f"bridge share N={N_}", bs[N_-1], p, 5e-4)
# square root example
S = np.array([[sqrt(3)+1, sqrt(3)-1], [sqrt(3)-1, sqrt(3)+1]])/2
check_true("sqrt of [[2,1],[1,2]]", np.allclose(S@S, [[2,1],[1,2]]))
# beadminmax, mixed Green, sinc
check_true("T_3 (1,0,-1) = 2 (1,0,-1)", np.allclose((2*np.eye(3)-np.eye(3,k=1)-np.eye(3,k=-1))@[1,0,-1], [2,0,-2]))
for nn, p in zip([1,2,3], [2.47, 22.2, 61.7]): check(f"(n-1/2)^2 pi^2, n={nn}", (nn-0.5)**2*pi**2, p, 0.05)
check_true("int (sin pi xi/(pi xi))^2 = 1", sp.integrate(sp.sinc(sp.pi*X)**2, (X, -sp.oo, sp.oo)) == 1)
check("Poisson trace r=0.6", (1+r)/(1-r), 4, 1e-12)
check("lambda_+ for 1+xy", (4+sqrt(13))/6, 1.268, 5e-4); check("lambda_- for 1+xy", (4-sqrt(13))/6, 0.066, 5e-4)
# round 2: opening, workshop, Mercer diagonal, Sturm-Liouville q=60x, mode counts
import numpy as _np
from scipy import linalg as _la
_T = lambda n: 2*_np.eye(n)-_np.eye(n,k=1)-_np.eye(n,k=-1)
check("99 beads: first rescaled eigenvalue", _la.eigvalsh(_T(99))[0]*100**2, 9.8688, 1e-4)
check("99 beads: second rescaled eigenvalue", _la.eigvalsh(_T(99))[1]*100**2, 39.465, 1e-3)
check("99 beads gap vs bound pi^4/120000", pi**2-4e4*_np.sin(pi/200)**2, pi**4/120000, 1e-7)
for _N, _v in [(1, .811), (2, .901), (4, .950), (16, .987)]:
    check(f"Mercer diagonal at x=1, N={_N}", sum(8/((2*k-1)**2*pi**2) for k in range(1, _N+1)), _v, 6e-4)
check("first three KL modes carry 93%", 8/pi**2*(1+1/9+1/25), 0.93, 4e-3)
_n = 3000; _h = 1/(_n+1); _x = _np.arange(1, _n+1)*_h
_ev = _la.eigvalsh(_T(_n)/_h**2+_np.diag(60*_x), subset_by_index=[0, 3])
for _k, _v in enumerate([36.2, 70.4, 119.5, 188.3]): check(f"q=60x eigenvalue {_k+1}", _ev[_k], _v, 0.06)
check("lambda_14 upper bound", 196*pi**2+60, 1994.4, 0.05); check("lambda_15 lower bound", 225*pi**2, 2220.7, 0.05)
check_true("exactly 318 modes below 10^6", int(_np.floor(_np.sqrt(1e6-60)/pi)) == 318 == int(_np.floor(1e3/pi)))
check("ten beads: top rescaled eigenvalue", 484*_np.sin(10*pi/22)**2, 474.2, 0.05)
check("b_- for 1+xy", (-2-sqrt(13))/3, -1.869, 5e-4); check("b_+ for 1+xy", (-2+sqrt(13))/3, 0.535, 5e-4)
# round 3: adding an edge to the path 1-2-3 (Exercise ex:graphlaplacian)
_Lp = _np.array([[1,-1,0],[-1,2,-1],[0,-1,1]], float); _Lt = 3*_np.eye(3) - _np.ones((3,3))
_mp = _np.linalg.eigvalsh(_Lp); _mt = _np.linalg.eigvalsh(_Lt)
check_true("path 0,1,3 and triangle 0,3,3", _np.allclose(_mp, [0,1,3]) and _np.allclose(_mt, [0,3,3]))
check_true("triangle = path + (e1-e3)(e1-e3)^T", _np.allclose(_Lt - _Lp, _np.outer([1,0,-1],[1,0,-1])))
check_true("interlacing mu_k <= mu'_k <= mu_{k+1}", all(_mp[k] - 1e-12 <= _mt[k] <= (_mp[k+1] if k < 2 else 9) + 1e-12 for k in range(3)))
finish()
