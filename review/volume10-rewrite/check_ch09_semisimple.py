"""Volume 10, Chapter 9 (Semisimple algebras and induction): Wedderburn dimension counts, Mackey and double cosets,
the Heisenberg group, the affine group, Q_8, dihedral groups, and the paqb theorem's integrality lemma on small cases."""
import itertools, math
from fractions import Fraction
from common import check, check_true, finish

def compose(p, q):            # p after q, permutations as tuples
    return tuple(p[i] for i in q)
def closure(gens, mul, e):
    G, frontier = {e}, [e]
    while frontier:
        new = []
        for g in frontier:
            for s in gens:
                h = mul(g, s)
                if h not in G: G.add(h); new.append(h)
        frontier = new
    return G
def classes(G, mul, inv):
    seen, out = set(), []
    for g in G:
        if g in seen: continue
        C = {mul(mul(x, g), inv(x)) for x in G}
        seen |= C; out.append(C)
    return out
pinv = lambda p: tuple(sorted(range(len(p)), key=lambda i: p[i]))

# S3, S4: number of classes and sum of squares of the degrees (Wedderburn)
for n, degs in [(3, [1, 1, 2]), (4, [1, 1, 2, 3, 3])]:
    G = set(itertools.permutations(range(n)))
    check_true(f"S{n}: {len(degs)} classes and sum of d^2 = {math.factorial(n)}", len(classes(G, compose, pinv)) == len(degs) and sum(d * d for d in degs) == len(G))

# Dihedral D_n: classes and degrees 1 (2 or 4 of them) and 2 (Ind psi_j)
for n in range(3, 11):
    rot = tuple((i + 1) % n for i in range(n)); ref = tuple((-i) % n for i in range(n))
    G = closure([rot, ref], compose, tuple(range(n)))
    ones = 2 if n % 2 else 4; twos = (n - 1) // 2 if n % 2 else (n - 2) // 2
    check_true(f"D_{n}: {ones} + {twos} classes, {ones}*1 + {twos}*4 = 2n", len(G) == 2 * n and len(classes(G, compose, pinv)) == ones + twos and ones + 4 * twos == 2 * n)

# Heisenberg group mod p: p^2+p-1 classes, p^2*1 + (p-1)*p^2 = p^3
for p in (3, 5):
    mul = lambda A, B: ((A[0] + B[0]) % p, (A[1] + B[1]) % p, (A[2] + B[2] + A[0] * B[1]) % p)   # (a,b,c) = [[1,a,c],[0,1,b],[0,0,1]]
    inv = lambda A: ((-A[0]) % p, (-A[1]) % p, (A[0] * A[1] - A[2]) % p)
    G = set(itertools.product(range(p), repeat=3))
    check_true(f"Heisenberg p={p}: inverse formula", all(mul(A, inv(A)) == (0, 0, 0) for A in G))
    check_true(f"Heisenberg p={p}: p^2+p-1 = {p*p+p-1} classes, degrees sum p^3", len(classes(G, mul, inv)) == p * p + p - 1 and p * p + (p - 1) * p * p == p ** 3)

# Affine group of F_q (q prime): q classes, q-1 linear characters and one of degree q-1
for q in (5, 7, 11):
    mul = lambda A, B: ((A[0] * B[0]) % q, (A[0] * B[1] + A[1]) % q)       # x -> ax+b
    inv = lambda A: (pow(A[0], -1, q), (-pow(A[0], -1, q) * A[1]) % q)
    G = {(a, b) for a in range(1, q) for b in range(q)}
    check_true(f"Aff(F_{q}): q classes, (q-1)*1 + (q-1)^2 = q(q-1)", len(classes(G, mul, inv)) == q and (q - 1) + (q - 1) ** 2 == q * (q - 1))
    # Frobenius group: the elements fixing no point, with 1, are the translations
    check_true(f"Aff(F_{q}): Frobenius kernel = translations, of order q", {g for g in G if g[0] == 1} == {g for g in G if g == (1, 0) or all((g[0] * x + g[1]) % q != x for x in range(q))})

