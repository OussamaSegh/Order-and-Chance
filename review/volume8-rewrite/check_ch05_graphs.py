#!/usr/bin/env python3
"""Volume 8, Chapter 5: basic spectra, Petersen, the Hoffman bound 4, Moore multiplicities (1729, 1520), the Kneser bound,
Huang's matrices, the Q_4 search (48 of 11440), the spectrum-count exercise, the infinite friendship graph's degree 5."""
from itertools import combinations
from math import comb, sqrt
import numpy as np, networkx as nx
from common import check, check_true, finish

def spec(G): return np.sort(np.linalg.eigvalsh(nx.to_numpy_array(G)))[::-1]
P = nx.petersen_graph(); s = spec(P)
check_true("Petersen spectrum 3, 1^5, -2^4", np.allclose(s, [3] + [1] * 5 + [-2] * 4))
check("Hoffman bound for Petersen", 10 * 2 / (3 + 2), 4, 1e-12)
check("alpha(Petersen)", max(len(c) for c in nx.find_cliques(nx.complement(P))), 4, 0)
for n in (5, 7, 8):
    check_true(f"C_{n} spectrum 2cos(2 pi j/n)", np.allclose(spec(nx.cycle_graph(n)), sorted([2*np.cos(2*np.pi*j/n) for j in range(n)], reverse=True)))
    check_true(f"P_{n} spectrum 2cos(j pi/(n+1))", np.allclose(spec(nx.path_graph(n)), sorted([2*np.cos(j*np.pi/(n+1)) for j in range(1, n+1)], reverse=True)))
for n in (3, 4, 5):
    exp = sorted(sum([[n - 2*j] * comb(n, j) for j in range(n + 1)], []), reverse=True)
    check_true(f"Q_{n} spectrum n-2j with multiplicity C(n,j)", np.allclose(spec(nx.hypercube_graph(n)), exp))
# friendship: windmill satisfies the hypothesis
W = nx.windmill_graph(4, 3)  # four triangles sharing a vertex
check_true("windmill: every pair has one common neighbour", all(len(set(W[u]) & set(W[v])) == 1 for u, v in combinations(W, 2)))
# spectrum count exercise
sp = [3, 1, 1, 1, 1, 1, -2, -2, -2, -2]
check("tr A^2 / 2 = edges", sum(x*x for x in sp) / 2, 15, 0); check("tr A^3 / 6 = triangles", sum(x**3 for x in sp) / 6, 0, 0)
# srg multiplicities
def mult(n, k, l, m):
    D = (l - m)**2 + 4*(k - m); q = (2*k + (n - 1)*(l - m)) / sqrt(D)
    return (n - 1 - q) / 2, (n - 1 + q) / 2
check_true("Petersen multiplicities 5, 4", np.allclose(mult(10, 3, 0, 1), (5, 4)))
mt, mu = mult(3250, 57, 0, 1); check("Moore 57: m_theta", mt, 1729, 1e-9); check("Moore 57: m_tau", mu, 1520, 1e-9)
check_true("Moore 57: roots 7, -8 of x^2 + x - 56", 49 + 7 - 56 == 0 and 64 - 8 - 56 == 0)
check_true("Moore 57 satisfies k(k-l-1) = (n-k-1) mu", 57*56 == 3250 - 58)
ks = [k for k in range(1, 5000) if (lambda s: s*s == 4*k - 3 and (s**4 - 2*s*s - 15) % (16*s) == 0)(int(round(sqrt(4*k - 3))))]
check_true("degrees with 4k-3 square and 16s | s^4-2s^2-15 are 1, 3, 7, 57", ks == [1, 3, 7, 57])
# Kneser K(n,2)
for n in range(4, 9):
    K = nx.kneser_graph(n, 2); s = spec(K); k = comb(n - 2, 2)
    bound = comb(n, 2) * (-s[-1]) / (k - s[-1])
    check(f"Kneser K({n},2): Hoffman bound = n-1", bound, n - 1, 1e-9)
    check_true(f"Kneser K({n},2): eigenvalues {{k, 1, 3-n}}", set(np.round(s, 9)) <= {k, 1, 3 - n})
