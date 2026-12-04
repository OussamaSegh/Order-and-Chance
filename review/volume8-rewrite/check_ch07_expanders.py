#!/usr/bin/env python3
"""Volume 8, Chapter 7: tree moments (a_4 = 15, a_6 = 87 for d = 3) against the Kesten-McKay measure, the q_k polynomials,
Ihara-Bass on small graphs, K_4 (N_3 = N_4 = 24, pi(3) = 8, pi(4) = 6), the cycle zeta function, the graph prime number theorem,
|SL_2(F_p)|, the Catalan moments of the semicircle, the figure's poles (598 on |u| = 1/sqrt 2, plus 1 and 1/2), the Chernoff algebra."""
import re, pathlib
from math import comb, sqrt, pi
import numpy as np, networkx as nx, sympy as sp
from scipy.integrate import quad
from common import check, check_true, finish
root = pathlib.Path(__file__).resolve().parents[2]
x, d = sp.symbols("x d")
# q_k
q = [sp.Integer(1), x, x**2 - d]
for k in range(2, 7): q.append(sp.expand(x * q[k] - (d - 1) * q[k - 1]))
check_true("q_3 = x^3 - (2d-1) x", sp.expand(q[3] - (x**3 - (2*d - 1)*x)) == 0)
check_true("q_4 = x^4 - (3d-2)x^2 + d(d-1)", sp.expand(q[4] - (x**4 - (3*d - 2)*x**2 + d*(d - 1))) == 0)
check_true("q_6 coefficients", sp.expand(q[6] - (x**6 - (5*d - 4)*x**4 + (6*d**2 - 9*d + 3)*x**2 - d*(d - 1)**2)) == 0)
# tree closed walks by brute force on a ball of T_d, against the formulas and the measure
def tree_walks(dd, k):
    # count closed walks of length k from the root of T_dd by dynamic programming on distance
    v = {0: 1}
    for _ in range(k):
        w = {}
        for r, c in v.items():
            if r == 0: w[1] = w.get(1, 0) + dd * c
            else:
                w[r + 1] = w.get(r + 1, 0) + (dd - 1) * c; w[r - 1] = w.get(r - 1, 0) + c
        v = w
    return v.get(0, 0)
for dd in (3, 4, 5):
    check(f"d={dd}: a_4 = d(2d-1)", tree_walks(dd, 4), dd * (2*dd - 1), 0)
    check(f"d={dd}: a_6 = d(5d^2-6d+2)", tree_walks(dd, 6), dd * (5*dd**2 - 6*dd + 2), 0)
    R = 2 * sqrt(dd - 1); dens = lambda t: dd * sqrt(max(4*(dd - 1) - t*t, 0)) / (2*pi*(dd*dd - t*t))
    check(f"d={dd}: mass of nu_d", quad(dens, -R, R)[0], 1, 1e-8)
    for k in (2, 4, 6, 8):
        check(f"d={dd}: moment {k} of nu_d = closed walks", quad(lambda t: t**k * dens(t), -R, R, limit=200)[0], tree_walks(dd, k), 1e-6 * tree_walks(dd, k))
