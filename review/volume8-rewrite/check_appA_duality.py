#!/usr/bin/env python3
"""Volume 8, Appendix A (Spaces, Quotients and Duality): the exchange example, vectors up to a constant, the dual basis
of (1,0),(1,1), the 1-9 matrix and its certificate, the four clubs, Eventown by brute force, Lights Out (board ranks,
P_6, P_7, single-light patterns), Simpson weights, the endpoint quotient, the six interpolation points and the
new exercises (complements of singletons, dual bases over Q and F_2, mixed measurements)."""
from fractions import Fraction as F
from itertools import combinations, product
import sympy as sp
from common import check, check_true, finish

# --- exchange, step by step: (e1,e2,e3) -> (v1,e2,e3) -> (v1,v2,e3)
v1, v2, e3 = sp.Matrix([1, 1, 0]), sp.Matrix([0, 1, 1]), sp.Matrix([0, 0, 1])
check_true("v1, v2, e3 span R^3", sp.Matrix.hstack(v1, v2, e3).det() != 0)
check_true("e1 = v1 - v2 + e3, e2 = v2 - e3", (v1 - v2 + e3, v2 - e3) == (sp.Matrix([1, 0, 0]), sp.Matrix([0, 1, 0])))

# --- vectors up to a constant: f(x) = (x2-x1, x3-x2)
f = lambda x: (x[1] - x[0], x[2] - x[1])
check_true("f(5,7,4) = f(0,2,-1) = (2,-3)", f((5, 7, 4)) == f((0, 2, -1)) == (2, -3))
check_true("f kills (1,1,1)", f((1, 1, 1)) == (0, 0))

# --- a dual basis by hand: e1=(1,0), e2=(1,1)
B = sp.Matrix([[1, 1], [0, 1]])
D = B.inv()                                 # rows are the dual forms
check_true("dual forms x-y and y", D == sp.Matrix([[1, -1], [0, 1]]))
check_true("(3,5) = -2 e1 + 5 e2", list(D * sp.Matrix([3, 5])) == [-2, 5])
B2 = sp.Matrix([[2, 1], [0, 1]])
check_true("rescaling e1 to 2e1 halves its form", B2.inv().row(0) == sp.Matrix([[F(1, 2), F(-1, 2)]]))

# --- quotient by X^2+1: (2+3X)(1-X) = 5 + X
X = sp.symbols('X')
check_true("(2+3X)(1-X) mod X^2+1 = 5+X", sp.rem(sp.expand((2 + 3*X) * (1 - X)), X**2 + 1, X) == 5 + X)

# --- the 1-9 matrix
A = sp.Matrix(3, 3, range(1, 10))
check("rank of the 1-9 matrix", A.rank(), 2, 0)
y = sp.Matrix([1, -2, 1])
check_true("column relation c1-2c2+c3=0", A * y == sp.zeros(3, 1))
check_true("row relation r1-2r2+r3=0", y.T * A == sp.zeros(1, 3))
check_true("x=(-1,1,0) solves Ax=(1,1,1)", A * sp.Matrix([-1, 1, 0]) == sp.Matrix([1, 1, 1]))
check("certificate y.b for b=(1,0,0)", (y.T * sp.Matrix([1, 0, 0]))[0], 1, 0)

# --- the 3-equation certificate of the figure
A3 = sp.Matrix([[1, 0], [0, 1], [1, 1]])
check_true("(-1,-1,1) kills the image of (x1,x2,x1+x2)", sp.Matrix([[-1, -1, 1]]) * A3 == sp.zeros(1, 2))

# --- four clubs, four residents
clubs = [set(range(1, 5)) - {i} for i in range(1, 5)]
check_true("complements of singletons in {1..4}: odd sizes, even overlaps",
           all(len(c) % 2 == 1 for c in clubs) and all(len(a & b) % 2 == 0 for a, b in combinations(clubs, 2)))
for n in range(2, 11, 2):
    cl = [set(range(n)) - {i} for i in range(n)]
    check_true(f"complements of singletons work for n={n}",
               all(len(c) % 2 for c in cl) and all(len(a & b) % 2 == 0 for a, b in combinations(cl, 2)))
cl = [set(range(5)) - {i} for i in range(5)]
check_true("complements of singletons fail for n=5 (even sizes)", all(len(c) % 2 == 0 for c in cl))

# --- Oddtown and Eventown maxima by brute force for small n
def maxfam(n, size_par, int_par):
    subsets = [s for s in range(1 << n) if bin(s).count('1') % 2 == size_par]
    best = 0
    def grow(fam, start):
        nonlocal best
        best = max(best, len(fam))
        for k in range(start, len(subsets)):
            s = subsets[k]
            if all(bin(s & t).count('1') % 2 == int_par for t in fam):
                grow(fam + [s], k + 1)
    grow([], 0)
    return best