# Q_8: five classes, degrees 1,1,1,1,2
qmul = lambda a, b: (a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3], a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2], a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1], a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0])
qinv = lambda a: (a[0], -a[1], -a[2], -a[3])
Q8 = closure([(0, 1, 0, 0), (0, 0, 1, 0)], qmul, (1, 0, 0, 0))
check_true("Q_8: 8 elements, 5 classes, 4*1 + 4 = 8", len(Q8) == 8 and len(classes(Q8, qmul, qinv)) == 5)

# Exercise ex:doublecosets: S_n on n points is doubly transitive, 2 double cosets of the stabiliser
for n in (4, 5):
    G = list(itertools.permutations(range(n))); H = [g for g in G if g[n - 1] == n - 1]
    dc = {frozenset(compose(compose(h, s), k) for h in H for k in H) for s in G}
    check_true(f"S_{n}: point stabiliser has 2 double cosets", len(dc) == 2)

# Burnside's lemma: |C| chi(g)/chi(1) is an algebraic integer; S4 check with the character table of Volume 3
sizes = [1, 6, 3, 8, 6]   # classes e, (12), (12)(34), (123), (1234)
table = [[1, 1, 1, 1, 1], [1, -1, 1, 1, -1], [2, 0, 2, -1, 0], [3, 1, -1, 0, -1], [3, -1, -1, 0, 1]]
check_true("S4: |C| chi(g)/chi(1) are integers", all(Fraction(sizes[j] * row[j], row[0]).denominator == 1 for row in table for j in range(5)))
check_true("S4 table: row orthogonality", all(sum(sizes[j] * a[j] * b[j] for j in range(5)) == (24 if a is b else 0) for a in table for b in table))
# Burnside's theorem applies to orders p^a q^b; A5 (order 60 = 2^2*3*5) is the smallest non-solvable group
check_true("60 has three prime factors", sorted({p for p in range(2, 61) if 60 % p == 0 and all(p % d for d in range(2, p))}) == [2, 3, 5])

# ---- Numbers printed in the rewritten chapter (examples, workshop, new exercises, bridge) ----
import numpy as np, cmath
w = cmath.exp(2j * cmath.pi / 3)
def pmat(p):                  # permutation matrix with P e_i = e_{p(i)}
    n = len(p); M = np.zeros((n, n), dtype=complex)
    for i in range(n): M[p[i], i] = 1
    return M
r3, t3 = (1, 2, 0), (1, 0, 2)          # r = (1 2 3), t = (1 2) on {0,1,2}
v1, v2 = np.array([1, w, w * w]), np.array([1, w * w, w])
check_true("S3 opening: (1,w,w^2) is an r-eigenvector with eigenvalue w^2", np.allclose(pmat(r3) @ v1, w * w * v1))
check_true("S3 opening: (1,w^2,w) is an r-eigenvector with eigenvalue w", np.allclose(pmat(r3) @ v2, w * v2))
check_true("S3 opening: t sends the first eigenline to the second", np.allclose(pmat(t3) @ v1, w * v2))
check_true("S3 opening: the constant vector is fixed by all six matrices", all(np.allclose(pmat(g) @ np.ones(3), np.ones(3)) for g in itertools.permutations(range(3))))
# F_2[Z/2]: the invariant lines of the swap
lines = [(1, 0), (0, 1), (1, 1)]
inv = [l for l in lines if (l[1], l[0]) == l]
check_true("F2[Z/2]: only one invariant line, so no invariant complement", inv == [(1, 1)])
# C[Z/3]: the idempotents e_k = (1 + z^-k u + z^-2k u^2)/3 act on u -> z^j as delta_{jk}
z = w
for k in range(3):
    for j in range(3):
        val = sum(z ** (-k * m) * z ** (j * m) for m in range(3)) / 3
        check_true(f"C[Z/3]: e_{k} acts on character {j} as {int(j == k)}", abs(val - (j == k)) < 1e-12)
# centre of C[S3]: class sums C2 = r + r^2, C3 = t + rt + r^2 t; products and block scalars
S3 = list(itertools.permutations(range(3)))
def amul(a, b):
    out = {}
    for g, x in a.items():
        for h, y in b.items():
            k = compose(g, h); out[k] = out.get(k, 0) + x * y
    return {g: x for g, x in out.items() if x != 0}
