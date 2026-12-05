#!/usr/bin/env python3
"""Volume 8, Appendix D (Inner Products and Projections): the numbers printed in the text, the examples,
the workshop, the figures and the exercises."""
from math import sqrt, comb, factorial, log10, isclose, cos, pi, acos, degrees
from fractions import Fraction as F
import numpy as np
import sympy as sp
from common import check, check_true, finish

# shadow example
x = np.array([1., 2, 2]); y = np.array([3., 0, 4])
check("<x,y> = 11", x @ y, 11, 0); p = (x @ y) / (y @ y) * y
check("|p| = 2.2", np.linalg.norm(p), 2.2, 1e-12); check("|x-p|^2 = 4.16", np.linalg.norm(x - p) ** 2, 4.16, 1e-12)
check("angle ~ 42.8 deg", degrees(acos(11 / 15)), 42.8, 0.05)
# taxicab parallelogram law
check_true("l1: 4+4 != 2+2", 2 ** 2 + 2 ** 2 == 8 and 2 * 1 + 2 * 1 == 4)
# orthonormal coordinates of (4,7)
e1 = np.array([1, 1]) / sqrt(2); e2 = np.array([1, -1]) / sqrt(2); v = np.array([4., 7])
check("coord 11/sqrt2", v @ e1, 11 / sqrt(2), 1e-12); check("coord -3/sqrt2", v @ e2, -3 / sqrt(2), 1e-12)
check("121/2+9/2 = 65", (v @ e1) ** 2 + (v @ e2) ** 2, 65, 1e-12)
# Gram-Schmidt in R^2
A = np.array([[3., 1], [1, 2]]); Q, R = np.linalg.qr(A); R = np.diag(np.sign(np.diag(R))) @ R
check_true("R = (sqrt10, 5/sqrt10; 0, sqrt(5/2))", np.allclose(R, [[sqrt(10), 5 / sqrt(10)], [0, sqrt(5 / 2)]]))
check("diag product = |det| = 5", R[0, 0] * R[1, 1], 5, 1e-12)
# projection onto x1+x2+x3=0
xx = np.array([1., 2, 3]); n = np.ones(3); P = xx - (xx @ n) / 3 * n
check_true("P x = (-1,0,1)", np.allclose(P, [-1, 0, 1])); check("14 = 2 + 12", P @ P + 12, 14, 1e-12)
w = np.array([1., -1, 0]); check("|x-w|^2 = 18 = 12 + 6", np.sum((xx - w) ** 2), 12 + np.sum((w - P) ** 2), 1e-12)
# least squares line and residuals
A = np.array([[1., 0], [1, 1], [1, 2]]); yy = np.array([0., 1, 1]); sol = np.linalg.solve(A.T @ A, A.T @ yy)
check_true("a=1/6, b=1/2", np.allclose(sol, [1 / 6, 1 / 2])); r = yy - A @ sol
check_true("residuals -1/6, 1/3, -1/6", np.allclose(r, [-1 / 6, 1 / 3, -1 / 6])); check("SSE 1/6", r @ r, 1 / 6, 1e-12)
# weighted fit
W = np.diag([1., 2, 1]); sw = np.linalg.solve(A.T @ W @ A, A.T @ W @ yy)
check_true("weighted a=1/4, b=1/2", np.allclose(sw, [.25, .5])); rw = yy - A @ sw
check_true("weighted residuals", np.allclose(rw, [-.25, .25, -.25])); check("weighted SSE 1/4", rw @ W @ rw, .25, 1e-12)
# Gram example
v1 = np.array([1., 1, 0]); v2 = np.array([1., 0, 1]); G = np.array([[v1 @ v1, v1 @ v2], [v1 @ v2, v2 @ v2]])
check("Gram det 3", np.linalg.det(G), 3, 1e-12)
M = np.column_stack([v1, v2]); minors = [np.linalg.det(M[list(I)]) for I in ((0, 1), (0, 2), (1, 2))]
check_true("minors -1,1,1", np.allclose(minors, [-1, 1, 1]))
check("distance of (0,0,1) = 1/sqrt3", sqrt(np.linalg.det(np.column_stack([v1, v2, [0, 0, 1]]) .T @ np.column_stack([v1, v2, [0, 0, 1]])) / 3), 1 / sqrt(3), 1e-12)
# Cauchy 2x2 and Hilbert
check("det H_2 = 1/12", np.linalg.det(np.array([[1, .5], [.5, 1 / 3]])), 1 / 12, 1e-14)
def H(n): return sp.Matrix(n, n, lambda i, j: sp.Rational(1, i + j + 1))
c = lambda n: sp.prod([sp.factorial(k) for k in range(1, n)])
for n, inv in ((1, 1), (2, 12), (3, 2160), (4, 6048000)):
    check_true(f"1/det H_{n} = {inv}", 1 / H(n).det() == inv); check_true(f"det H_{n} = c^4/c_2n", H(n).det() == c(n) ** 4 / c(2 * n))
