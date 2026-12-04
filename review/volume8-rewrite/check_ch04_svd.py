#!/usr/bin/env python3
"""Volume 8, Chapter 4: the ellipse example, the figure's error fractions (recomputed from the original panel of the
figure), the photograph budget, Eckart-Young, the exercises with numbers."""
import re, pathlib
from math import sqrt
import numpy as np
from common import check, check_true, finish
root = pathlib.Path(__file__).resolve().parents[2]
A = np.array([[3., 0], [4, 5]]); s = np.linalg.svd(A, compute_uv=False)
check("sigma_1 = 3 sqrt5", s[0], 3 * sqrt(5), 1e-12); check("sigma_2 = sqrt5", s[1], sqrt(5), 1e-12)
W = np.array([[2, -1], [1, 2]]) / sqrt(5); P = W.T @ A
check_true("polar factor W orthogonal, P = W^T A symmetric positive", np.allclose(W @ W.T, np.eye(2)) and np.allclose(P, P.T) and np.all(np.linalg.eigvalsh(P) > 0))
check_true("P = sqrt5 (2 1;1 2)", np.allclose(P, sqrt(5) * np.array([[2, 1], [1, 2]])))
# figure: the last panel is the original, as intensities 1 - darkness
t = (root / "volume8-analysis/figures/linear-ch06-lowrank.tex").read_text()
O = np.zeros((32, 32))
for v, x, y in re.findall(r"\\fill\[black!(\d+)\] \((-?[\d.]+),(-?[\d.]+)\)", t):
    x, y = float(x), float(y)
    if x >= 114: O[31 - int(y), int(x - 114)] = int(v) / 100
M = 1 - O; sv = np.linalg.svd(M, compute_uv=False)
for k, printed in ((1, 0.30), (3, 0.16), (8, 0.065)):
    check(f"relative Frobenius error of rank {k}", sqrt((sv[k:] ** 2).sum() / (sv ** 2).sum()), printed, 0.005)
check_true("rank 8 costs 520 numbers", 8 * 65 == 520)
check_true("photograph: 24 triples fit, 25 do not", 24 * 2001 == 48024 <= 50000 < 25 * 2001 == 50025)
rng = np.random.default_rng(4)
for _ in range(20):
    m, n, k = 7, 5, 2
    A = rng.normal(size=(m, n)); U, s, Vt = np.linalg.svd(A); Ak = (U[:, :k] * s[:k]) @ Vt[:k]
    B = rng.normal(size=(m, k)) @ rng.normal(size=(k, n))
    check_true("Eckart-Young (both norms)", np.linalg.norm(A - B, 2) >= s[k] - 1e-12 and np.linalg.norm(A - B) ** 2 >= (s[k:] ** 2).sum() - 1e-9)
    check_true("pseudo-inverse = numpy pinv", np.allclose(np.linalg.pinv(A), Vt.T @ np.diag(1 / s) @ U[:, :n].T))
