"""Appendix A numbers: spanning-tree counts, Laplacian spectra, de Bruijn counts."""
import networkx as nx, numpy as np, itertools
from math import comb, factorial
from common import check, check_true, finish

def tau(G):
    import sympy
    L = sympy.Matrix(nx.laplacian_matrix(G).toarray().astype(int))
    return int(L[1:, 1:].det(method='bareiss'))
for n in range(2, 8):
    check(f"tau(K_{n})", tau(nx.complete_graph(n)), n**(n-2), 0)
for n in range(1, 6):
    f = 2**(2**n-n-1)
    for j in range(1, n+1): f *= j**comb(n, j)
    check(f"tau(Q_{n})", tau(nx.hypercube_graph(n)), f, 0)
check("tau(Q_3)=384", tau(nx.hypercube_graph(3)), 384, 0)
check("Petersen 2000", tau(nx.petersen_graph()), 2000, 0)
ev = sorted(np.round(np.linalg.eigvalsh(nx.laplacian_matrix(nx.petersen_graph()).toarray().astype(float)), 8))
check_true("Petersen Laplacian 0, 2^5, 5^4", ev == [0]+[2]*5+[5]*4)
for m, n in [(2, 3), (3, 4), (1, 4)]:
    check(f"tau(K_{m},{n})", tau(nx.complete_bipartite_graph(m, n)), m**(n-1)*n**(m-1), 0)
star = sorted(np.round(np.linalg.eigvalsh(nx.laplacian_matrix(nx.star_graph(4)).toarray().astype(float)), 8))
check_true("star K_{1,4} Laplacian 0,1,1,1,5", star == [0, 1, 1, 1, 5])
# de Bruijn sequences: count binary cyclic sequences of length 2^n containing every n-word, starting with n zeros
def debruijn(n, q=2):
    N = q**n; out = []
    for tail in itertools.product(range(q), repeat=N-n):
        s = (0,)*n + tail
        words = {tuple(s[(i+k) % N] for k in range(n)) for i in range(N)}
        if len(words) == N: out.append(''.join(map(str, s)))
    return out
