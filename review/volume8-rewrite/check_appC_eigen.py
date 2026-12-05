#!/usr/bin/env python3
"""Volume 8, Appendix C: the opening power A^10, the Schur and Jordan triangular forms, the Bezout projections and the
Dunford parts of the 3x3 example, the one-chain example, the rank triples of the partitions of 4, the 10^(-1/2) perturbation,
the exponential of the opening matrix and the hump heights, and the nilpotent counts of the workshop and its exercise."""
import itertools, math
import numpy as np, sympy as sp
from common import check, check_true, finish

# opening matrix
A = sp.Matrix([[3, 1], [-1, 1]]); I2 = sp.eye(2); N = A - 2*I2
X = sp.symbols("X")
check_true("chi_A = (X-2)^2", sp.expand(A.charpoly(X).as_expr() - (X - 2)**2) == 0)
check_true("N^2 = 0", N**2 == sp.zeros(2))
check_true("A^10 = [[6144,5120],[-5120,-4096]]", A**10 == sp.Matrix([[6144, 5120], [-5120, -4096]]))
check_true("A^10 = 2^10 I + 10 2^9 N", A**10 == 2**10*I2 + 10*2**9*N)
check("det A^10", -6144*4096 + 5120**2, 1048576, 0); check("2^20", 2**20, 1048576, 0)
check_true("A e1 = 2e1 + v, A e2 = 2e2 + v", A*sp.Matrix([1, 0]) == sp.Matrix([3, -1]) and A*sp.Matrix([0, 1]) == sp.Matrix([1, 1]))
check_true("A^n formula n<=20", all(A**n == 2**n*I2 + n*2**max(n-1, 0)*N if n else A**0 == I2 for n in range(21)))
check_true("A^2 - 4A + 4I = 0", A**2 - 4*A + 4*I2 == sp.zeros(2))
check_true("A^2 = [[8,4],[-4,0]]", A**2 == sp.Matrix([[8, 4], [-4, 0]]))
# triangular forms
P = sp.Matrix([[1, 0], [-1, 1]]); check_true("Jordan-type triangular form [[2,1],[0,2]]", P.inv()*A*P == sp.Matrix([[2, 1], [0, 2]]))
Q = sp.Matrix([[1, 1], [-1, 1]])/sp.sqrt(2); check_true("Schur form [[2,2],[0,2]]", sp.simplify(Q.T*A*Q) == sp.Matrix([[2, 2], [0, 2]]))
# rotation example
R = sp.Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 1]])
check_true("chi_R = (X-1)(X^2+1)", sp.expand(R.charpoly(X).as_expr() - (X - 1)*(X**2 + 1)) == 0)
K = sp.Matrix([[0, -1], [1, 0]]); check_true("K(1,-i) = i(1,-i)", K*sp.Matrix([1, -sp.I]) == sp.I*sp.Matrix([1, -sp.I]))
# Bezout example
B = sp.Matrix([[1, 1, 0], [0, 1, 1], [0, 0, 2]]); I3 = sp.eye(3)
check_true("(X-1)^2 - X(X-2) = 1", sp.expand((X - 1)**2 - X*(X - 2)) == 1)
E1 = -B*(B - 2*I3); E2 = (B - I3)**2
check_true("E1", E1 == sp.Matrix([[1, 0, -1], [0, 1, -1], [0, 0, 0]])); check_true("E2", E2 == sp.Matrix([[0, 0, 1], [0, 0, 1], [0, 0, 1]]))
check_true("E1+E2=I, E1^2=E1, E1E2=0", E1 + E2 == I3 and E1**2 == E1 and E1*E2 == sp.zeros(3))
D = E1 + 2*E2; Nn = B - D
check_true("D", D == sp.Matrix([[1, 0, 1], [0, 1, 1], [0, 0, 2]])); check_true("N", Nn == sp.Matrix([[0, 1, -1], [0, 0, 0], [0, 0, 0]]))
check_true("N^2=0, DN=ND", Nn**2 == sp.zeros(3) and D*Nn == Nn*D)
Dg = sp.diag(1, 1, 2); check_true("diag(A) does not commute with A - diag(A)", Dg*(B - Dg) != (B - Dg)*Dg)
check_true("E2 image is the line (1,1,1), eigenvalue 2", B*sp.Matrix([1, 1, 1]) == 2*sp.Matrix([1, 1, 1]))
# one chain
C = sp.Matrix([[0, 1, 1], [0, 0, 1], [0, 0, 0]])
check_true("kernel dims 1,2,3", [3 - (C**k).rank() for k in (1, 2, 3)] == [1, 2, 3])
check_true("chain N e3, N^2 e3", C*sp.Matrix([0, 0, 1]) == sp.Matrix([1, 1, 0]) and C**2*sp.Matrix([0, 0, 1]) == sp.Matrix([1, 0, 0]))
# partitions of 4
def J(m): return sp.Matrix(m, m, lambda i, j: 1 if j == i + 1 else 0)
trip = {}
for p in [(4,), (3, 1), (2, 2), (2, 1, 1), (1, 1, 1, 1)]:
    M = sp.diag(*[J(m) for m in p]); trip[p] = tuple((M**k).rank() for k in (1, 2, 3))
