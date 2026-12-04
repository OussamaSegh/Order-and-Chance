#!/usr/bin/env python3
"""Volume 8, Appendix E (Inequalities between Matrices): the numbers printed in the text, the examples,
the workshop, the figures and the exercises."""
import itertools
from math import sqrt, log2, log10, pi
from fractions import Fraction as F
import numpy as np
import sympy as sp
from common import check, check_true, finish

psd = lambda M, tol=1e-12: np.all(np.linalg.eigvalsh(M) >= -tol)
# opening: 2x2 max det 2
check_true("2x2 sign matrix (1 1;-1 1) det 2", np.isclose(np.linalg.det(np.array([[1., 1], [-1, 1]])), 2))
# three ways
M2 = np.array([[2., 1], [1, 2]]); check_true("eigenvalues 1,3", np.allclose(np.linalg.eigvalsh(M2), [1, 3]))
# squaring counterexample (exact)
A = sp.Matrix([[2, 1], [1, 1]]); B = sp.diag(sp.Rational(9, 10), sp.Rational(1, 20))
check_true("det(A-B) = 9/200", (A - B).det() == sp.Rational(9, 200)); check_true("(A-B)11 = 11/10", (A - B)[0, 0] == sp.Rational(11, 10))
check_true("det(A^2-B^2) = -25219/40000", (A ** 2 - B ** 2).det() == sp.Rational(-25219, 40000))
check_true("A^2 = (5 3;3 2)", A ** 2 == sp.Matrix([[5, 3], [3, 2]]))
# random checks of the order facts
rng = np.random.default_rng(8)
for _ in range(30):
    X = rng.normal(size=(4, 4)); Bm = X @ X.T + .1 * np.eye(4); Y = rng.normal(size=(4, 4)); Am = Bm + Y @ Y.T
    check_true("inverse reverses order", psd(np.linalg.inv(Bm) - np.linalg.inv(Am), 1e-9))
    sq = lambda M: (lambda w, V: V @ np.diag(np.sqrt(w)) @ V.T)(*np.linalg.eigh(M))
    check_true("square root keeps order", psd(sq(Am) - sq(Bm), 1e-9))
# Schur complement example
M = np.array([[2., 1, 1], [1, 2, 1], [1, 1, 2]]); S = M[1:, 1:] - np.outer(M[1:, 0], M[0, 1:]) / 2
check_true("M/A = (3/2 1/2;1/2 3/2)", np.allclose(S, [[1.5, .5], [.5, 1.5]])); check("det M/A = 2", np.linalg.det(S), 2, 1e-12)
check("det M = 4", np.linalg.det(M), 4, 1e-12); check_true("eig M = 1,1,4", np.allclose(np.linalg.eigvalsh(M), [1, 1, 4]))
check_true("eig M/A = 1,2", np.allclose(np.linalg.eigvalsh(S), [1, 2]))
# Sylvester example
u = np.array([1., 2]); v = np.array([3., 4]); check("det(I+uv^T) = 12", np.linalg.det(np.eye(2) + np.outer(u, v)), 12, 1e-12)
# Hadamard examples
check_true("Hadamard: det M = 4 <= 8", 4 <= 8); check("3^(3/2) ~ 5.196", 3 ** 1.5, 5.196, 5e-4)
check("3x3 sign matrix det 4", np.linalg.det(np.array([[1., 1, 1], [1, -1, 1], [1, 1, -1]])), 4, 1e-12)
check("volume example det 5", np.linalg.det(np.array([[3., 1], [1, 2]])), 5, 1e-12); check("sqrt50 ~ 7.07", sqrt(50), 7.07, 5e-3)
check_true("Fischer: 4 <= 2*3", np.isclose(np.linalg.det(M), 4) and np.isclose(2 * np.linalg.det(M[1:, 1:]), 6))
# Minkowski example
f = lambda t: sqrt((4 - 3 * t) * (1 + 3 * t))
check("det(tA+(1-t)B)^(1/2) at 1/2 = 2.5", np.sqrt(np.linalg.det(.5 * np.diag([1., 4]) + .5 * np.diag([4., 1]))), 2.5, 1e-12)
for tt in np.linspace(0, 1, 21): check(f"fig minkowski t={tt:.2f}", np.sqrt(np.linalg.det(tt * np.diag([1., 4]) + (1 - tt) * np.diag([4., 1]))), f(tt), 1e-12)
for _ in range(20):
    X = rng.normal(size=(3, 3)); Y = rng.normal(size=(3, 3)); P, Q = X @ X.T, Y @ Y.T
    check_true("Minkowski random", np.linalg.det(P + Q) ** (1 / 3) >= np.linalg.det(P) ** (1 / 3) + np.linalg.det(Q) ** (1 / 3) - 1e-9)