# pcatoy
X = np.array([[-2, -1], [-1, -1], [0, 0], [1, 1], [2, 1]], float); G = X.T @ X
w, V = np.linalg.eigh(G)
check("PCA slope 1/phi", V[1, 1] / V[0, 1], (sqrt(5) - 1) / 2, 1e-12)
check("explained variance", w[1] / w.sum(), (7 + 3 * sqrt(5)) / 14, 1e-12)
check("explained variance ~ 0.979", w[1] / w.sum(), 0.979, 5e-4)
# pinv of all-ones 2x2 is all-ones/4
check_true("pinv(J_2) = J_2/4", np.allclose(np.linalg.pinv(np.ones((2, 2))), np.ones((2, 2)) / 4))
# matrix completion
C = np.array([[2, 4, 20 / 3], [3, 6, 10], [1.5, 3, 5]])
check_true("completion has rank 1", np.linalg.matrix_rank(C) == 1)
# --- numbers added in the rewrite ---
A0 = np.array([[3., 0], [4, 5]])
check("|A(1,1)/sqrt2| = sqrt45", np.linalg.norm(A0 @ [1, 1]) / sqrt(2), sqrt(45), 1e-12)
check("|A(-1,1)/sqrt2| = sqrt5", np.linalg.norm(A0 @ [-1, 1]) / sqrt(2), sqrt(5), 1e-12)
check_true("eigenvectors (1,-2), (0,1)", np.allclose(A0 @ [1, -2], [3, -6]) and np.allclose(A0 @ [0, 1], [0, 5]))
check("sqrt45 ~ 6.71", sqrt(45), 6.71, 5e-3); check("norms: Frobenius sqrt50 ~ 7.07", np.linalg.norm(A0), 7.07, 5e-3)
check("nuclear 4 sqrt5 ~ 8.94", np.linalg.svd(A0, compute_uv=False).sum(), 8.94, 5e-3)
# 2x3 example
B = np.array([[3., 2, 2], [2, 3, -2]]); check_true("2x3: singular values 5,3", np.allclose(np.linalg.svd(B, compute_uv=False), [5, 3]))
v1 = np.array([1, 1, 0]) / sqrt(2); v2 = np.array([1, -1, 4]) / sqrt(18); v3 = np.array([2, -2, -1]) / 3
u1 = np.array([1, 1]) / sqrt(2); u2 = np.array([1, -1]) / sqrt(2)
check_true("2x3: Av1=5u1, Av2=3u2, Av3=0", np.allclose(B @ v1, 5 * u1) and np.allclose(B @ v2, 3 * u2) and np.allclose(B @ v3, 0))
check_true("2x3: rank-one expansion", np.allclose(5 * np.outer(u1, v1) + 3 * np.outer(u2, v2), B))
# dilation of (3 4)
H = np.array([[0., 3, 4], [3, 0, 0], [4, 0, 0]]); check_true("dilation spectrum 5,0,-5", np.allclose(np.linalg.eigvalsh(H), [-5, 0, 5]))
check_true("dilation eigenvectors", np.allclose(H @ [1, .6, .8], 5 * np.array([1, .6, .8])) and np.allclose(H @ [0, 4, -3], 0))
# polar example
Ap = np.array([[0., -2], [1, 0]]); check_true("polar: A = W diag(1,2)", np.allclose(np.array([[0, -1], [1, 0]]) @ np.diag([1, 2]), Ap))
check_true("polar: eigenvalues +-i sqrt2", np.allclose(sorted(np.linalg.eigvals(Ap).imag), [-sqrt(2), sqrt(2)]))
# best rank one of I+J
IJ = np.eye(3) + np.ones((3, 3)); U, s, Vt = np.linalg.svd(IJ); A1 = s[0] * np.outer(U[:, 0], Vt[0])
check_true("best rank one is 4J/3", np.allclose(A1, 4 / 3 * np.ones((3, 3))))
check("rank-one error squared Frobenius", np.linalg.norm(IJ - A1) ** 2, 2, 1e-12)
check("error of J", np.linalg.norm(IJ - np.ones((3, 3))) ** 2, 3, 1e-12)
for u in (np.array([1, -1, 0]) / sqrt(2), np.array([1, 1, -2]) / sqrt(6)):
    M = IJ - np.outer(u, u); check_true("tie: rank 2, errors 1", np.linalg.matrix_rank(M) == 2 and abs(np.linalg.norm(IJ - M, 2) - 1) < 1e-12 and abs(np.linalg.norm(IJ - M) - 1) < 1e-12)