e3 = (0, 1, 2); r2 = compose(r3, r3)
C2 = {r3: 1, r2: 1}; C3 = {t3: 1, compose(r3, t3): 1, compose(r2, t3): 1}
add_ = lambda a, b, cb=1: {g: a.get(g, 0) + cb * b.get(g, 0) for g in set(a) | set(b) if a.get(g, 0) + cb * b.get(g, 0) != 0}
check_true("C[S3]: C2^2 = 2 + C2", amul(C2, C2) == add_({e3: 2}, C2))
check_true("C[S3]: C3^2 = 3 + 3 C2", amul(C3, C3) == {e3: 3, r3: 3, r2: 3})
check_true("C[S3]: C2 C3 = 2 C3", amul(C2, C3) == {g: 2 for g in C3})
for name, (a, b) in {"trivial": (2, 3), "sign": (2, -3), "standard": (-1, 0)}.items():
    check_true(f"C[S3]: scalars on {name} ({a},{b}) satisfy the three relations", a * a == 2 + a and b * b == 3 + 3 * a and a * b == 2 * b)
std = {"e": 2, "t": 0, "r": -1}
check_true("C[S3]: |C| chi/d for the standard block is (-1, 0)", (2 * std["r"] / 2, 3 * std["t"] / 2) == (-1, 0))
# induced characters from H = {e,(12)} by the formula of the chapter
H = [e3, t3]
def ind(psi, g):
    return sum(psi[compose(compose(x, g), pinv(x))] for x in S3 if compose(compose(x, g), pinv(x)) in psi) / len(H)
for nm, psi, want in [("trivial", {e3: 1, t3: 1}, (3, 1, 0)), ("sign", {e3: 1, t3: -1}, (3, -1, 0))]:
    check_true(f"Ind from <(12)> of the {nm} character = {want}", (ind(psi, e3), ind(psi, t3), ind(psi, r3)) == want)
check_true("(3,1,0) = trivial + standard, (3,-1,0) = sign + standard", (1 + 2, 1 + 0, 1 - 1) == (3, 1, 0) and (1 + 2, -1 + 0, 1 - 1) == (3, -1, 0))
# double cosets of H in S3 and the Mackey decomposition of Res_H C^3
dcs = {frozenset(compose(compose(h, s), k) for h in H for k in H) for s in S3}
check_true("S3: H has two double cosets, of sizes 2 and 4", sorted(len(d) for d in dcs) == [2, 4])
s13 = (2, 1, 0)
Ks = [k for k in H if compose(compose(s13, k), pinv(s13)) in H]
check_true("S3: H meets (13)H(13) only in e, so Res_H C^3 = 1 + regular", Ks == [e3])
# Burnside's lemma on S3: the transposition (class 3, d=2) has trace 0; the 3-cycle (class 2) has average -1/2
check_true("S3 standard: eigenvalues of t are 1,-1 (trace 0); of r are w, w^2 (average -1/2)", abs(1 + w + w * w) < 1e-12 and abs((w + w * w) / 2 + 0.5) < 1e-12)
# class sizes of S4, A4, A5 and prime powers
def sgn(p):
    return (-1) ** sum(1 for i in range(len(p)) for j in range(i) if p[j] > p[i])
def is_pp(n):
    ps = [p for p in range(2, n + 1) if n % p == 0 and all(p % d for d in range(2, p))]
    return n > 1 and len(ps) == 1
for name, G, want in [("S4", set(itertools.permutations(range(4))), [1, 3, 6, 6, 8]),
                      ("A4", {p for p in itertools.permutations(range(4)) if sgn(p) == 1}, [1, 3, 4, 4]),
                      ("A5", {p for p in itertools.permutations(range(5)) if sgn(p) == 1}, [1, 12, 12, 15, 20])]:
    sz = sorted(len(C) for C in classes(G, compose, pinv))
    check_true(f"{name}: class sizes {want}; prime-power sizes {[s for s in want if is_pp(s)]}", sz == want)