# Schur product example
Aa = np.array([[1., 1], [1, 2]]); Bb = np.array([[2., 1], [1, 1]])
check_true("AB = (3 2;4 3)", np.allclose(Aa @ Bb, [[3, 2], [4, 3]])); check_true("A o B eig 1,3", np.allclose(np.linalg.eigvalsh(Aa * Bb), [1, 3]))
# Gaussian kernel on 0,1,2
x = np.array([0., 1, 2]); G = np.exp(-(x[:, None] - x[None, :]) ** 2)
check_true("Gaussian eigenvalues ~0.49,0.98,1.53", np.allclose(np.linalg.eigvalsh(G), [0.49, 0.98, 1.53], atol=5e-3))
# Gershgorin example
Gm = np.array([[7., 1, 0], [1, 3, 1], [0, 1, 0]]); ev = np.linalg.eigvalsh(Gm)
check("det = -7", np.linalg.det(Gm), -7, 1e-12)
for e, p in zip(ev, (-0.315, 3.071, 7.244)): check(f"eigenvalue {p}", e, p, 5e-4)
check_true("one eigenvalue per interval", -1 <= ev[0] <= 1 and 1 <= ev[1] <= 5 and 6 <= ev[2] <= 8)
# Hilbert matrices
Hm = lambda N: 1 / (np.arange(N)[:, None] + np.arange(N)[None, :] + 1.0)
check("lambda_max(H_2) = (4+sqrt13)/6", np.linalg.eigvalsh(Hm(2))[-1], (4 + sqrt(13)) / 6, 1e-12)
for N, p in ((2, 1.268), (3, 1.408), (10, 1.752), (100, 2.183), (1000, 2.443)):
    check(f"lambda_max(H_{N}) ~ {p}", np.linalg.eigvalsh(Hm(N))[-1], p, 5e-4)
check("gap at N=1000 ~ 0.70", pi - np.linalg.eigvalsh(Hm(1000))[-1], 0.70, 5e-3)
for N, ly, rs in ((1, 1.000, 1.000), (2, 1.268, 1.500), (3, 1.408, 1.833), (5, 1.567, 2.283), (10, 1.752, 2.929), (20, 1.907, 3.598),
                  (50, 2.076, 4.499), (100, 2.183, 5.187), (200, 2.274, 5.878), (500, 2.377, 6.793), (1000, 2.443, 7.485), (2000, 2.501, 8.178)):
    check(f"fig growth N={N}", np.linalg.eigvalsh(Hm(N))[-1], ly, 6e-4); check(f"fig row sum N={N}", sum(1 / k for k in range(1, N + 1)), rs, 6e-4)
fm = lambda y: 1 / ((1 + y) * sqrt(y + .5))
for n, p in enumerate((1.4142, 0.4082, 0.2108, 0.1336, 0.0943, 0.0711)): check(f"fig midpoint f({n})", fm(n), p, 6e-5)
from scipy.integrate import quad
check("integral of f over [-1/2,inf) = pi sqrt2", quad(fm, -.5, np.inf)[0], pi * sqrt(2), 1e-6)
check_true("row sum m=0 <= pi p_0", sum(fm(n) for n in range(200000)) <= pi * sqrt(2))
# workshop: maximal determinants of sign matrices
for n, best in ((2, 2), (3, 4), (4, 16), (5, 48)):
    bits = np.array(list(itertools.product([1., -1], repeat=(n - 1) ** 2)))
    Ms = np.ones((len(bits), n, n)); Ms[:, 1:, 1:] = bits.reshape(-1, n - 1, n - 1)
    d = np.abs(np.round(np.linalg.det(Ms))).astype(int); check_true(f"max |det| at n={n} is {best}", d.max() == best)
    check_true(f"all dets divisible by 2^{n-1} at n={n}", np.all(d % 2 ** (n - 1) == 0))
    if n == 3: check_true("n=3 determinants are 0 or 4", set(d) == {0, 4})