# picture spectrum
check("sigma_1 of picture", sv[0], 14.4, 0.05); check("sigma_2 of picture", sv[1], 3.3, 0.05)
check("energy kept at rank 8", (sv[:8] ** 2).sum() / (sv ** 2).sum(), 0.996, 5e-4)
check_true("after the 14th, all below 0.04", np.all(sv[14:] < 0.04) and sv[13] > 0.04)
check_true("drop over first eight > 20", sv[0] / sv[7] > 20)
# pinv examples
check_true("pinv of column of ones", np.allclose(np.linalg.pinv(np.ones((3, 1))), np.ones((1, 3)) / 3))
check("mean fit", (np.linalg.pinv(np.ones((3, 1))) @ [1, 2, 6])[0], 3, 1e-12)
check("residual squared", np.linalg.norm(np.array([1, 2, 6]) - 3) ** 2, 14, 1e-12)
check_true("min norm solution of x1+x2=2", np.allclose(np.linalg.pinv(np.array([[1., 1]])) @ [2], [1, 1]))
# pca slopes
check("regression slope", 6 / 10, 0.6, 1e-12)
# conditioning example
C = np.array([[1, 1], [1, 1.0001]]); sc = np.linalg.svd(C, compute_uv=False)
check("kappa ~ 40002", sc[0] / sc[1], 40002, 1); check("sigma_2 ~ 5.0e-5", sc[1], 5.0e-5, 1e-7)
check_true("solutions (1,1) and (0,2)", np.allclose(np.linalg.solve(C, [2, 2.0001]), [1, 1]) and np.allclose(np.linalg.solve(C, [2, 2.0002]), [0, 2]))
check("relative data change", 1e-4 / np.linalg.norm([2, 2.0001]), 3.5e-5, 1e-6)
check("amplification ~ 28000", (np.linalg.norm([-1, 1]) / np.linalg.norm([1, 1])) / (1e-4 / np.linalg.norm([2, 2.0001])), 28000, 500)
check("kappa(A^T A)", np.linalg.cond(C.T @ C), 1.6e9, 1e7)
# Procrustes check
rng2 = np.random.default_rng(1); Ac = rng2.normal(size=(2, 6)); R = np.array([[0., -1], [1, 0]])
U, s, Vt = np.linalg.svd(R @ Ac @ Ac.T); check_true("Procrustes recovers the quarter turn", np.allclose(U @ Vt, R))
# workshop: shear
S = np.array([[1., 1], [0, 1]]); ss = np.linalg.svd(S, compute_uv=False); phi = (1 + sqrt(5)) / 2
check_true("shear singular values phi, 1/phi", np.allclose(ss, [phi, 1 / phi]))
SE = np.array([[5 + sqrt(5), 5 + 3 * sqrt(5)], [2 * sqrt(5), 5 + sqrt(5)]]) / 10
check("S+E singular", np.linalg.det(SE), 0, 1e-12); check("||E|| = 1/phi", np.linalg.norm(SE - S, 2), 1 / phi, 1e-12)
U, s, Vt = np.linalg.svd(S); check_true("S+E is the rank-one truncation", np.allclose(SE, s[0] * np.outer(U[:, 0], Vt[0])))
for t in (0.5, 1, 3, 100):
    St = np.array([[1, t], [0, 1.]]); check_true(f"shear t={t}: sigma_2 <= 1/t", np.linalg.svd(St, compute_uv=False)[1] <= 1 / t)
check("det 0.1 I_10", np.linalg.det(0.1 * np.eye(10)), 1e-10, 1e-22)
# try it
A2 = np.array([[2., 1], [1, 2]]); E = -0.5 * np.array([[1, -1], [-1, 1]])
check_true("A+E = 3/2 J, ||E|| = 1", np.allclose(A2 + E, 1.5 * np.ones((2, 2))) and abs(np.linalg.norm(E, 2) - 1) < 1e-12)
check("single entry a11 -> 1/2 singular", np.linalg.det(np.array([[0.5, 1], [1, 2]])), 0, 1e-12)
# rank-one exercise
x = np.array([1., 2, 2]); y = np.array([3., 4]); R1 = np.outer(x, y)
check("sigma_1 of xy^T", np.linalg.svd(R1, compute_uv=False)[0], 15, 1e-12)
check_true("pinv of xy^T", np.allclose(np.linalg.pinv(R1), np.array([[3, 6, 6], [4, 8, 8]]) / 225))
finish()