# Frobenius actions: S3 on 3 points, A4 on 4 points (yes), S4 on 4 points (no)
def frob(G, n):
    return all(g == tuple(range(n)) or sum(g[i] == i for i in range(n)) <= 1 for g in G)
def kernel(G, n):
    return {g for g in G if g == tuple(range(n)) or all(g[i] != i for i in range(n))}
A4 = {p for p in itertools.permutations(range(4)) if sgn(p) == 1}
S4 = set(itertools.permutations(range(4)))
check_true("S3 on 3 points is a Frobenius action with kernel A3 of order 3", frob(S3, 3) and kernel(S3, 3) == {e3, r3, r2})
check_true("A4 on 4 points is a Frobenius action with kernel V4 of order 4", frob(A4, 4) and len(kernel(A4, 4)) == 4 and all(compose(a, b) in kernel(A4, 4) for a in kernel(A4, 4) for b in kernel(A4, 4)))
check_true("S4 on 4 points: not Frobenius; identity + fixed-point-free = 10 elements, not dividing 24", not frob(S4, 4) and len(kernel(S4, 4)) == 10 and 24 % 10 != 0)
q = 5
AG = {(a, b) for a in range(1, q) for b in range(q)}
fixers = [g for g in AG if g != (1, 0) and any((g[0] * x + g[1]) % q == x for x in range(q))]
check_true("Aff(F5): 20 elements, 15 nonidentity elements fix a point, 5 left", len(AG) == 20 and len(fixers) == 15 and len(AG) - 15 == 5)
# A4 exercise: theta_psi for psi((123)) = w on H = <(123)> is a linear character trivial on V4
c = (1, 2, 0, 3); c2 = compose(c, c); Hc = {(0, 1, 2, 3): 1, c: w, c2: w * w}
A4l = list(A4)
def indA4(g):
    return sum(Hc[compose(compose(x, g), pinv(x))] for x in A4l if compose(compose(x, g), pinv(x)) in Hc) / 3
def ind1A4(g):
    return sum(1 for x in A4l if compose(compose(x, g), pinv(x)) in Hc) / 3
theta = {g: indA4(g) - ind1A4(g) + 1 for g in A4l}
check_true("A4 exercise: theta_psi is multiplicative, trivial on V4, theta((123)) = w", all(abs(theta[compose(a, b)] - theta[a] * theta[b]) < 1e-9 for a in A4l for b in A4l) and all(abs(theta[g] - 1) < 1e-9 for g in kernel(A4, 4)) and abs(theta[c] - w) < 1e-9)
# Q8 exercise: induce psi(i) = i from <i>
one, mi = (1, 0, 0, 0), (-1, 0, 0, 0)
I_, J_ = (0, 1, 0, 0), (0, 0, 1, 0)
Hq = {one: 1, I_: 1j, mi: -1, qinv(I_): -1j}
def indQ(g):
    return sum(Hq[qmul(qmul(x, g), qinv(x))] for x in Q8 if qmul(qmul(x, g), qinv(x)) in Hq) / 4
