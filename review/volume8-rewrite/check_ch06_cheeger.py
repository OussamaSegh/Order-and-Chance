#!/usr/bin/env python3
"""Volume 8, Chapter 6: the Fiedler figure (two clusters of 11, three bridges, best sweep set one cluster), Cheeger's inequality
on small graphs, hypercube h = 1, cycle asymptotics, Petersen (10,3,2), Alon-Boppana's bound, the path Laplacian."""
import re, pathlib
from itertools import combinations
from math import cos, pi, sqrt, floor, log
import numpy as np, networkx as nx
from common import check, check_true, finish
root = pathlib.Path(__file__).resolve().parents[2]
t = (root / "volume8-analysis/figures/spectral-ch09-fiedler.tex").read_text()
top = re.findall(r"\\draw\[(black!30|BrickRed,thick)\] \(([\d.]+),([\d.]+)\) -- \(([\d.]+),([\d.]+)\);", t)
G = nx.Graph(); bridges = 0
for st, a, b, c, d in top:
    G.add_edge((a, b), (c, d)); bridges += st.startswith("Brick")
check("vertices in the figure", G.number_of_nodes(), 22, 0); check("bridges", bridges, 3, 0)
L = nx.laplacian_matrix(G).toarray().astype(float); w, V = np.linalg.eigh(L); f = V[:, 1]; nodes = list(G)
order = np.argsort(f); best = None
for k in range(1, len(nodes)):
    S = {nodes[i] for i in order[:k]}
    if len(S) > len(nodes) / 2: S = set(nodes) - S
    r = nx.cut_size(G, S) / len(S)
    if best is None or r < best[0]: best = (r, S)
