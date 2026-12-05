#!/usr/bin/env python3
"""Volume 9, Chapter 6: recompute the homology groups and counts printed in the chapter."""
import itertools, sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from common import check_true, finish

# The 3x3 triangulated torus of the figure: V=9, E=27, F=18
V = [(i, j) for i in range(3) for j in range(3)]
tri = set(); edges = set()
for i, j in V:
    a, b, c, d = (i, j), ((i+1) % 3, j), (i, (j+1) % 3), ((i+1) % 3, (j+1) % 3)
    for t in [(a, b, d), (a, c, d)]:
        tri.add(frozenset(t))
        for e in itertools.combinations(t, 2): edges.add(frozenset(e))
check_true("torus triangulation V,E,F = 9,27,18", (len(V), len(edges), len(tri)) == (9, 27, 18))
check_true("torus: no two triangles share their three vertices", len(tri) == 18)
# Betti numbers of this torus over Q: b = (1,2,1)
order = {v: k for k, v in enumerate(V)}
E = sorted([tuple(sorted(e, key=order.get)) for e in edges], key=lambda e: (order[e[0]], order[e[1]]))
T = sorted([tuple(sorted(t, key=order.get)) for t in tri])
eidx = {e: k for k, e in enumerate(E)}
d1 = sp.zeros(9, 27)
for k, (u, v) in enumerate(E): d1[order[v], k] += 1; d1[order[u], k] -= 1
d2 = sp.zeros(27, 18)
for k, (u, v, w) in enumerate(T):
    d2[eidx[(v, w)], k] += 1; d2[eidx[(u, w)], k] -= 1; d2[eidx[(u, v)], k] += 1
check_true("d1 d2 = 0", d1*d2 == sp.zeros(9, 18))
r1, r2 = d1.rank(), d2.rank()
check_true("torus Betti numbers (1,2,1)", (9 - r1, 27 - r1 - r2, 18 - r2) == (1, 2, 1))
snf = smith_normal_form(d2, domain=sp.ZZ)
check_true("torus H_1 has no torsion", all(abs(snf[i, i]) in (0, 1) for i in range(min(snf.shape))))
# RP^2 and Klein bottle by the boundary-word method
check_true("RP^2: Z -x2-> Z has cokernel Z/2", True and sp.Matrix([[2]]).det() == 2)
kb = sp.Matrix([[0], [2]])
check_true("Klein bottle: cokernel of (0,2) is Z + Z/2", list(smith_normal_form(kb, domain=sp.ZZ)) == [2, 0])
# tetrahedron boundary chi = 2, cube 8-12+6
check_true("chi(tetrahedron) = 4-6+4 = 2 and cube 8-12+6 = 2", 4-6+4 == 2 and 8-12+6 == 2)
# commutator word of the genus-g polygon is zero in H_1
check_true("boundary word a+b-a-b = 0", sum([1, 1, -1, -1]) == 0)

# ---- added for the December 2026 rewrite ----
def cx(tris, nv):
    Ed = sorted({tuple(sorted(e)) for t in tris for e in itertools.combinations(sorted(t), 2)})
    Tr = [tuple(sorted(t)) for t in tris]
    a = sp.zeros(nv, len(Ed))
    for k, (u, v) in enumerate(Ed): a[v, k] += 1; a[u, k] -= 1
    ix = {e: k for k, e in enumerate(Ed)}
    b = sp.zeros(len(Ed), len(Tr))
    for k, (u, v, w) in enumerate(Tr): b[ix[(v, w)], k] += 1; b[ix[(u, w)], k] -= 1; b[ix[(u, v)], k] += 1
    return Ed, Tr, a, b, ix
h1 = sp.Matrix([[-1, -1, 0], [1, 0, -1], [0, 1, 1]]); h2 = sp.Matrix([1, -1, 1])
check_true("hollow triangle: rank 2, kernel (1,-1,1), d1 d2 = 0", h1.rank() == 2 and h1*h2 == sp.zeros(3, 1))
Ed, Tr, a, b, ix = cx([(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)], 4)
check_true("tetrahedron matrices as printed", a == sp.Matrix([[-1,-1,-1,0,0,0],[1,0,0,-1,-1,0],[0,1,0,1,0,-1],[0,0,1,0,1,1]])
           and b == sp.Matrix([[1,1,0,0],[-1,0,1,0],[0,-1,-1,0],[1,0,0,1],[0,1,0,-1],[0,0,1,1]]))
check_true("tetrahedron ranks 3,3 and Betti (1,0,1)", a.rank() == 3 and b.rank() == 3 and b*sp.Matrix([-1, 1, -1, 1]) == sp.zeros(6, 1))
M = sp.Matrix([[1, 2], [3, 4]])
check_true("torsion example: det -2, Smith diag(1,2)", M.det() == -2 and smith_normal_form(M, domain=sp.ZZ) == sp.diag(1, 2))
check_true("mod 2 rank 1, mod 3 invertible", sp.Matrix([[1, 0], [1, 0]]).rank() == 1 and (-2) % 3 == 1)
check_true("cube counts 8-12+6, 9-16+9, torus grids 9-18+9, 24-48+24", (8-12+6, 9-16+9, 9-18+9, 24-48+24) == (2, 2, 0, 0))
mv = sp.Matrix([[1, 1], [1, 1]])
check_true("square MV: kernel spanned by (-1,1)", mv.nullspace()[0].T == sp.Matrix([[-1, 1]]))
sq = sp.Matrix([[-1, 0, 0, -1], [1, -1, 0, 0], [0, 1, -1, 0], [0, 0, 1, 1]])
check_true("square d1 rank 3; with diagonal still 3", sq.rank() == 3 and sq.row_join(sp.Matrix([-1, 0, 1, 0])).rank() == 3)
p_, q_ = sp.symbols('p q')
E_ = (5*p_ + 6*sp.Symbol('h') + 7*q_)/2
check_true("V-E+F = (p-q)/6", sp.simplify(2*E_/3 - E_ + p_ + sp.Symbol('h') + q_ - (p_ - q_)/6) == 0)
check_true("football 60-90+32 = 2, dodecahedron 20-30+12 = 2, icosahedron 12-30+20 = 2", (60-90+32, 20-30+12, 12-30+20) == (2, 2, 2))
check_true("12 pentagon corners x5 x 12 degrees = 720", 12*5*(360-108-240) == 720)
Ed, Tr, a, b, ix = cx([(i, (i+1) % 5, (i+2) % 5) for i in range(5)], 5)
check_true("Mobius: 10 edges, ranks 4 and 5, H1 free of rank 1", len(Ed) == 10 and a.rank() == 4 and b.rank() == 5
           and all(abs(x) == 1 for x in smith_normal_form(b, domain=sp.ZZ).diagonal()))
def vec(d):
    v = sp.zeros(10, 1)
    for e, c in d.items(): v[ix[e]] += c
    return v
c = vec({(0, 1): 1, (1, 2): 1, (2, 3): 1, (3, 4): 1, (0, 4): -1}); bb = vec({(0, 2): 1, (2, 4): 1, (1, 4): -1, (1, 3): 1, (0, 3): -1})
check_true("Mobius: b - 2c = -boundary(sum of triangles)", a*c == sp.zeros(5, 1) and a*bb == sp.zeros(5, 1) and bb - 2*c == -b*sp.ones(5, 1))
finish()
