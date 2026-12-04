#!/usr/bin/env python3
"""Volume 8, Chapter 3: the opening questions, the figure's Rayleigh quotient, interlacing, Weyl, Schur, Horn's
algorithm, Hoffman-Wielandt, and the exercises with numbers in them."""
from math import cos, sin, pi, sqrt
import itertools
import numpy as np
from common import check, check_true, finish
rng = np.random.default_rng(8)
def herm(n):
    M = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); return (M + M.conj().T) / 2
ev = lambda A: np.sort(np.linalg.eigvalsh(A))[::-1]
def majorised(d, lam, tol=1e-9):
    d, lam = np.sort(d)[::-1], np.sort(lam)[::-1]
    return all(d[:k].sum() <= lam[:k].sum() + tol for k in range(1, len(d))) and abs(d.sum() - lam.sum()) < tol
check_true("(3,0,0) is not majorised by (2,2,-1)", not majorised(np.array([3., 0, 0]), np.array([2., 2, -1])))
check_true("(1,1,1) is majorised by (3,0,0)", majorised(np.ones(3), np.array([3., 0, 0])))
check_true("all-ones 3x3 has eigenvalues 3,0,0", np.allclose(ev(np.ones((3, 3))), [3, 0, 0]))
# Figure: eigenvalues 3 and 1, top eigenvector at angle pi/6
u = np.array([cos(pi / 6), sin(pi / 6)]); v = np.array([-sin(pi / 6), cos(pi / 6)])
A = 3 * np.outer(u, u) + np.outer(v, v)
for th in (0.0, 0.4, 1.3, 2.9):
    x = np.array([cos(th), sin(th)])
    check(f"Rayleigh quotient at {th}", x @ A @ x, 3 * cos(th - pi / 6) ** 2 + sin(th - pi / 6) ** 2, 1e-12)
for trial in range(40):
    n = int(rng.integers(2, 8)); A, B = herm(n), herm(n); a, b, s = ev(A), ev(B), ev(A + B)
    m = int(rng.integers(1, n + 1)); c = ev(A[:m, :m])
    check_true("interlacing", all(a[k] + 1e-9 >= c[k] >= a[k + n - m] - 1e-9 for k in range(m)))
    check_true("Weyl", all(s[i + j] <= a[i] + b[j] + 1e-9 for i in range(n) for j in range(n) if i + j < n))
    check_true("stability", np.all(np.abs(s - a) <= max(abs(b[0]), abs(b[-1])) + 1e-9))
    check_true("Schur majorisation", majorised(np.diag(A).real, a))
    check_true("Hoffman-Wielandt (Hermitian)", np.sum((a - b) ** 2) <= np.linalg.norm(A - B) ** 2 + 1e-9)
    check_true("von Neumann trace", np.trace(A @ B).real <= a @ b + 1e-9)
    k = int(rng.integers(1, n + 1)); Q = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))[0][:, :k]
    check_true("Ky Fan", np.trace(Q.conj().T @ A @ Q).real <= a[:k].sum() + 1e-9)
    w = rng.normal(size=n) + 1j * rng.normal(size=n); r = ev(A + np.outer(w, w.conj()))
    check_true("rank-one interlacing", all(r[k] >= a[k] - 1e-9 for k in range(n)) and all(r[k] <= a[k - 1] + 1e-9 for k in range(1, n)))
# Hoffman-Wielandt for normal matrices, best permutation by brute force
for trial in range(10):
    n = 4
    def normal():
        Q = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))[0]
        return Q @ np.diag(rng.normal(size=n) + 1j * rng.normal(size=n)) @ Q.conj().T
    A, B = normal(), normal(); al, be = np.linalg.eigvals(A), np.linalg.eigvals(B)
    best = min(sum(abs(al[i] - be[p[i]]) ** 2 for i in range(n)) for p in itertools.permutations(range(n)))
    check_true("Hoffman-Wielandt (normal)", best <= np.linalg.norm(A - B) ** 2 + 1e-9)
# Horn's algorithm as in the proof
def horn(d, lam):
    d, lam = np.sort(d)[::-1], np.sort(lam)[::-1]; n = len(d)
    if n == 1: return np.array([[lam[0]]])
    k = next(k for k in range(n - 1) if lam[k] + 1e-12 >= d[0] >= lam[k + 1] - 1e-12)
    c2 = 1.0 if lam[k] == lam[k + 1] else (d[0] - lam[k + 1]) / (lam[k] - lam[k + 1])
    c, s = sqrt(c2), sqrt(1 - c2)
    lamp = np.concatenate([lam[:k], [lam[k] + lam[k + 1] - d[0]], lam[k + 2:]])
    r = np.zeros(n - 1); r[k] = c * s * (lam[k] - lam[k + 1])
    M = np.zeros((n, n)); M[0, 0] = d[0]
    sub = horn(d[1:], lamp)
    # find Q' with Q' diag(lamp) Q'^T = sub
    wl, Vl = np.linalg.eigh(sub); order = np.argsort(wl)[::-1]; Vl = Vl[:, order]
    idx = np.argsort(lamp)[::-1]; Qp = np.zeros((n - 1, n - 1)); Qp[:, idx] = Vl
    M[1:, 1:] = sub; M[1:, 0] = Qp @ r; M[0, 1:] = Qp @ r
    return M
