#!/usr/bin/env python3
"""Volume 8, Chapter 12: the 251 minors, Chebotarev's lemma for p = 5 and 7, Tao's theorem and its converse for p = 5,
a composite counterexample, Gauss sum multiplicativity and quadratic reciprocity, sums of two squares mod p, the circle
over F_p, the MacWilliams identity for the Hamming code, the majority function and the BLR test, cap sets in small
dimension, Meshulam's final inequality, and the Ellenberg-Gijswijt constant."""
from itertools import combinations, product
from math import comb, log, log2
import numpy as np
from sympy import legendre_symbol as leg, primerange
from scipy.optimize import minimize_scalar
from common import check, check_true, finish
check("number of square minors of a 5x5 matrix", sum(comb(5, n)**2 for n in range(1, 6)), 251, 0)
for p in (5, 7):
    F = np.exp(2j*np.pi*np.outer(range(p), range(p))/p); mn = 1e9
    for n in range(1, p + 1):
        for R in combinations(range(p), n):
            for C in combinations(range(p), n):
                mn = min(mn, abs(np.linalg.det(F[np.ix_(R, C)])))
    check_true(f"Chebotarev: every minor of the {p}x{p} Fourier matrix is non-zero (min |det| = {mn:.3g})", mn > 1e-6)
# Tao converse for p = 5: for every A, B with |A|+|B| = 6 there is f with these supports
p = 5; F = np.exp(-2j*np.pi*np.outer(range(p), range(p))/p)/p; ok = True
for a in range(1, p + 1):
    for A in combinations(range(p), a):
        for B in combinations(range(p), p + 1 - a):
            M = F[np.ix_([b for b in range(p) if b not in B], list(A))]
            ns = np.linalg.svd(M)[2].conj().T[:, -1] if M.shape[0] else np.ones(len(A))
            f = np.zeros(p, complex); f[list(A)] = ns; fh = F @ f
            ok &= set(np.nonzero(abs(f) > 1e-9)[0]) == set(A) and set(np.nonzero(abs(fh) > 1e-9)[0]) == set(B)
check_true("Tao's converse for p = 5: every pair of supports with |A|+|B| = 6 occurs", ok)
# composite: subgroup indicator in Z/12 with u = 3, v = 4
n = 12; f = np.array([1.0 if k % 3 == 0 else 0 for k in range(n)]); fh = np.fft.fft(f)/n
check("Z/12: |supp f| + |supp f^| for f = 1_{3Z/12Z}", (abs(f) > 1e-9).sum() + (abs(fh) > 1e-9).sum(), 3 + 4, 0)
check("Z/12: Donoho-Stark equality |supp f| |supp f^| = 12", (abs(f) > 1e-9).sum()*(abs(fh) > 1e-9).sum(), 12, 0)
e = lambda t: np.exp(2j*np.pi*t)
G = lambda a, n: sum(e(a*x*x/n) for x in range(n))
eps = lambda n: 1 if n % 4 == 1 else 1j
for n in (3, 5, 7, 11, 15, 21, 35): check(f"G(1;{n}) = eps_n sqrt(n)", abs(G(1, n) - eps(n)*n**0.5), 0, 1e-9)
for p in (3, 5, 7, 11, 13):
    check_true(f"G(a;{p}) = (a/p) G(1;{p}) for all a", all(abs(G(a, p) - leg(a, p)*G(1, p)) < 1e-9 for a in range(1, p)))
for m, nn in ((3, 5), (5, 7), (3, 11), (7, 9)):
    for a in (1, 2): check(f"G({a};{m*nn}) = G({a*nn};{m}) G({a*m};{nn})", abs(G(a, m*nn) - G(a*nn, m)*G(a*m, nn)), 0, 1e-8)