for n in range(1, 6):
    check(f"Oddtown maximum for n={n}", maxfam(n, 1, 0), n, 0)
    check(f"Eventown maximum for n={n}", maxfam(n, 0, 0), 2 ** (n // 2), 0)
check("Eventown with 32 residents", 2 ** 16, 65536, 0)

# --- Lights Out over F_2
def board(n):
    M = sp.zeros(n * n, n * n)
    for r in range(n):
        for c in range(n):
            for dr, dc in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                rr, cc = r + dr, c + dc
                if 0 <= rr < n and 0 <= cc < n:
                    M[r * n + c, rr * n + cc] = 1
    return M
def rank2(M):
    return _rank_mod2([[int(x) % 2 for x in M.row(i)] for i in range(M.rows)])
def _rank_mod2(rows):
    rows = [int(''.join(map(str, r)), 2) for r in rows]
    rank = 0
    for bit in reversed(range(max(r.bit_length() for r in rows) if rows else 0)):
        piv = next((i for i in range(rank, len(rows)) if rows[i] >> bit & 1), None)
        if piv is None: continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        for i in range(len(rows)):
            if i != rank and rows[i] >> bit & 1: rows[i] ^= rows[rank]
        rank += 1
    return rank
for n, kdim in ((3, 0), (4, 4), (5, 2), (6, 0)):
    check(f"Lights Out {n}x{n}: kernel dimension", n * n - rank2(board(n)), kdim, 0)
check("solvable 5x5 boards", 2 ** rank2(board(5)), 2 ** 23, 0)
def Bn(n):
    return sp.Matrix(n, n, lambda i, j: 1 if abs(i - j) <= 1 else 0)
def Pmat(n, k):
    P0, P1 = sp.zeros(n, n), sp.eye(n)
    for _ in range(k - 1):
        P0, P1 = P1, (Bn(n) * P1 + P0).applyfunc(lambda x: x % 2)
    return P1
P6 = Pmat(5, 6)
check_true("P_6 = B^5 + B for n=5", P6 == (Bn(5) ** 5 + Bn(5)).applyfunc(lambda x: x % 2))
check_true("P_6 printed", P6 == sp.Matrix([[0,1,1,0,1],[1,1,1,0,0],[1,1,0,1,1],[0,0,1,1,1],[1,0,1,1,0]]))
for b, c in product((0, 1), repeat=2):
    check_true(f"(b+c,b,c,b,b+c) in ker P_6, (b,c)=({b},{c})",
               all(x % 2 == 0 for x in P6 * sp.Matrix([(b + c) % 2, b, c, b, (b + c) % 2])))
check("dim ker P_6", 5 - _rank_mod2([[int(x) for x in P6.row(i)] for i in range(5)]), 2, 0)
check_true("P_4 = B^3 for n=3", Pmat(3, 4) == (Bn(3) ** 3).applyfunc(lambda x: x % 2))
check("det P_4 mod 2 (n=3)", Pmat(3, 4).det() % 2, 1, 0)
check_true("P_5 = 0 for n=4", Pmat(4, 5) == sp.zeros(4, 4))
P7 = Pmat(6, 7)
check_true("P_7 = B^6 + B^4 + I for n=6", P7 == (Bn(6) ** 6 + Bn(6) ** 4 + sp.eye(6)).applyfunc(lambda x: x % 2))
check_true("P_7 rows printed", P7 == sp.Matrix([[1,0,0,0,1,0],[0,1,0,1,0,1],[0,0,0,0,1,0],[0,1,0,0,0,0],[1,0,1,0,1,0],[0,1,0,0,0,1]]))
check("det P_7 mod 2", P7.det() % 2, 1, 0)
# 3x3 single-light press patterns (cells numbered (r,c), 1-based)
A9 = board(3)
def effect(presses):
    v = sp.zeros(9, 1)
    for r, c in presses: v[(r - 1) * 3 + c - 1] = 1
    return [(x % 2) for x in A9 * v]
def single(r, c):
    t = [0] * 9; t[(r - 1) * 3 + c - 1] = 1; return t
check_true("corner pattern", effect([(1, 1), (1, 3), (3, 1), (2, 3), (3, 2)]) == single(1, 1))
check_true("edge pattern", effect([(2, 2), (3, 1), (3, 2), (3, 3)]) == single(1, 2))
check_true("centre pattern", effect([(1, 2), (2, 1), (2, 2), (2, 3), (3, 2)]) == single(2, 2))

# --- Lagrange basis at 0, 1/2, 1 and Simpson weights
nodes = [F(0), F(1, 2), F(1)]
def L(j):
    p = sp.Integer(1)
    for k, xk in enumerate(nodes):
        if k != j: p *= (X - xk) / (nodes[j] - xk)
    return sp.expand(p)
w = [sp.integrate(L(j), (X, 0, 1)) for j in range(3)]
check_true("Simpson weights 1/6, 2/3, 1/6", w == [sp.Rational(1, 6), sp.Rational(2, 3), sp.Rational(1, 6)])
check_true("Simpson exact on X^3", sum(wi * xi ** 3 for wi, xi in zip(w, nodes)) == sp.Rational(1, 4))
check_true("Simpson not exact on X^4", sum(wi * xi ** 4 for wi, xi in zip(w, nodes)) != sp.Rational(1, 5))
check("L_1(1/4) = 3/4 (figure)", float(L(1).subs(X, sp.Rational(1, 4))), 0.75, 1e-12)

# --- the endpoint quotient of cubics
P = 1 + 2*X + 3*X**2 + 4*X**3
check_true("P(0)=1, P(1)=10, representative 1+9X", (P.subs(X, 0), P.subs(X, 1)) == (1, 10))
check_true("P - (1+9X) in span(X^2-X, X^3-X)", sp.expand(P - (1 + 9*X) - 3*(X**2 - X) - 4*(X**3 - X)) == 0)

# --- six interpolation points for quadrics
pts = [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (0, 2)]
M = sp.Matrix([[1, x, y, x*x, x*y, y*y] for x, y in pts])
check("|det| of the six-point matrix is 4, a power of two", abs(M.det()), 4, 0)
circ = [(sp.cos(2*sp.pi*k/6), sp.sin(2*sp.pi*k/6)) for k in range(6)]
check("six circle points fail", sp.simplify(sp.Matrix([[1, x, y, x*x, x*y, y*y] for x, y in circ]).det()), 0, 0)

# --- complements count over F_2 (k=1, n=2: q^{k(n-k)} = 2)
check("complements of a line in F_2^2", sum(1 for v in [(0, 1), (1, 1), (1, 0)] if v != (1, 0)), 2, 0)

# --- new exercise: dual basis of (1,1,0),(0,1,1),(1,0,1)
Bv = sp.Matrix([[1, 0, 1], [1, 1, 0], [0, 1, 1]])   # columns are the vectors
check("det over Q", Bv.det(), 2, 0)
Dv = Bv.inv()
check_true("dual forms (x+y-z)/2, (-x+y+z)/2, (x-y+z)/2",
           Dv == sp.Matrix([[1, 1, -1], [-1, 1, 1], [1, -1, 1]]) / 2)
check_true("sum is zero over F_2", all(x % 2 == 0 for x in Bv * sp.Matrix([1, 1, 1])))

# --- new exercise: phi0 = P(0), phi1 = P'(0), phi2 = int_0^1 P on R[X]_{<=2}
Q = [1 - 3*X**2, X - sp.Rational(3, 2)*X**2, 3*X**2]
phis = [lambda p: p.subs(X, 0), lambda p: sp.diff(p, X).subs(X, 0), lambda p: sp.integrate(p, (X, 0, 1))]
check_true("dual basis 1-3X^2, X-3X^2/2, 3X^2", all(phis[i](Q[j]) == (1 if i == j else 0) for i in range(3) for j in range(3)))
p = 2 + X + X**2
check_true("2+X+X^2 = 2 Q0 + 1 Q1 + (17/6) Q2", sp.expand(2*Q[0] + Q[1] + sp.Rational(17, 6)*Q[2] - p) == 0)

# --- the bridge: P -> P'(1) is unbounded for the sup norm on [0,1]
check_true("X^n has sup 1 on [0,1] and derivative n at 1", all(sp.diff(X**n, X).subs(X, 1) == n for n in range(1, 8)))
check("area of the image of the unit square under (2x+y, x+2y)", sp.Matrix([[2, 1], [1, 2]]).det(), 3, 0)
check_true("trace pairing: tr(E21 X) = x12", (sp.Matrix([[0, 0], [1, 0]]) * sp.Matrix(2, 2, sp.symbols('x11 x12 x21 x22'))).trace() == sp.Symbol('x12'))
# --- round 2: the 32-person think box (everyone but i) and the bridge to Appendix B
cl32 = [set(range(32)) - {i} for i in range(32)]
check_true("32 big clubs: sizes 31 odd, overlaps 30 even", all(len(c) == 31 for c in cl32) and all(len(a & b) == 30 for a, b in combinations(cl32, 2)))
check("bridge: det of tridiag(1,2,1) 3x3", sp.Matrix([[2, 1, 0], [1, 2, 1], [0, 1, 2]]).det(), 4, 0)
finish()