check("a_4 for d = 3", tree_walks(3, 4), 15, 0); check("a_6 for d = 3", tree_walks(3, 6), 87, 0)
# Catalan moments of the semicircle
for k in range(6):
    m = quad(lambda y: y**(2*k) * sqrt(4 - y*y) / (2*pi), -2, 2)[0]
    check(f"semicircle moment 2k={2*k} = C_k", m, comb(2*k, k) // (k + 1), 1e-8)
# Hashimoto matrix and Ihara-Bass
def hashimoto(G):
    E = [(u, v) for u, v in G.edges()] + [(v, u) for u, v in G.edges()]; idx = {e: i for i, e in enumerate(E)}
    B = np.zeros((len(E), len(E)))
    for (a, b) in E:
        for c in G[b]:
            if c != a: B[idx[(a, b)], idx[(b, c)]] = 1
    return B
def bass_ok(G):
    B = hashimoto(G); A = nx.to_numpy_array(G); n, m = len(G), G.number_of_edges()
    Q = np.diag([G.degree(v) - 1 for v in G])
    for u in (0.13, -0.37, 0.71):
        lhs = np.linalg.det(np.eye(2*m) - u*B); rhs = (1 - u*u)**(m - n) * np.linalg.det(np.eye(n) - u*A + u*u*Q)
        if abs(lhs - rhs) > 1e-8 * max(1, abs(lhs)): return False
    return True
for name, G in [("Petersen", nx.petersen_graph()), ("K_4", nx.complete_graph(4)), ("Q_3", nx.hypercube_graph(3)), ("irregular (lollipop)", nx.lollipop_graph(4, 3)), ("random 3-regular", nx.random_regular_graph(3, 12, seed=2))]:
    check_true(f"Ihara-Bass (with Q) on {name}", bass_ok(G))
B = hashimoto(nx.complete_graph(4))
N = {k: round(np.trace(np.linalg.matrix_power(B, k))) for k in range(1, 9)}
check("K_4: N_3", N[3], 24, 0); check("K_4: N_4", N[4], 24, 0); check_true("K_4: N_1 = N_2 = 0", N[1] == N[2] == 0)
def prims(N, K):
    pr = {}
    for k in range(1, K + 1): pr[k] = (N[k] - sum(l * pr[l] for l in range(1, k) if k % l == 0)) // k
    return pr
pr = prims(N, 8); check("K_4: pi(3)", pr[3], 8, 0); check("K_4: pi(4)", pr[4], 6, 0)
mu = np.roots([1, 1, 2])[0]; check("mu^3 + conj = 5", (mu**3 + np.conj(mu)**3).real, 5, 1e-12); check("mu^4 + conj = 1", (mu**4 + np.conj(mu)**4).real, 1, 1e-12)
# cycle zeta
for n in (5, 6):
    B = hashimoto(nx.cycle_graph(n)); u = sp.symbols("u")
    ok = all(abs(np.linalg.det(np.eye(2*n) - t*B) - (1 - t**n)**2) < 1e-10 for t in (0.3, -0.6, 0.9))
    check_true(f"C_{n}: det(I - uB) = (1-u^n)^2", ok)
# graph prime number theorem on Petersen (Ramanujan, non-bipartite, q = 2)
P = nx.petersen_graph(); B = hashimoto(P); n = 10; qq = 2
N = {k: round(np.trace(np.linalg.matrix_power(B, k))) for k in range(1, 21)}; pr = prims(N, 20)
check_true("Petersen: |pi(k) - q^k/k| <= 6 n q^(k/2)/k for 2 <= k <= 20", all(abs(pr[k] - qq**k / k) <= 6*n*qq**(k/2) / k for k in range(2, 21)))
# SL_2(F_p)
for p in (3, 5, 7):
    import itertools
    G = [(a, b, c, e) for a, b, c, e in itertools.product(range(p), repeat=4) if (a*e - b*c) % p == 1]
    check(f"|SL_2(F_{p})| = p(p^2-1)", len(G), p*(p*p - 1), 0)
    mul = lambda X, Y: ((X[0]*Y[0] + X[1]*Y[2]) % p, (X[0]*Y[1] + X[1]*Y[3]) % p, (X[2]*Y[0] + X[3]*Y[2]) % p, (X[2]*Y[1] + X[3]*Y[3]) % p)
    gens = [(1, 1, 0, 1), (1, p - 1, 0, 1), (1, 0, 1, 1), (1, 0, p - 1, 1)]
    seen = {(1, 0, 0, 1)}; fr = [(1, 0, 0, 1)]
    while fr:
        nf = []
        for g in fr:
            for s in gens:
                h = mul(s, g)
                if h not in seen: seen.add(h); nf.append(h)
        fr = nf
    check_true(f"U, L generate SL_2(F_{p})", len(seen) == p*(p*p - 1))
# the figure: right panel poles
t = (root / "volume8-analysis/figures/ch09-kestenmckay.tex").read_text()
pts = re.findall(r"\\fill\[([^\]]*)\] \(([\d.-]+),([\d.-]+)\) circle \(([\d.]+)pt\)", t)
r = [np.hypot(float(a) - 8.6, float(b)) / 2.5 for c, a, b, s in pts if float(a) > 5.7]
check("figure: poles on |u| = 1/sqrt2", sum(abs(v - 1/sqrt(2)) < 2e-3 for v in r), 598, 0)
check_true("figure: the two others at 1 and 1/2", sorted(round(v, 3) for v in r if abs(v - 1/sqrt(2)) >= 2e-3) == [0.5, 1.0])
check("figure: 598 + 2 = 2n poles from det(I - uA + 2u^2 I), n = 300", len(r), 600, 0)
# Chernoff algebra: the exponent with r = eps(1 - alpha)/10
eps, al = sp.symbols("epsilon alpha", positive=True); rr = eps*(1 - al)/10
check_true("Chernoff exponent = -eps^2 (1-alpha) t/20", sp.simplify(-rr*eps + 5*rr**2/(1 - al) + eps**2*(1 - al)/20) == 0)
# rewrite: Petersen walk, bit budget, degree 63, Petersen prime cycles, cube N_4
from fractions import Fraction as Fr
Pg = nx.petersen_graph(); M = [[Fr(0), Fr(1), Fr(0)], [Fr(1, 3), Fr(0), Fr(2, 3)], [Fr(0), Fr(1, 3), Fr(2, 3)]]
row = [Fr(1), Fr(0), Fr(0)]; rows = [row]
for _ in range(8): row = [sum(row[i]*M[i][j] for i in range(3)) for j in range(3)]; rows.append(row)
check_true("Petersen layer rows t=2..4", rows[2] == [Fr(1, 3), 0, Fr(2, 3)] and rows[3] == [0, Fr(5, 9), Fr(4, 9)] and rows[4] == [Fr(5, 27), Fr(4, 27), Fr(2, 3)])
check_true("Petersen return formula", all(rows[t][0] == (1 + 5*Fr(1, 3)**t + 4*Fr(-2, 3)**t)/10 for t in range(9)))
Pm = nx.to_numpy_array(Pg)/3; p8 = np.linalg.matrix_power(Pm, 8)[0]
check("Petersen TV at t=2", float(sum(abs(rows[2][k] - Fr([1, 3, 6][k], 10)) for k in range(3))/2), 0.3, 1e-12)
check("Petersen TV at t=8", 0.5*np.abs(p8 - 0.1).sum(), 0.0311, 1e-4); check("bound at t=8", sqrt(10)/2*(2/3)**8, 0.062, 5e-4)
check_true("layer eigenvalues 1, 1/3, -2/3", np.allclose(sorted(np.linalg.eigvals(np.array(M, dtype=float)).real), [-2/3, 1/3, 1]))
check("lazy C10 second eigenvalue", 0.5 + 0.5*np.cos(2*pi/10), 0.905, 5e-4)
check_true("degree 63 is the first with 2 sqrt(d-1) <= d/4", min(dd for dd in range(2, 200) if 2*sqrt(dd - 1) <= dd/4) == 63)
check("2 sqrt 63 / 64", 2*sqrt(63)/64, 0.248, 5e-4); check("t for (3/4)^t <= 2^-9", 9/np.log2(4/3), 21.7, 0.05); check("bits", 100 + 6*22, 232, 0)
from collections import Counter
cyc = Counter(len(c) for c in nx.simple_cycles(Pg.to_directed()) if len(c) > 2)
check_true("Petersen cycles: 12 pentagons, 10 hexagons, 0 heptagons, 15 octagons, 20 nonagons, no Hamiltonian cycle", {k: v//2 for k, v in cyc.items()} == {5: 12, 6: 10, 8: 15, 9: 20})
Bp = hashimoto(Pg); Np = {k: round(np.trace(np.linalg.matrix_power(Bp, k))) for k in range(1, 21)}; prp = prims(Np, 20)
s = [2, 1]; tt = [2, -2]
for k in range(2, 9): s.append(s[-1] - 2*s[-2]); tt.append(-2*tt[-1] - 2*tt[-2])
check_true("s_k, t_k table", s[1:8] == [1, -3, -5, 1, 11, 9, -13] and tt[1:8] == [-2, 0, 4, -8, 8, 0, -16] and s[8] == -31 and tt[8] == 32)
check_true("N_k = 2^k+1+5s_k+4t_k+5(1+(-1)^k)", all(Np[k] == 2**k + 1 + 5*s[k] + 4*tt[k] + 5*(1 + (-1)**k) for k in range(1, 9)))
check_true("Petersen N_5 = N_6 = 120, N_7 = 0, N_8 = 240", (Np[5], Np[6], Np[7], Np[8]) == (120, 120, 0, 240))
check("pi(20)", prp[20], 52254, 0); check("pi(10)", prp[10], 120, 0)
Bc = hashimoto(nx.hypercube_graph(3)); check("cube N_4", round(np.trace(np.linalg.matrix_power(Bc, 4))), 48, 0)
check("tree a_8 for d = 3", tree_walks(3, 8), 543, 0); check("a_80^(1/80)", tree_walks(3, 80)**(1/80), 2.67, 5e-3)
A4 = nx.to_numpy_array(nx.complete_graph(4)); check_true("K_4: A^2 - 3I = 2A", np.allclose(A4 @ A4 - 3*np.eye(4), 2*A4))
# round 2: lazy C_10 distances quoted in the opening
_A = np.zeros((10, 10))
for _i in range(10): _A[_i, (_i+1) % 10] = _A[_i, (_i-1) % 10] = 1
_p = np.zeros(10); _p[0] = 1; _tv = {}
for _t in range(1, 21):
    _p = _p @ ((np.eye(10) + _A/2)/2); _tv[_t] = 0.5*abs(_p - 0.1).sum()
check("lazy C_10 TV at t=8", _tv[8], 0.29, 5e-3); check("lazy C_10 TV at t=20", _tv[20], 0.087, 5e-4)
finish()