ps = list(primerange(3, 60))
check_true("quadratic reciprocity for odd primes below 60", all(leg(p, q)*leg(q, p) == (-1)**((p - 1)//2*(q - 1)//2) for p in ps for q in ps if p != q))
# sums of two squares
for p in primerange(3, 40):
    Q = {x*x % p for x in range(1, p)}
    for a in range(1, p):
        N = sum(1 for x in Q for y in Q if (x + y) % p == a)
        if N != (p - 2 - leg(-1, p))/4 - leg(a, p)/2: check_true(f"N({a}) mod {p}", False)
    check_true(f"p = {p}: every a != 0 is a sum of two non-zero squares iff p >= 7", all(any((x + y) % p == a for x in Q for y in Q) for a in range(1, p)) == (p >= 7))
    check(f"#(x^2+y^2=1) mod {p}", sum(1 for x in range(p) for y in range(p) if (x*x + y*y) % p == 1), p - leg(-1, p), 0)
# MacWilliams for the Hamming [7,4] code
H = np.array([[1,0,1,0,1,0,1],[0,1,1,0,0,1,1],[0,0,0,1,1,1,1]])
C = [v for v in product((0, 1), repeat=7) if not (H @ v % 2).any()]
D = {tuple(np.array(c) @ H % 2) for c in product((0, 1), repeat=3)}
check_true("Hamming code weights 1,7,7,1", sorted(sum(c) for c in C) == [0] + [3]*7 + [4]*7 + [7])
dual = [v for v in product((0, 1), repeat=7) if all(np.dot(v, c) % 2 == 0 for c in C)]
check_true("dual of Hamming: one word of weight 0, seven of weight 4", sorted(sum(v) for v in dual) == [0] + [4]*7)
import sympy as sp
X, Y = sp.symbols("X Y")
W = lambda code, X, Y: sum(X**(7 - sum(c))*Y**sum(c) for c in code)
check_true("MacWilliams identity for the Hamming code", sp.expand(W(dual, X, Y) - W(C, X + Y, X - Y)/len(C)) == 0)
# majority
pts = list(product((1, -1), repeat=3)); Maj = {x: 1 if sum(x) > 0 else -1 for x in pts}
check_true("Maj = (x1+x2+x3)/2 - x1x2x3/2", all(Maj[x] == (x[0] + x[1] + x[2])/2 - x[0]*x[1]*x[2]/2 for x in pts))
acc = np.mean([Maj[x]*Maj[y] == Maj[tuple(a*b for a, b in zip(x, y))] for x in pts for y in pts])
check("BLR acceptance probability of majority", acc, 5/8, 1e-12)
check("distance from majority to x1", np.mean([Maj[x] != x[0] for x in pts]), 1/4, 1e-12)
# cap sets: largest caps in F_3^2 and F_3^3 are 4 and 9
def maxcap(n):
    V = list(product(range(3), repeat=n)); idx = {v: i for i, v in enumerate(V)}
    third = lambda a, b: idx[tuple((-x - y) % 3 for x, y in zip(V[a], V[b]))]
    best = 0
    def grow(S, start):
        nonlocal best; best = max(best, len(S))
        for c in range(start, len(V)):
            if all(third(a, c) not in S for a in S): grow(S | {c}, c + 1)
    grow(frozenset({0}), 1); return best
check("largest cap in F_3^2", maxcap(2), 4, 0)
check("largest cap in F_3^3", maxcap(3), 9, 0)
check_true("x+y+z = 0 in F_3 iff all equal or all different", all(((x + y + z) % 3 == 0) == (len({x, y, z}) in (1, 3)) for x, y, z in product(range(3), repeat=3)))
# Meshulam: for n > 32 and alpha just above 32/n the right side is < n
check_true("Meshulam: 8/a + log2(1/a) + 1 + log3(2/a^2) < n at a = 32/n, n = 33..10^5", all(8/a + log2(1/a) + 1 + log(2/a**2, 3) < n for n in range(33, 100001) for a in [32/n]))
check_true("2 log2 n <= n/2 for n >= 16", all(2*log2(n) <= n/2 for n in range(16, 10**5)))
# Ellenberg-Gijswijt
g = lambda t: (1 + t + t*t)/t**(2/3)
check("(1+0.6+0.36)/0.6^(2/3)", g(0.6), 2.7552, 1e-4)
r = minimize_scalar(g, bounds=(0.3, 1), method="bounded")
check("optimal t", r.x, 0.5931, 1e-3); check("optimal value", r.fun, 2.7551, 1e-4)
check_true("M_d <= (1+t+t^2)^n / t^d for n = 6, d = 4, t = 0.6", sum(1 for e_ in product(range(3), repeat=6) if sum(e_) <= 4) <= g(0.6)**6*0.6**(2*6/3 - 4))
# ---- numbers added in the rewrite (opening, worked examples, workshop, new exercises)
from math import ceil, sqrt, cos, pi
ft = lambda f: np.array([sum(f[x]*e(-b*x/len(f)) for x in range(len(f)))/len(f) for b in range(len(f))])
f8 = np.zeros(8); f8[[0, 4]] = 1
check_true("1_{0,4} on Z/8: coefficients 1/4 at even b, 0 at odd b", np.allclose(ft(f8), [(1 + (-1)**b)/8 for b in range(8)]))
f7 = np.zeros(7); f7[[0, 1]] = 1
check_true("1_{0,1} on Z/7: no coefficient vanishes", (abs(ft(f7)) > 1e-9).all())
check_true("any two-point signal on Z/7 has at least six nonzero frequencies",
           all((abs(ft(np.array([c if x == 0 else (d if x == a else 0) for x in range(7)]))) > 1e-9).sum() >= 6
               for a in range(1, 7) for c in (1, 2, 1j) for d in (1, -1, 3, -1j, np.exp(1j))))
F4 = ft(np.array([1, 1, 0, 0.]))
check_true("Z/4 example: transform of 1_{0,1} is (1/2,(1-i)/4,0,(1+i)/4)", np.allclose(F4, [0.5, (1 - 1j)/4, 0, (1 + 1j)/4]))
check("Z/4 example: Parseval", sum(abs(F4)**2), 0.5, 1e-12)
fx = np.arange(12.); Fx = ft(fx)
check("Z/12 Poisson example: 12 Re f^(4)", 12*Fx[4].real, -6, 1e-9)
check("Z/12 Poisson example: f^(0)+f^(4)+f^(8) = average over <3>", (Fx[0] + Fx[4] + Fx[8]).real, 4.5, 1e-9)
check("Z/12 Poisson example: 18 + 22 w^2 + 26 w = 12 f^(4)", abs(18 + 22*e(2/3) + 26*e(1/3) - 12*Fx[4]), 0, 1e-9)
check_true("butterfly example: transform of (1,2,3,4) on Z/4", np.allclose(ft(np.array([1, 2, 3, 4.])), [2.5, (-1 + 1j)/2, -0.5, (-1 - 1j)/2]))
check("direct cost at |G| = 1024", 1024**2, 1048576, 0); check("FFT bound 4k2^k at k = 10", 4*10*2**10, 40960, 0)
def singular2(n):
    c = 0
    for A in combinations(range(n), 2):
        for B in combinations(range(n), 2):
            Z = np.exp(2j*np.pi*np.outer(A, B)/n)
            c += abs(np.linalg.det(Z)) < 1e-9
    return c
check("singular 2x2 minors of the Z/6 Fourier matrix", singular2(6), 36, 0)
check("singular 2x2 minors of the Z/5 Fourier matrix", singular2(5), 0, 0)
check("singular 2x2 minors of the Z/4 Fourier matrix (criterion n | d1 d2)", singular2(4),
      sum(1 for A in combinations(range(4), 2) for B in combinations(range(4), 2) if (A[0] - A[1])*(B[0] - B[1]) % 4 == 0), 0)
check("G(1;3) = i sqrt 3", abs(G(1, 3) - 1j*3**0.5), 0, 1e-9); check("G(2;3) = -i sqrt 3", abs(G(2, 3) + 1j*3**0.5), 0, 1e-9)
check("G(1;5) = sqrt 5", abs(G(1, 5) - 5**0.5), 0, 1e-9); check("G(3;5) = -sqrt 5", abs(G(3, 5) + 5**0.5), 0, 1e-9)
check("G(1;15) = i sqrt 15", abs(G(1, 15) - 1j*15**0.5), 0, 1e-9); check("cos(2pi/5) = (sqrt5-1)/4", cos(2*pi/5), (5**0.5 - 1)/4, 1e-12)
w = e(1/3); h = [sum(e(-b*x/3) for x in (0, 1))/3 for b in range(3)]
check_true("cap count example: coefficients 2/3, -w/3, -w^2/3", np.allclose(h, [2/3, -w/3, -w**2/3]))
check("cap count example: T({0,1}) by Fourier", (9*sum(np.array(h)**3)).real, 2, 1e-9)
check("cap count example: trivial character alone gives 8/3", 9*(2/3)**3, 8/3, 1e-12)
check_true("2 ceil(sqrt p) < p + 1 for every prime 7 <= p < 10^5", all(2*ceil(sqrt(p)) < p + 1 for p in primerange(7, 10**5)))
pts2 = list(product((0, 1), repeat=2)); AND = {x: (-1)**(x[0]*x[1]) for x in pts2}
coef = {S: np.mean([AND[x]*(-1)**sum(x[i] for i in S) for x in pts2]) for S in ((), (0,), (1,), (0, 1))}
check_true("AND example: coefficients 1/2,1/2,1/2,-1/2", [coef[S] for S in ((), (0,), (1,), (0, 1))] == [0.5, 0.5, 0.5, -0.5])
check("AND example: BLR acceptance", np.mean([AND[x]*AND[y] == AND[tuple((a + b) % 2 for a, b in zip(x, y))] for x in pts2 for y in pts2]), 5/8, 1e-12)
for m in (1, 2, 3):
    n_ = 2*m; P = list(product((0, 1), repeat=n_)); Fb = {x: (-1)**sum(x[2*j]*x[2*j + 1] for j in range(m)) for x in P}
    co = [np.mean([Fb[x]*(-1)**sum(a*b for a, b in zip(x, S)) for x in P]) for S in P]
    check_true(f"bent m = {m}: every |coefficient| is 2^-m", np.allclose(np.abs(co), 2.0**-m))
    acc = np.mean([Fb[x]*Fb[y] == Fb[tuple((a + b) % 2 for a, b in zip(x, y))] for x in P for y in P])
    check(f"bent m = {m}: acceptance 1/2 + 4^-m/2", acc, 0.5 + 0.5*4.0**-m, 1e-12)
    check(f"bent m = {m}: nearest-character distance (1 - 2^-m)/2", min(np.mean([Fb[x] != (-1)**sum(a*b for a, b in zip(x, S)) for x in P]) for S in P), (1 - 2.0**-m)/2, 1e-12)
for p, want in ((3, 4), (5, 4), (7, 8), (11, 12), (13, 12), (17, 16)):
    check(f"workshop table: points on x^2+y^2=1 mod {p}", sum(1 for x in range(p) for y in range(p) if (x*x + y*y) % p == 1), want, 0)
for p in primerange(3, 40):
    eps_ = leg(-1, p)
    check_true(f"x^2-y^2=1 has p-1 points mod {p}", sum(1 for x in range(p) for y in range(p) if (x*x - y*y) % p == 1) == p - 1)
    check_true(f"x^2+y^2=a has p-(-1/p) points for a != 0, mod {p}", all(sum(1 for x in range(p) for y in range(p) if (x*x + y*y - a) % p == 0) == p - eps_ for a in range(1, p)))
    check_true(f"x^2+y^2=0 has p+(p-1)(-1/p) points mod {p}", sum(1 for x in range(p) for y in range(p) if (x*x + y*y) % p == 0) == p + (p - 1)*eps_)
    S_ = sum(leg(u*(1 - u) % p, p) for u in range(p))
    check_true(f"workshop: sum (u(1-u)/p) = -(-1/p) mod {p}", S_ == -eps_)
# round 2 additions
for p in primerange(3, 30):
    Qs = {(x*x) % p for x in range(1, p)}
    check_true(f"qrsums: N(a) formula mod {p}", all(sum(1 for u in Qs for v in Qs if (u + v) % p == a) == (p - 2 - leg(-1, p))/4 - leg(a, p)/2 for a in range(1, p)))
check("capset: cross-multiplied difference", 327082769*5625 - 117649*15625000, 1574950625, 0)
for n_ in (1, 2, 3, 4):
    N_ = 2**n_; P_ = list(product((0, 1), repeat=n_)); Fz = {x: (-1 if not any(x) else 1) for x in P_}
    rej = sum(1 for x in P_ for y in P_ if Fz[x]*Fz[y]*Fz[tuple((a + b) % 2 for a, b in zip(x, y))] == -1)
    check(f"point flip on F_2^{n_}: rejected pairs 3N-2", rej, 3*N_ - 2, 0)
check_true("Meshulam step: 1/a - 1/(a + a^2/4) = 1/(4 + a)", all(abs(1/a - 1/(a + a*a/4) - 1/(4 + a)) < 1e-12 for a in np.linspace(0.01, 1, 50)))
check("Meshulam finish: 2 log2 16 = 16/2", 2*log2(16), 8, 1e-12)
finish()