for d, lam in (([2, 1, 0], [3, 0, 0]), ([1, 1, 1], [3, 0, 0]), ([1, 0.5, 0.5, 0], [1.5, 1, 0, -0.5])):
    M = horn(np.array(d, float), np.array(lam, float))
    check_true(f"Horn: diagonal {d}, eigenvalues {lam}", np.allclose(np.sort(np.diag(M)), np.sort(d)) and np.allclose(ev(M), np.sort(lam)[::-1]))
M = np.array([[2, sqrt(2), 0], [sqrt(2), 1, 0], [0, 0, 0]])
check_true("ex:hornsmall matrix has eigenvalues 3,0,0", np.allclose(ev(M), [3, 0, 0]))
check_true("(2,2,-1) is not majorised by (3,0,0)", not majorised(np.array([2., 2, -1]), np.array([3., 0, 0])))
# path graph eigenvalues
for n in (2, 5, 9):
    A = np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1)
    check_true(f"path P_{n}", np.allclose(ev(A), [2 * cos(k * pi / (n + 1)) for k in range(1, n + 1)]))
# ex:nonnormal
e = 0.01; w = np.linalg.eigvals(np.array([[0, 1], [e, 0]]))
check_true("nonnormal: eigenvalues +-sqrt(eps)", np.allclose(sorted(w.real), [-sqrt(e), sqrt(e)]))
# ex:bordered
lam = np.array([5., 3, 1, -2]); mu = np.array([4., 2, 0])
f = lambda x: np.prod(x - lam); gp = lambda i: np.prod([mu[i] - mu[l] for l in range(3) if l != i])
r = np.array([-f(mu[i]) / gp(i) for i in range(3)]); c = lam.sum() - mu.sum()
check_true("bordered: r_i > 0", np.all(r > 0))
M = np.zeros((4, 4)); M[:3, :3] = np.diag(mu); M[:3, 3] = np.sqrt(r); M[3, :3] = np.sqrt(r); M[3, 3] = c
check_true("bordered matrix has the prescribed spectrum", np.allclose(ev(M), lam))
# --- numbers added in the rewrite ---
# opening: x^T A x = 2 + sin 2theta for A = (2 1;1 2)
A2 = np.array([[2., 1], [1, 2]])
for th in (0.0, 0.3, pi / 4, -pi / 4, 2.0):
    x = np.array([cos(th), sin(th)]); check(f"opening quotient at {th}", x @ A2 @ x, 2 + sin(2 * th), 1e-12)
check_true("A e1 = (2,1)", np.allclose(A2 @ [1, 0], [2, 1]))
# rotation example
R = np.array([[0, -1], [1, 0]], complex)
check_true("R(1,-i) = i(1,-i)", np.allclose(R @ [1, -1j], 1j * np.array([1, -1j])))
check_true("R(1,i) = -i(1,i)", np.allclose(R @ [1, 1j], -1j * np.array([1, 1j])))
check_true("(1,-i) orthogonal to (1,i)", abs(np.vdot([1, 1j], [1, -1j])) < 1e-12)
N = np.array([[1., 1], [0, 1]])
check_true("shear NN* and N*N", np.allclose(N @ N.T, [[2, 1], [1, 1]]) and np.allclose(N.T @ N, [[1, 1], [1, 2]]))
# square root example
S = 0.5 * np.array([[sqrt(3) + 1, sqrt(3) - 1], [sqrt(3) - 1, sqrt(3) + 1]])
check_true("sqrt(A)^2 = A", np.allclose(S @ S, A2))
# plane through diag(3,2,1)
D = np.diag([3., 2, 1]); P = np.column_stack([np.array([1, -1, 0]) / sqrt(2), np.array([1, 1, -2]) / sqrt(6)])
B = P.T @ D @ P
check_true("compression matrix", np.allclose(B, [[2.5, 1 / (2 * sqrt(3))], [1 / (2 * sqrt(3)), 1.5]]))
check("compression top eigenvalue", ev(B)[0], 2 + 1 / sqrt(3), 1e-12); check("compression ~2.577", ev(B)[0], 2.577, 5e-4)
check("compression bottom eigenvalue", ev(B)[1], 2 - 1 / sqrt(3), 1e-12); check("compression ~1.423", ev(B)[1], 1.423, 5e-4)
# turning one summand
for th in np.linspace(0, pi, 13):
    u = np.array([cos(th), sin(th)]); M = np.diag([2., 0]) + 2 * np.outer(u, u)
    check_true(f"eigenvalues 2+-2|cos| at {th:.2f}", np.allclose(ev(M), [2 + 2 * abs(cos(th)), 2 - 2 * abs(cos(th))]))