# Huang
A = np.array([[0, 1], [1, 0]])
for n in range(2, 8):
    A = np.block([[A, np.eye(2**(n-1))], [np.eye(2**(n-1)), -A]])
    Q = nx.to_numpy_array(nx.hypercube_graph(n), nodelist=sorted(nx.hypercube_graph(n), key=lambda v: v[::-1]))
    ok = np.allclose(A @ A, n * np.eye(2**n)) and np.array_equal(np.abs(A), Q)
    check_true(f"Huang A_{n}: A^2 = {n} I and |A| = adjacency of Q_{n}", ok)
# Q_4 search
Q4 = nx.hypercube_graph(4); V = list(Q4); cnt = 0; shapes = set()
for S in combinations(V, 9):
    H = Q4.subgraph(S); d = max(dict(H.degree()).values())
    check_true("Huang bound on Q_4 (max degree >= 2)", d >= 2) if d < 2 else None
    if d == 2:
        cnt += 1; shapes.add(tuple(sorted(len(c) for c in nx.connected_components(H))))
check("nine-element sets of Q_4 with max degree 2", cnt, 48, 0); check("C(16,9)", comb(16, 9), 11440, 0)
check_true("each is an 8-cycle plus an isolated vertex", shapes == {(1, 8)})
cyc = ["0000","0001","0101","0111","1111","1011","1010","0010"]
H = nx.Graph([(a, b) for a, b in combinations(cyc + ["1100"], 2) if sum(x != y for x, y in zip(a, b)) == 1])
H.add_nodes_from(cyc + ["1100"])
check_true("the printed 8-cycle plus 1100 has max degree 2 and is a cycle plus a point", max(dict(H.degree()).values()) == 2 and sorted(len(c) for c in nx.connected_components(H)) == [1, 8])
# infinite friendship graph: degree of a in G_2
def step(G):
    G = G.copy(); new = []
    for u, v in combinations(list(G), 2):
        if not set(G[u]) & set(G[v]): new.append((u, v))
    for u, v in new:
        w = ("w", u, v); G.add_edge(w, u); G.add_edge(w, v)
    return G
G0 = nx.empty_graph(["a", "b", "c"]); G1 = step(G0); G2 = step(G1)
check_true("G_1 is a hexagon", nx.is_isomorphic(G1, nx.cycle_graph(6)))
check("degree of a in G_2", G2.degree("a"), 5, 0)
check_true("G_2 has at most one common neighbour per pair", all(len(set(G2[u]) & set(G2[v])) <= 1 for u, v in combinations(G2, 2)))
# Schwenk: -3 is not a Petersen eigenvalue; 5 + 5 > 9
check_true("-3 not in Petersen spectrum", not np.any(np.isclose(spec(P), -3)))