check("det H_4 ~ 1.65e-7", 1 / 6048000, 1.65e-7, 5e-10)
t = sp.symbols('t')
for n, printed in ((1, 1 / (2 * sqrt(3))), (2, 1 / (6 * sqrt(5)))):
    d = 1 / (comb(2 * n, n) * sqrt(2 * n + 1)); check(f"d_{n}", d, printed, 1e-12)
    # direct: Gram ratio
    G1 = sp.Matrix(n + 1, n + 1, lambda i, j: sp.Rational(1, i + j + 1))
    check(f"d_{n} from Gram ratio", float(sp.sqrt(G1.det() / H(n).det())), d, 1e-12)
check("d_1 ~ 0.289", 1 / (2 * sqrt(3)), 0.289, 5e-4); check("d_2 ~ 0.075", 1 / (6 * sqrt(5)), 0.075, 5e-4)
# figure hilbertdist coordinates
for n, yv in enumerate([0.000, -0.540, -1.128, -1.724, -2.322, -2.922, -3.523, -4.124, -4.725, -5.326, -5.928]):
    check(f"fig log10 d_{n}", log10(1 / (comb(2 * n, n) * sqrt(2 * n + 1))), yv, 6e-4)
# orthogonal polynomials on [-1,1]
ip = lambda f, g: sp.integrate(f * g, (t, -1, 1))
p2 = t ** 2 - sp.Rational(1, 3); check_true("p2 orthogonal to 1,t", ip(p2, 1) == 0 and ip(p2, t) == 0)
check_true("||p2||^2 = 8/45", ip(p2, p2) == sp.Rational(8, 45))
P2 = sp.diff((t ** 2 - 1) ** 2, t, 2) / 8; check_true("P2 = 3/2 p2", sp.expand(P2 - sp.Rational(3, 2) * p2) == 0)
check_true("beta_1 = 1/3", ip(t, t) / ip(1, 1) == sp.Rational(1, 3))
beta2 = ip(p2, p2) / ip(t, t); check_true("beta_2 = 4/15", beta2 == sp.Rational(4, 15))
p3 = sp.expand(t * p2 - beta2 * t); check_true("p3 = t^3 - 3t/5", p3 == t ** 3 - sp.Rational(3, 5) * t)
J = np.array([[0, 1 / sqrt(3)], [1 / sqrt(3), 0]]); check_true("Jacobi eigenvalues +-1/sqrt3", np.allclose(np.linalg.eigvalsh(J), [-1 / sqrt(3), 1 / sqrt(3)]))
# two-node rule
f = t ** 3 + t ** 2 + 1; s = 1 / sp.sqrt(3)
check_true("cubic integral 8/3 = rule", sp.integrate(f, (t, -1, 1)) == sp.Rational(8, 3) and sp.simplify(f.subs(t, -s) + f.subs(t, s) - sp.Rational(8, 3)) == 0)
check("f(-1/sqrt3) ~ 1.141", float(f.subs(t, -s)), 1.141, 5e-4); check("f(1/sqrt3) ~ 1.526", float(f.subs(t, s)), 1.526, 5e-4)
check_true("t^4: rule 2/9, integral 2/5", sp.simplify(2 * s ** 4) == sp.Rational(2, 9) and sp.integrate(t ** 4, (t, -1, 1)) == sp.Rational(2, 5))
# three-node rule
nodes, wts = np.polynomial.legendre.leggauss(3)
check_true("3-node nodes and weights", np.allclose(nodes, [-sqrt(.6), 0, sqrt(.6)]) and np.allclose(wts, [5 / 9, 8 / 9, 5 / 9]))
check("G3(t^6) = 6/25", wts @ nodes ** 6, 6 / 25, 1e-14); check("t^6 error 8/175", 2 / 7 - wts @ nodes ** 6, 8 / 175, 1e-14)
check_true("int p3^2 = 8/175", ip(p3, p3) == sp.Rational(8, 175))
# adjoint for <x,y>_G, G = diag(2,1)
Gm = np.diag([2., 1]); Am = np.array([[0., 1], [0, 0]]); Ast = np.linalg.inv(Gm) @ Am.T @ Gm
check_true("adjoint (0 0; 2 0)", np.allclose(Ast, [[0, 0], [2, 0]]))
ev = np.linalg.eigvals(np.linalg.inv(Gm) @ np.array([[0., 1], [1, 0]])); check_true("G^{-1}S eigenvalues +-1/sqrt2", np.allclose(sorted(ev.real), [-1 / sqrt(2), 1 / sqrt(2)]) and np.allclose(ev.imag, 0))
# Cholesky example
Rc = np.linalg.cholesky(np.array([[4., 2], [2, 5]])).T; check_true("Cholesky R = (2 1; 0 2)", np.allclose(Rc, [[2, 1], [0, 2]]))
# workshop: three fits
X = np.array([0., 1, 2]); Y = np.array([0., 1, 1]); D = np.column_stack([X - X.mean(), Y - Y.mean()]); S = D.T @ D
check_true("scatter matrix (2 1; 1 2/3)", np.allclose(S, [[2, 1], [1, 2 / 3]]))
lam = np.linalg.eigvalsh(S); check_true("eigenvalues (4 -+ sqrt13)/3", np.allclose(lam, [(4 - sqrt(13)) / 3, (4 + sqrt(13)) / 3]))
check("~0.131", lam[0], 0.131, 5e-4); check("~2.535", lam[1], 2.535, 5e-4)
m = (sqrt(13) - 2) / 3; check("perp slope ~0.535", m, 0.535, 5e-4)
def perp(sl, ic): return np.sum((Y - sl * X - ic) ** 2) / (1 + sl ** 2)
check("perp min = lambda_min", perp(m, 2 / 3 - m), lam[0], 1e-12)
check("vertical line perp sum 2/15", perp(.5, 1 / 6), 2 / 15, 1e-12); check("horizontal line perp sum 2/13", perp(2 / 3, 0), 2 / 13, 1e-12)
dx = np.linalg.lstsq(np.column_stack([np.ones(3), Y]), X, rcond=None)[0]; check_true("x on y: x = 0 + 1.5 y", np.allclose(dx, [0, 1.5]))
# exercises
check_true("ex polar/QR: |det A| = 2", isclose(abs(np.linalg.det(np.array([[1, 1, 0], [1, 0, 1], [0, 1, 1.]]))), 2))
xs = np.array([-2., -1, 0, 1, 2]); ys = np.array([3., 1, 0, 1, 4]); V = np.column_stack([np.ones(5), xs, xs ** 2])
check_true("parabola (3/35,1/5,6/7)", np.allclose(np.linalg.lstsq(V, ys, rcond=None)[0], [3 / 35, 1 / 5, 6 / 7]))
check_true("distpoly error 1/180", sp.integrate((t ** 2 - t + sp.Rational(1, 6)) ** 2, (t, 0, 1)) == sp.Rational(1, 180))
c_ = sp.symbols('c'); q = sp.integrate((1 + c_ * t * (1 - t)) ** 2, (t, 0, 1))
check_true("least-norm interpolant: min 1/6 at c=-5", sp.solve(sp.diff(q, c_), c_) == [-5] and q.subs(c_, -5) == sp.Rational(1, 6))
check_true("mean square (1,2,6): 41/3, variance 14/3", F(41, 3) - 9 == F(14, 3) == F(4 + 1 + 9, 3))
X4 = np.array([0., 1, 2, 3]); Y4 = np.array([0., 0, 2, 2]); D4 = np.column_stack([X4 - X4.mean(), Y4 - Y4.mean()]); S4 = D4.T @ D4
check_true("tls scatter (5 4; 4 4)", np.allclose(S4, [[5, 4], [4, 4]])); l4 = np.linalg.eigvalsh(S4)
check("tls slope (sqrt65-1)/8 ~ 0.883", (l4[1] - 5) / 4, 0.883, 5e-4); check("tls min ~0.469", l4[0], 0.469, 5e-4)
check_true("tls slope between 0.8 and 1", 0.8 < (sqrt(65) - 1) / 8 < 1)
check("Chebyshev weights pi/n integrate T_0", 5 * pi / 5, pi, 1e-12)
# --- round 2: two compromises in the workshop
check("average of the regression slopes", (0.5 + 2 / 3) / 2, 0.583, 5e-4)
from math import atan, tan, degrees
check("angle of slope 1/2 in degrees", degrees(atan(0.5)), 26.6, 0.05); check("angle of slope 2/3", degrees(atan(2 / 3)), 33.7, 0.05)
check("slope of the average angle", tan((atan(0.5) + atan(2 / 3)) / 2), 0.580, 5e-4)
finish()