check_true("rank triples", trip == {(4,): (3, 2, 1), (3, 1): (2, 1, 0), (2, 2): (2, 0, 0), (2, 1, 1): (1, 0, 0), (1, 1, 1, 1): (0, 0, 0)})
check_true("three classes with N^2=0", sum(1 for t in trip.values() if t[0] >= 0 and t[1] == 0) == 3)
# Young figure: kernel dims 4,7,8,9 for blocks 4,2,2,1
M = sp.diag(J(4), J(2), J(2), J(1)); check_true("kernel dims 4,7,8,9", [9 - (M**k).rank() for k in (1, 2, 3, 4)] == [4, 7, 8, 9])
# perturbation
check("10^(-1/2)", 10**-0.5, 0.316, 5e-4)
P12 = np.diag(np.ones(11), 1); P12[11, 0] = 1e-6
check("radius of eigenvalues of J12 + 1e-6 E", float(np.abs(np.linalg.eigvals(P12)).mean()), 10**-0.5, 1e-6)
check("ratio radius / 1e-6", 10**-0.5/1e-6, 3.16e5, 1e3)
# exponential of the opening matrix and humps
t = sp.symbols("t")
check_true("e^{tA} = e^{2t}[[1+t,t],[-t,1-t]]", sp.simplify((A*t).exp() - sp.exp(2*t)*sp.Matrix([[1 + t, t], [-t, 1 - t]])) == sp.zeros(2))
for m, p in [(2, 0.368), (3, 0.271), (4, 0.224)]:
    check(f"hump height m={m}", (m - 1)**(m - 1)*math.exp(-(m - 1))/math.factorial(m - 1), p, 5e-4)
Jm = sp.Matrix(4, 4, lambda i, j: 1 if j == i + 1 else 0)
check_true("corner of e^{t(-I+J_4)} is t^3 e^{-t}/6", sp.simplify(((-sp.eye(4) + Jm)*t).exp()[0, 3] - t**3*sp.exp(-t)/6) == 0)
# workshop counts
def nil(n, q):
    c = 0
    for e in itertools.product(range(q), repeat=n*n):
        Mx = np.array(e).reshape(n, n)
        if not (np.linalg.matrix_power(Mx, n) % q).any(): c += 1
    return c
check("2x2 nilpotent over F2", nil(2, 2), 4, 0); check("2x2 nilpotent over F3", nil(2, 3), 9, 0)
check("2x2 nilpotent over F5", nil(2, 5), 25, 0); check("3x3 nilpotent over F2", nil(3, 2), 64, 0)
c42 = sum(1 for e in itertools.product(range(2), repeat=9)
          if not (np.linalg.matrix_power(np.array(e).reshape(3, 3), 3) % 2).any()
          and (np.linalg.matrix_power(np.array(e).reshape(3, 3), 2) % 2).any())
check("orbit of J3 over F2", c42, 42, 0); check("|GL3(F2)|", 7*6*4, 168, 0)
q = sp.symbols("q")
check_true("2x2 count (2q-1)+(q-1)^2 = q^2", sp.expand(2*q - 1 + (q - 1)**2 - q**2) == 0)
check_true("|GL2|/(q(q-1)) = q^2-1", sp.simplify((q**2 - 1)*(q**2 - q)/(q*(q - 1)) - (q**2 - 1)) == 0)
GL3 = (q**3 - 1)*(q**3 - q)*(q**3 - q**2)
check_true("orbit J2+J1 = (q^3-1)(q+1)", sp.simplify(GL3/(q**3*(q - 1)**2) - (q**3 - 1)*(q + 1)) == 0)
check_true("orbit J3 = q(q^3-1)(q^2-1)", sp.simplify(GL3/(q**2*(q - 1)) - q*(q**3 - 1)*(q**2 - 1)) == 0)
check_true("1 + orbits = q^6", sp.expand(1 + (q**3 - 1)*(q + 1) + q*(q**3 - 1)*(q**2 - 1) - q**6) == 0)
xs = sp.symbols("x0:9"); Xm = sp.Matrix(3, 3, xs); N21 = sp.Matrix([[0, 1, 0], [0, 0, 0], [0, 0, 0]])
check_true("commutant of J2+J1", sp.solve(list(Xm*N21 - N21*Xm), xs, dict=True)[0] == {xs[0]: xs[4], xs[3]: 0, xs[5]: 0, xs[6]: 0})
a, b, c, d, e = sp.symbols("a b c d e"); check_true("det = a^2 e", sp.Matrix([[a, b, c], [0, a, 0], [0, d, e]]).det() == a**2*e)
# commuting example and existing exercise numbers
Ac = sp.Matrix([[2, 1], [1, 2]]); Bc = sp.Matrix([[0, 1], [1, 0]]); check_true("A, B commute", Ac*Bc == Bc*Ac)
check_true("nilcount: 7 partitions of 6 with parts <= 3", sum(1 for p in sp.utilities.iterables.partitions(6) if max(p) <= 3) == 7)
check_true("v8cCb: squared block sizes", sorted(sum([[ -(-m//2), m//2] for m in (4, 3, 2, 1)], []), reverse=True)[:7] == [2, 2, 2, 1, 1, 1, 1])
# --- round 2: x^2+y^2=0 over F_3 has one solution, not three
check("solutions of x^2+y^2=0 over F_3", sum(1 for x in range(3) for y in range(3) if (x * x + y * y) % 3 == 0), 1, 0)
# --- round 3: bridge eigenvectors
_S = sp.Matrix([[1, 2], [2, -2]])
check_true("(2,1) eigenvector with 2", _S*sp.Matrix([2, 1]) == 2*sp.Matrix([2, 1]))
check_true("(1,-2) eigenvector with -3", _S*sp.Matrix([1, -2]) == -3*sp.Matrix([1, -2]))
check("12th root of 1e-6", (1e-6)**(1/12), 0.316, 5e-4)
finish()