comps = list(nx.connected_components(nx.Graph([(u, v) for u, v in G.edges() if (float(u[0]) < 2.3) == (float(v[0]) < 2.3)])))
check_true("best sweep set is one cluster of 11 and cuts the 3 bridges", len(best[1]) == 11 and any(best[1] == c for c in comps) and nx.cut_size(G, best[1]) == 3)
# Cheeger on small regular graphs, brute force
def h(G):
    n = G.number_of_nodes(); V = list(G)
    return min(nx.cut_size(G, S) / len(S) for s in range(1, n // 2 + 1) for S in map(set, combinations(V, s)))
for name, H in [("Petersen", nx.petersen_graph()), ("Q_3", nx.hypercube_graph(3)), ("Q_4", nx.hypercube_graph(4)), ("C_9", nx.cycle_graph(9)), ("K_{3,3}", nx.complete_bipartite_graph(3, 3))]:
    d = max(dict(H.degree()).values()); mu = sorted(np.linalg.eigvalsh(nx.laplacian_matrix(H).toarray()))[1]; hh = h(H)
    check_true(f"Cheeger on {name}: mu2/2 <= h <= sqrt(2 d mu2)", mu / 2 - 1e-12 <= hh <= sqrt(2 * d * mu) + 1e-12)
for n in (3, 4): check(f"h(Q_{n})", h(nx.hypercube_graph(n)), 1, 1e-12)
for n in (7, 8, 10): check(f"h(C_{n}) = 2/floor(n/2)", h(nx.cycle_graph(n)), 2 / floor(n / 2), 1e-12)
n = 10**6; check("h/sqrt(2 d mu2) for C_n -> 1/pi", (2 / (n // 2)) / sqrt(4 * (2 - 2 * cos(2 * pi / n))), 1 / pi, 1e-5)
# Petersen (10,3,2), independent bound 4
s = sorted(np.linalg.eigvalsh(nx.to_numpy_array(nx.petersen_graph())))
check("Petersen lambda", max(abs(s[0]), abs(s[-2])), 2, 1e-9); check("n lambda/(d + lambda)", 10 * 2 / 5, 4, 0)
# path Laplacian eigenvectors
for n in (5, 8):
    Lp = nx.laplacian_matrix(nx.path_graph(n)).toarray()
    ok = all(np.allclose(Lp @ np.array([cos(j*pi*(2*v-1)/(2*n)) for v in range(1, n+1)]), (2 - 2*cos(j*pi/n)) * np.array([cos(j*pi*(2*v-1)/(2*n)) for v in range(1, n+1)])) for j in range(n))
    check_true(f"path P_{n}: Laplacian eigenpairs", ok)
# Alon-Boppana algebra, and checking the bound on a large random regular graph
for d in (3, 4, 7):
    a = lambda i: (d - 1) ** (-i / 2)
    check_true(f"d={d}: (d-1)(a_i - a_(i+1))^2 = a_i^2 (d - 2 sqrt(d-1))", all(abs((d-1)*(a(i)-a(i+1))**2 - a(i)**2*(d-2*sqrt(d-1))) < 1e-12 for i in range(5)))
R = nx.random_regular_graph(3, 2000, seed=1); l2 = sorted(np.linalg.eigvalsh(nx.to_numpy_array(R)))[-2]
check_true(f"random 3-regular graph on 2000 vertices: lambda_2 = {l2:.4f} is near 2 sqrt 2 = {2*sqrt(2):.4f}", abs(l2 - 2 * sqrt(2)) < 0.1)

# --- numbers added in the rewrite ---
from math import comb
check("splits of 22 vertices into two nonempty sides", 2**21 - 1, 2097151, 0)
check("edges in the Fiedler figure", G.number_of_edges(), 58, 0)
Lp3 = nx.laplacian_matrix(nx.path_graph(3)).toarray()
check_true("P_3 Laplacian eigenpairs (1,0,-1)->1, (1,-2,1)->3", np.allclose(Lp3 @ [1,0,-1], [1,0,-1]) and np.allclose(Lp3 @ [1,-2,1], [3,-6,3]))
C8 = nx.laplacian_matrix(nx.cycle_graph(8)).toarray(); st = np.array([1,1,1,1,-1,-1,-1,-1]); wv = np.array([cos(2*pi*(v-2.5)/8) for v in range(1, 9)])
check("C_8 step quotient", st @ C8 @ st / (st @ st), 1, 1e-12)
check("C_8 wave quotient = 2 - sqrt 2", wv @ C8 @ wv / (wv @ wv), 2 - sqrt(2), 1e-12)
check("mu_2(C_8)", sorted(np.linalg.eigvalsh(C8))[1], 2 - sqrt(2), 1e-12)
D = nx.Graph(); D.add_edges_from([e for e in combinations(range(4), 2) if e != (0, 1)] + [e for e in combinations(range(4, 8), 2) if e != (4, 5)] + [(0, 4), (1, 5)])
LD = nx.laplacian_matrix(D, nodelist=range(8)).toarray().astype(float)
check_true("dumbbell is 3-regular", set(dict(D.degree()).values()) == {3})
check_true("dumbbell Laplacian spectrum 0, 3-sqrt5, 2, 4^4, 3+sqrt5", np.allclose(np.linalg.eigvalsh(LD), sorted([0, 3-sqrt(5), 2, 4, 4, 4, 4, 3+sqrt(5)])))
t5 = (sqrt(5) - 1) / 2; xv = np.array([t5, t5, 1, 1, -t5, -t5, -1, -1])
check_true("dumbbell Fiedler vector (t,t,1,1,...) with t^2+t-1=0", np.allclose(LD @ xv, (3 - sqrt(5)) * xv))
check("h(dumbbell)", h(D), 0.5, 1e-12); check("sets of at most 4 of 8", sum(comb(8, s) for s in range(1, 5)), 162, 0)
check("dumbbell Cheeger upper bound", sqrt(6*(3-sqrt(5))), 2.1409, 1e-4)
P10 = nx.petersen_graph(); out = range(5); inn = range(5, 10)
check("Petersen e(outer, inner)", sum(1 for u in out for v in inn if P10.has_edge(u, v)), 5, 0)
check("Petersen e(outer, outer) ordered", sum(1 for u in out for v in out if P10.has_edge(u, v)), 10, 0)
check("mixing error bound 2 sqrt(25/4)", 2 * sqrt(25 / 4), 5, 1e-12)
check("vertices within distance 5 of an edge, d=3", sum(2 * 2**i for i in range(6)), 126, 0)
Q3 = nx.hypercube_graph(3); e1 = [(0,0,0),(0,0,1)]; e2 = [(1,1,0),(1,1,1)]
check_true("Q_3 edge distances 2,3,3,2", [nx.shortest_path_length(Q3, a, b) for a in e1 for b in e2] == [2, 3, 3, 2])
f = np.array([1.0 if v in e1 else (-1.0 if v in e2 else 0.0) for v in Q3]); LQ = nx.laplacian_matrix(Q3).toarray()
check("Q_3 test vector quotient", f @ LQ @ f / (f @ f), 2, 1e-12)
check("lambda_2(Q_3)", sorted(np.linalg.eigvalsh(nx.to_numpy_array(Q3)))[-2], 1, 1e-9)
check("Alon-Boppana, d=3, k=0", 2*sqrt(2) - (2*sqrt(2) - 1), 1, 1e-12)
check("C_10 bound with k=1", 2 - 1/2, 1.5, 0); check("lambda_2(C_10)", sorted(np.linalg.eigvalsh(nx.to_numpy_array(nx.cycle_graph(10))))[-2], 2*cos(pi/5), 1e-9)
for r, want in [(1, 1), (0.9, 0.778), (0.8, 0.5), (2**-0.5, 3 - 2*sqrt(2)), (0.6, 0.32), (0.5, 0.5)]:
    q = 2*r*r; lim = (2*(1-r)**2 + 2*(q-1))/q if q > 1 + 1e-12 else 2*(1-r)**2
    check(f"workshop limit quotient at r={r:.3f}", lim, want, 1e-3)
    m = [2*q**i for i in range(401)]; fin = (sum(2*(1-r)**2*m[i] for i in range(400)) + 2*m[400]) / sum(m)
    check_true(f"finite-k quotient at r={r:.3f} approaches the limit", abs(fin - lim) < 1.5e-2)
K33 = nx.complete_bipartite_graph(3, 3)
check("h(K_33)", h(K33), 5/3, 1e-12); check("mu_2(K_33)", sorted(np.linalg.eigvalsh(nx.laplacian_matrix(K33).toarray()))[1], 3, 1e-9)
check("Petersen 5-set cut via mixing lemma", 7.5 - 2*sqrt(25/4), 2.5, 1e-12)
check("Petersen one-sided bound (d - lambda_2)*25/10", (3 - 1)*25/10, 5, 0)
check("diameter bound Petersen", floor(log(10)/log(1.5)) + 1, 6, 0); check("diameter bound Moore 7", floor(log(50)/log(7/3)) + 1, 5, 0)
check("C_8 Cheeger bounds", (2 - sqrt(2))/2, 0.2929, 1e-4); check("C_8 upper", sqrt(4*(2 - sqrt(2))), 1.5307, 1e-4)
check_true("random 3-regular graph: lambda_2 ~ 2.827, just below 2 sqrt 2", abs(l2 - 2.827) < 5e-4 and l2 < 2*sqrt(2))
# round 2: think-box answer and bridge numbers
check("Alon-Boppana d=3, k=7", 2*sqrt(2) - (2*sqrt(2) - 1)/8, 2.6, 5e-3)
check("2 sum_{i<=16} 2^i < 10^6", 2*(2**17 - 1), 262142, 0)
import numpy as _np
_A = _np.zeros((10, 10))
for _i in range(10): _A[_i, (_i+1) % 10] = _A[_i, (_i-1) % 10] = 1
_p = _np.zeros(10); _p[0] = 1
for _t in range(8): _p = _p @ ((_np.eye(10) + _A/2)/2)
check("lazy C_10 TV at t=8", 0.5*abs(_p - 0.1).sum(), 0.29, 5e-3)
finish()
