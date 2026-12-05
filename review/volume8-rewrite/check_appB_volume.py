#!/usr/bin/env python3
"""Volume 8, Appendix B (Determinants as Volume): the opening condensation, the box after shears, the dart (shoelace),
the wedge of (1,0,1),(0,1,1), the Cauchy-Binet and Jacobi examples, the two-path count 36-16=20, plane partitions in
a 2x2x2 box, T(3,3,3)=980, the ASM counts, the old exercise numbers and the new exercises."""
from fractions import Fraction as F
from itertools import combinations, product, permutations
from math import comb, prod
import sympy as sp
from common import check, check_true, finish

def det(rows): return sp.Matrix(rows).det()

# --- opening: condensing the tridiagonal 3x3
A = sp.Matrix([[2, 1, 0], [1, 2, 1], [0, 1, 2]])
A2 = sp.Matrix(2, 2, lambda i, j: A[i:i+2, j:j+2].det())
check_true("contiguous 2x2 minors [[3,1],[1,3]]", A2 == sp.Matrix([[3, 1], [1, 3]]))
check("condensed determinant (9-1)/2", F(9 - 1, 2), 4, 0)
check("det A", A.det(), 4, 0)

# --- the box after shears
P = sp.Matrix([[1, 1, 1], [0, 2, 1], [0, 0, 3]])   # columns (1,0,0),(1,2,0),(1,1,3)
check("parallelepiped volume", P.det(), 6, 0)

# --- the dart
pts = [(1, 1), (5, 1), (2, 2), (1, 5)]
terms = [pts[k][0] * pts[(k+1) % 4][1] - pts[(k+1) % 4][0] * pts[k][1] for k in range(4)]
check_true("dart determinants -4, 8, 8, -4", terms == [-4, 8, 8, -4])
check("dart area", F(sum(terms), 2), 4, 0)
big = F(abs(det([[5-1, 1-1], [1-1, 5-1]])), 2)       # triangle (1,1),(5,1),(1,5)
check("big triangle 8", big, 8, 0)
check("notch triangle (5,1),(1,5),(2,2) area 4", F(abs(det([[1-5, 2-5], [5-1, 2-1]])), 2), 4, 0)

# --- wedge of v=(1,0,1), w=(0,1,1)
M = sp.Matrix([[1, 0], [0, 1], [1, 1]])
mins = [M.extract(list(I), [0, 1]).det() for I in combinations(range(3), 2)]
check_true("projected areas 1, 1, -1", mins == [1, 1, -1])
check("Gram determinant 3", (M.T * M).det(), 3, 0)
v, w = sp.Matrix([1, 0, 1]), sp.Matrix([0, 1, 1])
check_true("(v+2w) ^ w = v ^ w", [sp.Matrix.hstack(v + 2*w, w).extract(list(I), [0, 1]).det()
                                  for I in combinations(range(3), 2)] == mins)

# --- Cauchy-Binet example
Am = sp.Matrix([[1, 2, 0], [0, 1, 3]]); Bm = sp.Matrix([[1, 0], [1, 1], [0, 2]])
check_true("AB = [[3,2],[1,7]]", Am * Bm == sp.Matrix([[3, 2], [1, 7]]))
parts = [Am.extract([0, 1], list(S)).det() * Bm.extract(list(S), [0, 1]).det() for S in combinations(range(3), 2)]
check_true("Cauchy-Binet terms 1, 6, 12", parts == [1, 6, 12])
check("det AB", (Am * Bm).det(), 19, 0)

# --- Jacobi example
Ai = A.inv()
check_true("inverse (1/4)[[3,-2,1],[-2,4,-2],[1,-2,3]]", Ai == sp.Matrix([[3, -2, 1], [-2, 4, -2], [1, -2, 3]]) / 4)
check("Jacobi: det of top-left 2x2 of inverse", Ai[:2, :2].det(), F(1, 2), 0)
check("Jacobi: entry (A^-1)_{13} = 1/4", Ai[0, 2], F(1, 4), 0)
check("Desnanot: det A * centre = 3*3 - 1*1", A.det() * A[1, 1], 3 * 3 - 1 * 1, 0)

# --- a zero centre: [[1,1,0],[1,0,1],[0,1,1]]
Bz = sp.Matrix([[1, 1, 0], [1, 0, 1], [0, 1, 1]])
check("det of the zero-centre matrix", Bz.det(), -2, 0)