for n, b in ((3, 5.196), (5, 55.90), (6, 216)): check(f"n^(n/2) at {n}", n ** (n / 2), b, 6e-3)
check_true("rounded bounds 4, 48, 192, 896", [int(n ** (n / 2) // 2 ** (n - 1)) * 2 ** (n - 1) for n in (3, 5, 6, 7)] == [4, 48, 192, 896])
check_true("Ehlich-Wojtas at n=6: 160", (2 * 6 - 2) * (6 - 2) ** 2 == 160)
def greedy(n, trials, seed):
    r = np.random.default_rng(seed); best = 0
    for _ in range(trials):
        Mx = r.choice([-1., 1], size=(n, n)); dd = abs(np.linalg.det(Mx)); imp = True
        while imp:
            imp = False
            for i in range(n):
                for j in range(n):
                    Mx[i, j] *= -1; e = abs(np.linalg.det(Mx))
                    if e > dd + 1e-9: dd = e; imp = True
                    else: Mx[i, j] *= -1
        best = max(best, round(dd))
    return best
check_true("a 6x6 sign matrix with det 160 exists", greedy(6, 400, 1) == 160)
check_true("a 7x7 sign matrix with det 576 exists", greedy(7, 600, 2) == 576)
for n in range(2, 9): check(f"det(J-2I) at n={n}", np.linalg.det(np.ones((n, n)) - 2 * np.eye(n)), (n - 2) * (-2) ** (n - 1), 1e-8)
check("det(J-2I) at 5 = 48", np.linalg.det(np.ones((5, 5)) - 2 * np.eye(5)), 48, 1e-9)
for n, (y, yt) in {3: (2.3774, 2), 5: (5.8048, 5.585), 6: (7.7549, 7.3219), 7: (9.8257, 9.1699)}.items():
    check(f"fig maxdet bound n={n}", n / 2 * log2(n), y, 1e-4)
check("fig 896", log2(896), 9.8074, 1e-4); check("fig 192", log2(192), 7.585, 1e-3)
# bridge: powers of (0.9 10; 0 0.9)
Ad = np.array([[.9, 10], [0, .9]]); ent = [np.linalg.matrix_power(Ad, k)[0, 1] for k in range(1, 40)]
check("max upper-right entry 38.7", max(ent), 38.74, 5e-3); check_true("max at k=9 and k=10", np.isclose(ent[8], ent[9]) and np.argmax(ent) in (8, 9))
# exercises
eps = 0.1; Ae = np.full((3, 3), eps); np.fill_diagonal(Ae, [1, 2, 3]); mu = np.linalg.eigvalsh(Ae)[0]
check_true("|mu-1| <= 8 eps^2", abs(mu - 1) <= 8 * eps ** 2)
q = lambda xx: 2 * xx ** 2 + 2 * xx + 2; check("Schur min at x=-1/2 is 3/2", q(-.5), 1.5, 1e-12)
for n in range(1, 9):
    T = 2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1); check(f"det T_{n} = n+1", np.linalg.det(T), n + 1, 1e-9)
    check_true(f"T_{n} positive definite", np.linalg.eigvalsh(T)[0] > 0)
check_true("maxdet3 matrix after row ops", np.isclose(np.linalg.det(np.array([[1., 1, 1], [0, -2, 0], [0, 0, -2]])), 4))
# round 2
from scipy.linalg import hilbert as _hilb
check("smallest eigenvalue of H_4 about 9.7e-5", np.linalg.eigvalsh(_hilb(4))[0], 9.7e-5, 5e-7)
check("de Bruijn-Wilf pi^5/(2 log^2 1000) about 3.2", np.pi**5/(2*np.log(1000)**2), 3.2, 0.01)
check("pi - lambda_max(H_1000) about 0.70", np.pi - np.linalg.eigvalsh(_hilb(1000))[-1], 0.70, 0.005)
check("normalised cases at n = 6: 2^25", 2**((6-1)**2), 2**25, 0)
check("Gaussian matrix eigenvalues 0.49, 0.98, 1.53", float(np.abs(np.linalg.eigvalsh(np.exp(-np.subtract.outer([0,1,2],[0,1,2])**2.0)) - [0.489,0.982,1.529]).max()), 0, 0.002)

finish()
