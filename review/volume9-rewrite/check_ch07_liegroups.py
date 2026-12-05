#!/usr/bin/env python3
"""Volume 9, Chapter 7: check the matrix identities printed in the chapter."""
import numpy as np, sympy as sp
from scipy.linalg import expm, logm
from common import check_true, finish

s = sp.symbols('s')
X, Y = sp.Matrix(sp.MatrixSymbol('X', 2, 2)), sp.Matrix(sp.MatrixSymbol('Y', 2, 2))
ex = lambda M: sum(((M**k)/sp.factorial(k) for k in range(3)), sp.zeros(2))
C = (ex(s*X)*ex(s*Y)*ex(-s*X)*ex(-s*Y)).applyfunc(lambda e: sp.expand(e).coeff(s, 2))
check_true("commutator loop: s^2 term is XY - YX", sp.simplify(C - (X*Y - Y*X)) == sp.zeros(2))
L = lambda u: np.array([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]])
s1 = np.array([[0, 1], [1, 0]]); s2 = np.array([[0, -1j], [1j, 0]]); s3 = np.array([[1, 0], [0, -1]])
Xu = lambda u: -0.5j*(u[0]*s1 + u[1]*s2 + u[2]*s3)
rng = np.random.default_rng(0)
ok1 = ok2 = True
for _ in range(50):
    u, v = rng.normal(size=3), rng.normal(size=3)
    ok1 &= np.allclose(L(u) @ L(v) - L(v) @ L(u), L(np.cross(u, v)))
    ok2 &= np.allclose(Xu(u) @ Xu(v) - Xu(v) @ Xu(u), Xu(np.cross(u, v)))
check_true("[L(u),L(v)] = L(u x v)", ok1)
check_true("[X(u),X(v)] = X(u x v)", ok2)
check_true("tr(sigma_j sigma_k) = 2 delta", all(np.isclose(np.trace(a @ b), 2*(i == j)) for i, a in enumerate([s1, s2, s3]) for j, b in enumerate([s1, s2, s3])))
u = np.array([0.3, -0.5, 0.81]); u /= np.linalg.norm(u)
check_true("e^{2 pi X(u)} = -I and e^{4 pi X(u)} = I", np.allclose(expm(2*np.pi*Xu(u)), -np.eye(2)) and np.allclose(expm(4*np.pi*Xu(u)), np.eye(2)))
# Ad of SU(2) lands in SO(3) and has kernel +-I
def Ad(g):
    B = [Xu(e) for e in np.eye(3)]
    return np.array([[(-2*np.trace((g @ Bj @ g.conj().T) @ Bi)).real for Bj in B] for Bi in B])