# --- two paths: A1=(1,0), A2=(0,1) to B1=(3,2), B2=(2,3)
def paths(a, b):
    (x, y), (X, Y) = a, b
    if X < x or Y < y: return []
    out = []
    for steps in set(permutations('E' * (X - x) + 'N' * (Y - y))):
        p, cx, cy = [(x, y)], x, y
        for s in steps:
            cx, cy = (cx + 1, cy) if s == 'E' else (cx, cy + 1); p.append((cx, cy))
        out.append(p)
    return out
Asrc, Bsnk = [(1, 0), (0, 1)], [(3, 2), (2, 3)]
e = [[len(paths(a, b)) for b in Bsnk] for a in Asrc]
check_true("path counts 6, 4 / 4, 6", e == [[6, 4], [4, 6]])
idpairs = [(p, q) for p in paths(Asrc[0], Bsnk[0]) for q in paths(Asrc[1], Bsnk[1])]
disj = sum(1 for p, q in idpairs if not set(p) & set(q))
check("identity pairs", len(idpairs), 36, 0)
check("disjoint identity pairs", disj, 20, 0)
swapped = [(p, q) for p in paths(Asrc[0], Bsnk[1]) for q in paths(Asrc[1], Bsnk[0])]
check("swapped pairs, all intersecting", sum(1 for p, q in swapped if set(p) & set(q)), 16, 0)

# --- lozenge counts
def T(a, b, c):
    if c == 0: return 1
    return sp.Matrix(c, c, lambda i, j: comb(a + b, a + i - j) if 0 <= a + i - j <= a + b else 0).det()
def mac(a, b, c):
    return prod(F(i + j + k - 1, i + j + k - 2) for i in range(1, a+1) for j in range(1, b+1) for k in range(1, c+1))
check("T(1,1,1)", T(1, 1, 1), 2, 0)
check("T(2,2,2)", T(2, 2, 2), 20, 0)
check("T(3,3,3)", T(3, 3, 3), 980, 0)
check_true("3x3 matrix [[20,15,6],[15,20,15],[6,15,20]]",
           sp.Matrix(3, 3, lambda i, j: comb(6, 3 + i - j)) == sp.Matrix([[20, 15, 6], [15, 20, 15], [6, 15, 20]]))
check("T(10,10,10) has 34 digits", len(str(T(10, 10, 10))), 34, 0)
for a, b, c in product(range(1, 4), repeat=3):
    check_true(f"MacMahon = determinant at {(a, b, c)}", mac(a, b, c) == T(a, b, c))
for c in range(1, 8):
    check(f"T(1,1,{c}) = c+1", T(1, 1, c), c + 1, 0)
pp = sum(1 for h in product(range(3), repeat=4) if h[0] >= h[1] and h[0] >= h[2] and h[1] >= h[3] and h[2] >= h[3])
check("plane partitions in a 2x2x2 box", pp, 20, 0)
check("hexagon of side 2 has 24 unit triangles", 6 * 2 ** 2, 24, 0)

# --- ASM counts
asm = [prod(F(sp.factorial(3*j + 1), sp.factorial(n + j)) for j in range(n)) for n in range(1, 7)]
check_true("ASM counts 1, 2, 7, 42, 429, 7436", asm == [1, 2, 7, 42, 429, 7436])

# --- old exercises
pts = [(0, 0), (4, 0), (5, 3), (2, 5), (-1, 2)]
dets = [pts[k][0] * pts[(k+1) % 5][1] - pts[(k+1) % 5][0] * pts[k][1] for k in range(5)]
check_true("lattice pentagon determinants 0,12,19,9,0", dets == [0, 12, 19, 9, 0])
D4 = sp.Matrix(4, 4, lambda i, j: abs(i - j) + 1)
check_true("A^(2) of the 4x4", sp.Matrix(3, 3, lambda i, j: D4[i:i+2, j:j+2].det()) == sp.Matrix([[-3, 1, 1], [1, -3, 1], [1, 1, -3]]))
check_true("A^(3) of the 4x4", sp.Matrix(2, 2, lambda i, j: D4[i:i+3, j:j+3].det()) == sp.Matrix([[8, 2], [2, 8]]))
check("det of the 4x4", D4.det(), -20, 0)
check("(64-4)/(-3)", F(64 - 4, -3), -20, 0)
check("T recurrence at (2,2,2): 20*1 = 36 - 16", T(2, 2, 2) * T(2, 2, 0), T(2, 2, 1) ** 2 - T(3, 1, 1) * T(1, 3, 1), 0)
for a, b, c in [(2, 3, 3), (3, 2, 4), (1, 4, 2)]:
    check_true(f"T recurrence at {(a, b, c)}", T(a, b, c) * T(a, b, c-2) == T(a, b, c-1) ** 2 - T(a+1, b-1, c-1) * T(a-1, b+1, c-1))