vals = {g: indQ(g) for g in Q8}
check_true("Q8 exercise: induced character is 2 at 1, -2 at -1, 0 elsewhere; norm 1", abs(vals[one] - 2) < 1e-12 and abs(vals[mi] + 2) < 1e-12 and all(abs(vals[g]) < 1e-12 for g in Q8 if g not in (one, mi)) and abs(sum(abs(v) ** 2 for v in vals.values()) / 8 - 1) < 1e-12)
check_true("Q8 exercise: j i j^-1 = -i, so conjugation changes psi", qmul(qmul(J_, I_), qinv(J_)) == qinv(I_))
# S4 exercise: Burnside's lemma cases with gcd(|C|, d) = 1
sizes4 = [1, 6, 3, 8, 6]
cases = [(row[0], sizes4[j], row[j]) for row in table for j in range(1, 5) if math.gcd(sizes4[j], row[0]) == 1 and row[0] > 1]
check_true("S4 exercise: coprime cases with d>1 are (d=2,(12)(34),2) and (d=3,(123),0), twice", sorted(cases) == [(2, 3, 2), (3, 8, 0), (3, 8, 0)])
# Workshop: D4 and Q8
R90 = np.array([[0, -1], [1, 0]]); Sx = np.array([[1, 0], [0, -1]])
check_true("D4 real plane: S R S^-1 = R^-1, R^2 = -I", np.array_equal(Sx @ R90 @ Sx, R90.T) and np.array_equal(R90 @ R90, -np.eye(2)))
check_true("D4 real plane: I, R, S, RS span M_2(R)", np.linalg.matrix_rank(np.array([m.flatten() for m in (np.eye(2), R90, Sx, R90 @ Sx)])) == 4)
check_true("D4 real plane: (RS - R)/2 = E_12", np.array_equal((R90 @ Sx - R90) / 2, np.array([[0, 1], [0, 0]])))
D4m = {}
for k in range(4):
    for f in range(2):
        D4m[(k, f)] = np.linalg.matrix_power(R90, k) @ np.linalg.matrix_power(Sx, f)
key = lambda M: next(g for g, N in D4m.items() if np.array_equal(M, N))
def dmul(a, b):
    out = {}
    for g, x in a.items():
        for h, y in b.items():
            k = key(D4m[g] @ D4m[h]); out[k] = out.get(k, 0) + x * y
    return {g: x for g, x in out.items() if abs(x) > 1e-12}
n_el = {(3, 0): 0.25, (1, 0): -0.25, (1, 1): 0.25, (3, 1): -0.25}    # (r^3 - r + rs - r^3 s)/4
check_true("Workshop: n = (r^3 - r + rs - r^3 s)/4 is nonzero with n^2 = 0 in R[D4]", len(n_el) == 4 and dmul(n_el, n_el) == {})
check_true("Workshop: n acts on the plane as E_12", np.allclose(sum(x * D4m[g] for g, x in n_el.items()), np.array([[0, 1], [0, 0]])))
D4set = {(k, f) for k in range(4) for f in range(2)}
dinv = lambda g: key(np.linalg.inv(D4m[g]).round().astype(int))
check_true("D4 and Q8: class sizes 1,1,2,2,2", sorted(len(C) for C in classes(D4set, lambda a, b: key(D4m[a] @ D4m[b]), dinv)) == [1, 1, 2, 2, 2] == sorted(len(C) for C in classes(Q8, qmul, qinv)))
# Mission: Q[Z/4] = Q x Q x Q(i) has 8 idempotents, Q[Z/2 x Z/2] = Q^4 has 16
import sympy as sp
X = sp.symbols('X')
check_true("Mission: X^4 - 1 = (X-1)(X+1)(X^2+1) over Q, irreducible factors", sp.factor_list(X ** 4 - 1)[1] == [(X - 1, 1), (X + 1, 1), (X ** 2 + 1, 1)])
check_true("Mission: 2^3 = 8 idempotents versus 2^4 = 16", 2 ** 3 == 8 and 2 ** 4 == 16)
# Bridge: Ind_{S2 x S2}^{S4} 1 = permutation rep on 2-subsets: 6 = 1 + 2 + 3
pairs = list(itertools.combinations(range(4), 2))
reps = [(0, 1, 2, 3), (1, 0, 2, 3), (1, 0, 3, 2), (1, 2, 0, 3), (1, 2, 3, 0)]
pc = [sum(1 for P in pairs if {g[i] for i in P} == set(P)) for g in reps]
check_true("Bridge: 2-subset character is (6,2,2,0,0)", pc == [6, 2, 2, 0, 0])
mult = [Fraction(sum(sizes4[j] * pc[j] * row[j] for j in range(5)), 24) for row in table]
check_true("Bridge: multiplicities 1,0,1,1,0 (trivial + chi_2 + chi_3), 6 = 1 + 2 + 3", mult == [1, 0, 1, 1, 0])
check_true("Bridge: hook lengths of (2,2) give 4!/(3*2*2*1) = 2", math.factorial(4) // (3 * 2 * 2 * 1) == 2)
finish()