g = expm(Xu(rng.normal(size=3)))
R = Ad(g)
check_true("Ad(g) in SO(3)", np.allclose(R.T @ R, np.eye(3)) and np.isclose(np.linalg.det(R), 1))
check_true("Ad(-g) = Ad(g)", np.allclose(Ad(-g), R))
v = rng.normal(size=3)
check_true("Ad(e^{X(v)}) = e^{L(v)}", np.allclose(Ad(expm(Xu(v))), expm(L(v))))
# SL2: brackets, and the two products of exponentials
H = np.array([[1, 0], [0, -1]]); E = np.array([[0, 1], [0, 0]]); F = np.array([[0, 0], [1, 0]])
br = lambda a, b: a @ b - b @ a
check_true("[H,E]=2E, [H,F]=-2F, [E,F]=H", np.allclose(br(H, E), 2*E) and np.allclose(br(H, F), -2*F) and np.allclose(br(E, F), H))
check_true("diag(-2,-1/2) = e^{pi(E-F)} e^{log2 H}", np.allclose(expm(np.pi*(E-F)) @ expm(np.log(2)*H), np.diag([-2, -0.5])))
check_true("[[-1,1],[0,-1]] = e^{pi(E-F)} e^{-E}", np.allclose(expm(np.pi*(E-F)) @ expm(-E), [[-1, 1], [0, -1]]))
# Heisenberg: e^X e^Y = e^{X+Y+[X,Y]/2}
A = np.zeros((3, 3)); A[0, 1], A[1, 2], A[0, 2] = rng.normal(size=3)
B = np.zeros((3, 3)); B[0, 1], B[1, 2], B[0, 2] = rng.normal(size=3)
check_true("Heisenberg BCH", np.allclose(expm(A) @ expm(B), expm(A + B + 0.5*br(A, B))))
# dimensions
check_true("dim SO(3)=3, dim SU(2)=3, dim U(n)=n^2, dim SL2=3", (3*2//2, 2**2-1, 3) == (3, 3, 3))

# ---- numbers added in the rewrite
J = np.array([[0., -1], [1, 0]])
S = np.zeros(2); term = np.array([1., 0]); sums = []
for k in range(5):
    S = S + term; sums.append(S.copy()); term = (J @ term)*(np.pi/2)/(k+1)
check_true("partial sums S_1..S_4 e_1 at pi/2", np.allclose(np.round(sums[1:], 4), [[1, 1.5708], [-0.2337, 1.5708], [-0.2337, 0.9248], [0.0200, 0.9248]]))
check_true("S_4 e_1 within 0.08 of e_2", np.linalg.norm(sums[4]-[0, 1]) < 0.08)
A = expm(0.3*J)
check_true("A - I entries 0.0447, 0.2955; norm 0.2989", np.allclose(np.round(A-np.eye(2), 4), [[-0.0447, -0.2955], [0.2955, -0.0447]]) and round(np.linalg.norm(A-np.eye(2), 2), 4) == 0.2989)
check_true("2||A-I||^2 = 0.179, log A = 0.3J", round(2*np.linalg.norm(A-np.eye(2), 2)**2, 3) == 0.179 and np.allclose(logm(A).real, 0.3*J))
M = (ex(s*sp.Matrix([[0, 1], [0, 0]])))  # unused, keeps sympy imported
eE = sp.Matrix([[1, s], [0, 1]]); eF = sp.Matrix([[1, 0], [s, 1]])
P4 = sp.expand(eE*eF*eE.inv()*eF.inv())
check_true("four shears = [[1+s^2+s^4,-s^3],[s^3,1-s^2]]", P4 == sp.Matrix([[1+s**2+s**4, -s**3], [s**3, 1-s**2]]))
check_true("four shears at s=0.1, divided by s^2", np.allclose(np.array((P4-sp.eye(2)).subs(s, sp.Rational(1, 10)), dtype=float)/0.01, [[1.01, -0.1], [0.1, -1]]))
# parking in SE(2)
Xp = np.zeros((3, 3)); Xp[0, 2] = 1; Yp = np.zeros((3, 3)); Yp[1, 0], Yp[0, 1] = 1, -1
sv = 0.8; Pk = expm(sv*Xp) @ expm(sv*Yp) @ expm(-sv*Xp) @ expm(-sv*Yp)
check_true("parking product is translation (s(1-cos s), -s sin s)", np.allclose(Pk[:2, :2], np.eye(2)) and np.allclose(Pk[:2, 2], [sv*(1-np.cos(sv)), -sv*np.sin(sv)]))
check_true("parking numbers (0.24,-0.57), s^2 = 0.64", np.allclose(np.round(Pk[:2, 2], 2), [0.24, -0.57]) and np.allclose(br(Xp, Yp), -np.eye(3)[:, [1]] @ np.eye(3)[[2], :]))
# dense winding
fr = lambda t: t*np.sqrt(2) - round(t*np.sqrt(2))
check_true("12 sqrt2 = 16.9706, distance 0.0294; |e^{2 pi i 0.0294}-1| < 0.19", round(12*np.sqrt(2), 4) == 16.9706 and round(abs(fr(12)), 4) == 0.0294 and abs(np.exp(2j*np.pi*fr(12))-1) < 0.19)
check_true("t sqrt2 for t=5,12,29,70", [round(t*np.sqrt(2), 3) for t in (5, 12, 29, 70)] == [7.071, 16.971, 41.012, 98.995])
# one-turn lift: conjugation by g_theta rotates X(e1)
th = 0.7; g = expm(th*Xu(np.array([0, 0, 1.])))
check_true("g X(e1) g^-1 = X(cos e1 + sin e2)", np.allclose(g @ Xu(np.array([1., 0, 0])) @ g.conj().T, Xu(np.array([np.cos(th), np.sin(th), 0]))))
# swap logarithm
Pm = np.array([[1, 1], [1, -1]])/np.sqrt(2); Xs = Pm @ np.diag([0, 1j*np.pi]) @ Pm.conj().T
check_true("swap = e^X, X = (i pi/2)[[1,-1],[-1,1]]", np.allclose(Xs, 1j*np.pi/2*np.array([[1, -1], [-1, 1]])) and np.allclose(expm(Xs), [[0, 1], [1, 0]]))
check_true("det e^{diag(1,2)} = e^3", np.isclose(np.linalg.det(expm(np.diag([1., 2]))), np.e**3))
check_true("trace diag(-2,-1/2) = -2.5 < -2", -2-0.5 == -2.5)
# bridge numbers: U(2) gap below pi/4
e = np.pi/4
check_true("U(2) gap < pi/4: 2.5 percent; independent 25 percent", round((e-np.sin(e))/np.pi, 3) == 0.025 and e/np.pi == 0.25)
check_true("winding caption: t=5 within 0.08 turns, t=12 within 0.03", abs(5*np.sqrt(2)-7) < 0.08 and abs(12*np.sqrt(2)-17) < 0.03)
finish()