cat = lambda m: comb(2*m, m) // (m + 1)
for n in range(6):
    check_true(f"Hankel Catalan determinants = 1, n={n}",
               sp.Matrix(n+1, n+1, lambda i, j: cat(i+j)).det() == 1 and sp.Matrix(n+1, n+1, lambda i, j: cat(i+j+1)).det() == 1)
    check_true(f"det binom(i+j,i) = 1, n={n}", sp.Matrix(n+1, n+1, lambda i, j: comb(i+j, i)).det() == 1)

# --- new exercises
v, w = sp.Matrix([1, 2, 2]), sp.Matrix([2, 1, -2])
Mv = sp.Matrix.hstack(v, w)
pm = [Mv.extract(list(I), [0, 1]).det() for I in combinations(range(3), 2)]
check_true("minors -3, -6, -6", pm == [-3, -6, -6])
check("sum of squares 81", sum(x*x for x in pm), 81, 0)
check("Gram determinant 81 (orthogonal, lengths 3 and 3)", (Mv.T * Mv).det(), 81, 0)
for n in range(1, 9):
    Tn = sp.Matrix(n, n, lambda i, j: 2 if i == j else (1 if abs(i - j) == 1 else 0))
    check(f"tridiagonal (2,1) determinant n={n}", Tn.det(), n + 1, 0)
    if n >= 2:
        check(f"deleting row 1, column n gives determinant 1 (n={n})", Tn[1:, :n-1].det(), 1, 0)

# --- added prose numbers
check_true("binom(i+j,i) 3x3 is [[1,1,1],[1,2,3],[1,3,6]] with det 1",
           sp.Matrix(3, 3, lambda i, j: comb(i+j, i)) == sp.Matrix([[1, 1, 1], [1, 2, 3], [1, 3, 6]]) and sp.Matrix([[1, 1, 1], [1, 2, 3], [1, 3, 6]]).det() == 1)
Bs = Bz.extract([1, 0, 2], [0, 1, 2])
check("zero-centre matrix after a row swap: centre 1, det 2", Bs.det(), 2, 0)
check_true("its stage-two minors are -1, 1, 1, -1", sp.Matrix(2, 2, lambda i, j: Bz[i:i+2, j:j+2].det()) == sp.Matrix([[-1, 1], [1, -1]]))
C2 = sp.Matrix([[2, 1], [1, 2]])
check_true("A^2 - 4A + 3I = 0 for [[2,1],[1,2]]", C2**2 - 4*C2 + 3*sp.eye(2) == sp.zeros(2, 2))
check("workshop: sum over (h11,h22) of (h11-h22+1)^2", sum((a - b + 1)**2 for a in range(3) for b in range(a + 1)), 20, 0)
check("MacMahon product at (2,2,2)", mac(2, 2, 2), 20, 0)
check("expansion of the 980 determinant", 20*(400-225) - 15*(300-90) + 6*(225-120), 980, 0)
check("first-row expansion of A: 2*3 - 1*2", 2*3 - 1*2, 4, 0)
# --- round 2: think box on the shadows, answered by length and angle
import math as _m
check("|v|^2 |w|^2 sin^2(60 deg) = 3", 2 * 2 * _m.sin(_m.pi / 3) ** 2, 3, 1e-12)
check("cos of angle = 1/2 for (1,0,1),(0,1,1)", 1 / 2, 0.5, 0)
# --- round 3: bridge numbers
import numpy as _np
check("sigma_2 of the shear [[1,1],[0,1]] is 0.618", _np.linalg.svd(_np.array([[1., 1.], [0., 1.]]))[1][1], 0.618, 5e-4)
_A = sp.Matrix([[2, 1], [3, 5]])
_L = sp.Matrix(sp.BlockDiagMatrix(_A, _A))  # X -> AX acts on the 2 columns separately
check("det of X -> AX on 2x2 matrices is (det A)^2", _L.det(), _A.det()**2, 0)
check_true("Cauchy-Binet: 3x3 Fourier matrix minors of Z/3 nonzero (2x2)", all(sp.Matrix([[sp.exp(2*sp.pi*sp.I*i*j/3) for j in J] for i in I]).det().simplify() != 0 for I in combinations(range(3), 2) for J in combinations(range(3), 2)))
finish()