# --- numbers added in the rewrite ---
check_true("K_4 spectrum 3,-1,-1,-1; 6 edges, 4 triangles", np.allclose(spec(nx.complete_graph(4)), [3,-1,-1,-1]) and (27-3)//6 == 4)
S5 = nx.star_graph(4); C = nx.cycle_graph(4); C.add_node(99)
check_true("K_{1,4} and C_4 + K_1 are cospectral (2,0,0,0,-2)", np.allclose(spec(S5), [2,0,0,0,-2]) and np.allclose(spec(C), [2,0,0,0,-2]))
check("C_4 + K_1 is not regular: average degree", 8/5, 1.6, 1e-12)
for n in (4, 6):
    Pn = list(combinations(range(n), 2)); found = 0
    for m in range(1 << len(Pn)):
        G = nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from(p for i, p in enumerate(Pn) if m >> i & 1)
        found += all(len(set(G[u]) & set(G[v])) == 1 for u, v in Pn)
    check(f"friendship graphs on {n} labelled vertices", found, 0, 0)
check("2^15 graphs on six labelled vertices", 2**15, 32768, 0)
check_true("seven guests: 3 + (r-s) sqrt 2 = 0 has no integer solution", all(abs(3 + d*sqrt(2)) > 1e-9 for d in range(-6, 7)))
check_true("pentagon: srg multiplicities 2, 2", np.allclose(mult(5, 2, 0, 1), (2, 2)))
check("Hoffman bound for C_5 = sqrt 5", 5 * 2*np.cos(np.pi/5) / (2 + 2*np.cos(np.pi/5)), sqrt(5), 1e-12)
for n in range(3, 40):
    lam = min(np.linalg.eigvalsh(nx.to_numpy_array(nx.cycle_graph(n)))); b = n * (-lam) / (2 - lam)
    check_true(f"C_{n}: floor of Hoffman bound = floor(n/2)", int(np.floor(b + 1e-9)) == n // 2)
check("Petersen chromatic number lower bound 1 + 3/2 rounds up to 3", int(np.ceil(1 + 3/2)), 3, 0)
x = np.array([0, 0, 1, -1]); lhs = x[0]*(x[1]+x[2]+x[3]) + x[1]*(x[2]+x[3])
check_true("K_4 two-star attempt: vector (0,0,1,-1) shows the missing edge 34", lhs == 0 and sum(x[i]*x[j] for i, j in combinations(range(4), 2)) == -1)
Q3 = nx.hypercube_graph(3)
check("min over 5-sets of Q_3 of max induced degree", min(max(dict(Q3.subgraph(S).degree()).values()) for S in combinations(Q3, 5)), 2, 0)
pth = [(0,0,0),(0,0,1),(0,1,1),(1,1,1),(1,1,0)]
check("max degree of the printed induced path 000,001,011,111,110", max(dict(Q3.subgraph(pth).degree()).values()), 2, 0)
check("C(8,5)", comb(8, 5), 56, 0)
check("min cut between halves of Q_3", min(nx.cut_size(Q3, S) for S in combinations(Q3, 4)), 4, 0)
check("face of Q_3 cut", nx.cut_size(Q3, [v for v in Q3 if v[0] == 0]), 4, 0)
check("even words of Q_3 cut", nx.cut_size(Q3, [v for v in Q3 if sum(v) % 2 == 0]), 12, 0)
check("vertex plus neighbours in Q_3 cut", nx.cut_size(Q3, [(0,0,0),(0,0,1),(0,1,0),(1,0,0)]), 6, 0)
for n in range(1, 6):
    Q = nx.hypercube_graph(n); V = list(Q)
    if n <= 4:
        check(f"min cut between halves of Q_{n} = 2^(n-1)", min(nx.cut_size(Q, S) for S in combinations(V, 2**(n-1))), 2**(n-1), 0)
check("Petersen: min cut of a 5-set", min(nx.cut_size(P, S) for S in combinations(P, 5)), 5, 0)
check("Petersen outer pentagon cut", nx.cut_size(P, range(5)), 5, 0)
check("C(10,5)", comb(10, 5), 252, 0)
mt7, mu7 = mult(50, 7, 0, 1); check("Moore 7: m_2", mt7, 28, 1e-9); check("Moore 7: m_-3", mu7, 21, 1e-9)
sp7 = [7] + [2]*28 + [-3]*21
check("Moore 7: trace", sum(sp7), 0, 0); check("Moore 7: edges", sum(v*v for v in sp7)/2, 175, 0); check("Moore 7: triangles", sum(v**3 for v in sp7), 0, 0)
check("Moore 7: Hoffman bound", 50*3/(7+3), 15, 0)
# round 2: party of seven route count
check("seven guests: 3 friends x 2 further friends = n-1", 3*2, 7-1, 0)
# round 3: ex:v8c05a, K_{1,ab} and K_{a,b} plus (a-1)(b-1) isolated vertices are cospectral
import numpy as _np, networkx as _nx
for _a, _b in [(2, 2), (2, 3), (3, 3), (1, 4)]:
    _G1 = _nx.complete_bipartite_graph(1, _a * _b)
    _G2 = _nx.complete_bipartite_graph(_a, _b); _G2.add_nodes_from(range(1000, 1000 + (_a - 1) * (_b - 1)))
    _s1 = _np.sort(_np.linalg.eigvalsh(_nx.to_numpy_array(_G1))); _s2 = _np.sort(_np.linalg.eigvalsh(_nx.to_numpy_array(_G2)))
    check_true(f"K_(1,{_a*_b}) cospectral with K_({_a},{_b}) + {(_a-1)*(_b-1)} isolated", len(_s1) == len(_s2) and _np.allclose(_s1, _s2))
finish()