# Birkhoff example
Sd = np.array([[.5, .5, 0], [.5, .25, .25], [0, .25, .75]]); Cc = np.abs(np.subtract.outer(range(3), range(3)))
check_true("S doubly stochastic", np.allclose(Sd.sum(0), 1) and np.allclose(Sd.sum(1), 1))
check("cost of S", (Cc * Sd).sum(), 1.5, 1e-12)
S1 = np.array([[1, 0, 0], [0, .75, .25], [0, .25, .75]]); check("cost after first cycle", (Cc * S1).sum(), 0.5, 1e-12)
check_true("majorisation (2,2,2) < (3,2,1)", majorised(np.array([2., 2, 2]), np.array([3., 2, 1])))
Mh = np.array([[2., 1, 0], [1, 2, 0], [0, 0, 2]]); check_true("hexagon centre matrix has spectrum (3,2,1)", np.allclose(ev(Mh), [3, 2, 1]))
for ph in (0.2, 0.7, 1.3):
    Q = np.eye(3); Q[:2, :2] = [[cos(ph), -sin(ph)], [sin(ph), cos(ph)]]
    Mr = Q @ np.diag([3., 1, 2]) @ Q.T
    check_true(f"rotated diagonal at {ph}", np.allclose(np.diag(Mr), [1 + 2 * cos(ph) ** 2, 1 + 2 * sin(ph) ** 2, 2]))
# pairing example
check("||diag(3,1) - (2 1;1 2)||_F^2", np.linalg.norm(np.diag([3., 1]) - A2) ** 2, 4, 1e-12)
check("||diag(1,-1) - R||_F^2", np.linalg.norm(np.diag([1., -1]) - R) ** 2, 4, 1e-12)
check("pairing 1-i, -1+i", abs(1 - 1j) ** 2 + abs(-1 + 1j) ** 2, 4, 1e-12)
# workshop: stars
for n in (2, 3, 4, 10, 101):
    St = np.zeros((n, n)); St[0, 1:] = St[1:, 0] = 1
    e = ev(St); check(f"star on {n} vertices: lambda_1", e[0], sqrt(n - 1), 1e-9)
    check_true(f"star on {n}: middle eigenvalues zero", np.allclose(e[1:-1], 0))
    x = np.ones(n); x[0] = sqrt(n - 1); check_true(f"star eigenvector on {n}", np.allclose(St @ x, sqrt(n - 1) * x))
check("star 101: average degree", 200 / 101, 1.98, 5e-3)
for n in (3, 4, 7):
    K = np.ones((n, n)) - np.eye(n); check_true(f"K_{n} spectrum", np.allclose(ev(K), [n - 1] + [-1] * (n - 1)))
# exercise locate
T = np.array([[4., 1, 0], [1, 3, 1], [0, 1, 2]]); e = ev(T)
check_true("T eigenvalues 3+-sqrt3, 3", np.allclose(e, [3 + sqrt(3), 3, 3 - sqrt(3)]))
check_true("T bounds", e[0] >= (7 + sqrt(5)) / 2 and (7 - sqrt(5)) / 2 <= e[1] <= (5 + sqrt(5)) / 2 and e[2] <= (5 - sqrt(5)) / 2)
check_true("corners", np.allclose(ev(T[:2, :2]), [(7 + sqrt(5)) / 2, (7 - sqrt(5)) / 2]) and np.allclose(ev(T[1:, 1:]), [(5 + sqrt(5)) / 2, (5 - sqrt(5)) / 2]))
# exercise bipartite
for a, b in ((1, 9), (2, 8), (3, 5)):
    K = np.zeros((a + b, a + b)); K[:a, a:] = 1; K[a:, :a] = 1; e = ev(K)
    check_true(f"K_{a},{b} spectrum", np.allclose(e, [sqrt(a * b)] + [0] * (a + b - 2) + [-sqrt(a * b)]))
# bordered example numbers r = (9/4, 3, 15/4), c = 1
check_true("bordered residues", np.allclose(r, [9 / 4, 3, 15 / 4]) and abs(c - 1) < 1e-12)
# path n=5 and n=4
check_true("A_5 and A_4 spectra", np.allclose(ev(np.diag(np.ones(4), 1) + np.diag(np.ones(4), -1)), [sqrt(3), 1, 0, -1, -sqrt(3)]))
check("ex:v8c03d shift at 0.1", sqrt(1.01) - 1, 0.005, 2e-4)
# round 2: opening box answered at once: all-ones 3x3 has diagonal (1,1,1) and spectrum (3,0,0)
import numpy as _np
_ev = sorted(_np.linalg.eigvalsh(_np.ones((3, 3))), reverse=True)
check_true("all-ones 3x3 spectrum (3,0,0)", _np.allclose(_ev, [3, 0, 0]))
finish()