d3 = debruijn(3)
check_true("n=3: exactly 00010111 and 00011101", sorted(d3) == ['00010111', '00011101'])
check("n=4: 16 sequences", len(debruijn(4)), 16, 0)
check("formula 2^{2^{n-1}-n} at n=6", 2**(2**5-6), 2**26, 0)
q, n = 3, 2
check("q-ary count (q!)^{q^{n-1}}/q^n, q=3,n=2", len(debruijn(2, 3)), factorial(3)**(3**1)//3**2, 0)

# ---- numbers printed in the rewritten appendix (cA: examples, workshop, new exercises) ----
import sympy as sp
P3 = sp.Matrix([[1,-1,0],[-1,2,-1],[0,-1,1]])
check_true("P3: (1,0,-1) eigenvalue 1", P3*sp.Matrix([1,0,-1]) == sp.Matrix([1,0,-1]))
check_true("P3: L(1,-2,1)=(3,-6,3)", P3*sp.Matrix([1,-2,1]) == sp.Matrix([3,-6,3]))
check_true("P3 spectrum 0,1,3", sorted(P3.eigenvals().keys()) == [0,1,3])
x = sp.Matrix([2,-1,-1]); check("P3 Rayleigh ratio (2,-1,-1)", (x.T*P3*x)[0]/(x.T*x)[0], sp.Rational(3,2), 0)
x = sp.Matrix([1,0,-1]); check("P3 Rayleigh ratio (1,0,-1)", (x.T*P3*x)[0]/(x.T*x)[0], 1, 0)
B = sp.Matrix([[1,0],[-1,1],[0,-1]]); check_true("P3: B B^T = L", B*B.T == P3)
T = sp.Matrix([[2,-1,-1],[-1,2,-1],[-1,-1,2]])
check("triangle det L_3", T[:2,:2].det(), 3, 0)
t = sp.symbols('t'); check_true("triangle charpoly t^3-6t^2+9t", sp.expand(T.charpoly(t).as_expr() - (t**3-6*t**2+9*t)) == 0)
check("C4 reduced det", sp.Matrix([[2,-1,0],[-1,2,-1],[0,-1,2]]).det(), 4, 0)
# four-term expansion of the triangle rooted at 3
terms = [sp.Matrix([[1,-1],[-1,1]]).det(), sp.Matrix([[1,-1],[0,1]]).det(), sp.Matrix([[1,0],[-1,1]]).det(), sp.Matrix([[1,0],[0,1]]).det()]
check_true("expansion 0+1+1+1", terms == [0,1,1,1])
# Fiedler: two triangles joined by an edge
G2 = nx.Graph([(0,1),(1,2),(0,2),(2,3),(3,4),(4,5),(3,5)])
w, v = np.linalg.eigh(nx.laplacian_matrix(G2).toarray().astype(float))
check("Fiedler mu2 = (5-sqrt17)/2", w[1], (5-17**0.5)/2, 1e-12)
f = v[:,1]/np.max(np.abs(v[:,1])); f = f*np.sign(f[5])
check_true("Fiedler vector -1,-1,-0.56,0.56,1,1", np.allclose(np.round(f,2), [-1,-1,-0.56,0.56,1,1]))
check("Petersen 2^5 5^4/10", 2**5*5**4//10, 2000, 0)
check("Q3 = 2^4 * 1^3 2^3 3^1", 2**4*2**3*3, 384, 0)
# wheels: tau(W_n) = L_{2n}-2, hand count for W_4, odd cases are squares of Lucas numbers
for n in range(3, 11):
    check(f"tau(W_{n}) = L_2n - 2", tau(nx.wheel_graph(n+1)), sp.lucas(2*n)-2, 0)
check_true("W_3..W_7 = 16,45,121,320,841", [tau(nx.wheel_graph(n+1)) for n in range(3,8)] == [16,45,121,320,841])
check("W_4 by rim cuts 16+20+8+1", 16+20+8+1, 45, 0)
check_true("odd wheels are squares of L_n", all(tau(nx.wheel_graph(n+1)) == sp.lucas(n)**2 for n in (3,5,7)))
phi = (1+sp.sqrt(5))/2
check_true("phi^6+phi^-6 = 18", sp.simplify(phi**6+phi**-6-18) == 0)
check_true("t+1/t=3 at t=phi^2", sp.simplify(phi**2+phi**-2-3) == 0)
for n in range(3, 9):
    prod = np.prod([3-2*np.cos(2*np.pi*j/n) for j in range(n)])
    check(f"wheel cosine product n={n}", prod, int(sp.lucas(2*n)-2), 1e-8)
    check(f"cycle product n={n}", np.prod([2-2*np.cos(2*np.pi*j/n) for j in range(1, n)]), n**2, 1e-8)
# wheel eigenvalues 0, n+1, 3-2cos(2 pi j/n)
n = 6
ev = sorted(np.linalg.eigvalsh(nx.laplacian_matrix(nx.wheel_graph(n+1)).toarray().astype(float)))
pred = sorted([0, n+1] + [3-2*np.cos(2*np.pi*j/n) for j in range(1, n)])
check_true("wheel W_6 Laplacian spectrum", np.allclose(ev, pred))
# K_n minus an edge
for n in range(3, 8):
    H = nx.complete_graph(n); H.remove_edge(0, 1)
    check(f"tau(K_{n}-e)", tau(H), (n-2)*n**(n-3), 0)
# Eulerian circuits by brute force
def circuits(arcs):
    m = len(arcs); c = 0
    for p in itertools.permutations(range(1, m)):
        q = (0,)+p
        if all(arcs[q[i]][1] == arcs[q[(i+1) % m]][0] for i in range(m)): c += 1
    return c
check("three loops: 2 circuits", circuits([(0,0)]*3), 2, 0)
check("doubled triangle: 3 circuits", circuits([(1,2),(2,1),(2,3),(3,2),(3,1),(1,3)]), 3, 0)
check("two-cycle: 1 circuit", circuits([(1,2),(2,1)]), 1, 0)
# reading 00011101 off the tree; ternary example
s = '00011101'; check_true("00011101 windows distinct", len({s[i:]+s[:i] for i in range(8)}) == 8 and len({(s+s)[i:i+3] for i in range(8)}) == 8)
s = '001022112'; check("ternary order-2 sequence windows", len({(s+s)[i:i+2] for i in range(9)}), 9, 0)
check("q=3,n=2 count 24", factorial(3)**3//9, 24, 0)
check("D(2,2): one sequence 0011", len(debruijn(2)), 1, 0)
# degree bound mu2 <= n/(n-1) delta
for G in [nx.complete_graph(5), nx.star_graph(4), nx.petersen_graph(), nx.wheel_graph(7)]:
    nn = G.number_of_nodes(); d = min(dict(G.degree()).values())
    mu2 = sorted(np.linalg.eigvalsh(nx.laplacian_matrix(G).toarray().astype(float)))[1]
    check_true(f"mu2 <= n/(n-1) delta on {nn}-vertex graph", mu2 <= nn/(nn-1)*d + 1e-12)
check("K_{2,3} trees", tau(nx.complete_bipartite_graph(2,3)), 12, 0)
# effective resistance of C4 between adjacent corners = tau(C4/ab)/tau(C4) = 3/4
C4 = nx.cycle_graph(4); Lp = np.linalg.pinv(nx.laplacian_matrix(C4).toarray().astype(float))
R = Lp[0,0]+Lp[1,1]-2*Lp[0,1]
check("R_eff C4 adjacent = 3/4", R, 0.75, 1e-12)
check("tau(C4 with 0,1 merged)/tau(C4)", tau(nx.contracted_nodes(C4, 0, 1, self_loops=False))/tau(C4), 0.75, 0)
# pass 3: rewritten exercises A.6-A.9
for n in range(2, 9):
    P = nx.path_graph(n); evs = sorted(np.linalg.eigvalsh(nx.laplacian_matrix(P).toarray().astype(float)))
    pred = sorted(2-2*np.cos(np.pi*j/n) for j in range(n))
    check_true(f"path P_{n} Laplacian eigenvalues 2-2cos(pi j/n)", np.allclose(evs, pred))
    x = np.array([np.cos(np.pi*1/n*(v-0.5)) for v in range(1, n+1)])
    check_true(f"cos eigenvector j=1 on P_{n}", np.allclose(nx.laplacian_matrix(P).toarray()@x, (2-2*np.cos(np.pi/n))*x))
check("P_4 product of non-zero eigenvalues = 4", (2-np.sqrt(2))*2*(2+np.sqrt(2)), 4, 1e-12)
TT = nx.Graph([(1,2),(2,3),(1,3),(3,4),(4,5),(5,6),(4,6)])
ev = sorted(np.linalg.eigvalsh(nx.laplacian_matrix(TT).toarray().astype(float)))
check_true("two triangles: 0, (5-sqrt17)/2, 3,3,3, (5+sqrt17)/2", np.allclose(ev, [0,(5-17**.5)/2,3,3,3,(5+17**.5)/2]))
check("two triangles: tau = 9", tau(TT), 9, 0)
check("two triangles: (5-r)(5+r)/4 * 27 / 6", (25-17)/4*27/6, 9, 1e-12)
for n in range(4, 10):
    for k in range(2, n-1):  # chord between 0 and k
        G = nx.cycle_graph(n); G.add_edge(0, k); a, b = k+1, n-k+1
        check(f"C_{n} + chord (a={a}, b={b}): ab-1", tau(G), a*b-1, 0)
G = nx.MultiDiGraph(); G.add_edges_from([(1,2),(1,2),(2,1),(2,1)])
arcs = list(G.edges(keys=True)); circ = set()
for perm in itertools.permutations(arcs):
    if perm[0] != arcs[0]: continue
    if all(perm[i][1] == perm[(i+1) % 4][0] for i in range(4)): circ.add(perm)
check("two vertices, two arcs each way: Eulerian circuits", len(circ), 2, 0)
finish()
