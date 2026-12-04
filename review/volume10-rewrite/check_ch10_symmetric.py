"""Volume 10, Chapter 10 (The symmetric group): hook length formula against brute-force tableaux counts, Robinson--Schensted
(bijection, sum of squares, Schensted's theorem), the transposition character, Catalan and two-row counts, Frobenius' formula,
the small tables for n=4,5, and the Logan--Shepp--Vershik--Kerov curve."""
import itertools, math, bisect
from common import check, check_true, finish

def partitions(n, m=None):
    m = n if m is None else m
    if n == 0: yield (); return
    for k in range(min(n, m), 0, -1):
        for p in partitions(n - k, k): yield (k,) + p
def conj(l): return tuple(sum(1 for r in l if r > j) for j in range(l[0])) if l else ()
def hooks(l):
    lc = conj(l); return [l[i] - j - 1 + lc[j] - i for i in range(len(l)) for j in range(l[i])]
def f_hook(l): return math.factorial(sum(l)) // math.prod(hooks(l))
def f_count(l):   # number of standard tableaux = paths in Young's lattice
    l = list(l)
    if sum(l) == 0: return 1
    tot = 0
    for i in range(len(l)):
        if l[i] > (l[i + 1] if i + 1 < len(l) else 0):
            m = l[:]; m[i] -= 1
            tot += f_count(tuple(x for x in m if x))
    return tot
check_true("hook length formula = number of standard tableaux, all lambda |-n, n<=9", all(f_hook(l) == f_count(l) for n in range(1, 10) for l in partitions(n)))

def rsk(w):
    P, Q = [], []
    for k, x in enumerate(w, 1):
        r = 0
        while True:
            if r == len(P): P.append([x]); Q.append([k]); break
            i = bisect.bisect(P[r], x)
            if i == len(P[r]): P[r].append(x); Q[r].append(k); break
            P[r][i], x = x, P[r][i]; r += 1
    return tuple(map(tuple, P)), tuple(map(tuple, Q))
def lis(w):
    t = []
    for x in w:
        i = bisect.bisect(t, x)
        if i == len(t): t.append(x)
        else: t[i] = x
    return len(t)
for n in range(1, 8):
    perms = list(itertools.permutations(range(1, n + 1)))
    images = [rsk(w) for w in perms]
    check_true(f"n={n}: RS is injective, shapes agree, sum (f^lambda)^2 = n!", len(set(images)) == len(perms) and all(tuple(map(len, P)) == tuple(map(len, Q)) for P, Q in images) and sum(f_hook(l) ** 2 for l in partitions(n)) == math.factorial(n))
    check_true(f"n={n}: Schensted, longest increasing subsequence = first row", all(lis(w) == len(rsk(w)[0][0]) for w in perms))

# transposition character: content sum formula, checked against the character table of S4 (Volume 3), and n=5 with Murnaghan-Nakayama by brute force
def ratio(l):
    from fractions import Fraction
    return Fraction(sum(j - i for i in range(len(l)) for j in range(l[i])), math.comb(sum(l), 2))
def chi_tau(l): return ratio(l) * f_hook(l)
s4 = {(4,): 1, (3, 1): 1, (2, 2): 0, (2, 1, 1): -1, (1, 1, 1, 1): -1}
check_true("S4: chi(tau) = 1,1,0,-1,-1 from contents", all(chi_tau(l) == v for l, v in s4.items()))
check_true("S4 dims 1,3,2,3,1", [f_hook(l) for l in partitions(4)] == [1, 3, 2, 3, 1])
check_true("S5 dims 1,4,5,6,5,4,1, squares add to 120", [f_hook(l) for l in partitions(5)] == [1, 4, 5, 6, 5, 4, 1] and sum(f_hook(l) ** 2 for l in partitions(5)) == 120)
check_true("hooks of (3,2) are 4,3,1,2,1 and of (3,1,1) are 5,2,1,2,1", hooks((3, 2)) == [4, 3, 1, 2, 1] and hooks((3, 1, 1)) == [5, 2, 1, 2, 1])
# Brute-force transposition character: chi^lambda(tau) via the Frobenius formula for characters (power sums -> Schur), using sympy
import sympy as sp
def schur_coeff_check(n):
    xs = sp.symbols(f"x1:{n+1}")
    def schur(l):
        l = list(l) + [0] * (n - len(l))
        num = sp.Matrix(n, n, lambda i, j: xs[i] ** (l[j] + n - 1 - j)).det()
        den = sp.Matrix(n, n, lambda i, j: xs[i] ** (n - 1 - j)).det()
        return sp.Poly(sp.cancel(num / den), *xs)
    p1, p2 = sum(xs), sum(x ** 2 for x in xs)
    prod = sp.Poly(sp.expand(p2 * p1 ** (n - 2)), *xs)
    # chi^lambda(tau) = coefficient of s_lambda in p2 p1^{n-2}; read it on the leading monomial x^{lambda} after subtracting
    rem, ok = prod, True
    for l in partitions(n):          # partitions come in decreasing lexicographic (dominance-compatible) order
        mono = tuple(list(l) + [0] * (n - len(l)))
        c = rem.as_dict().get(mono, 0)
        ok &= (c == chi_tau(l))
        rem = rem - schur(l) * c
    return ok and rem.is_zero
check_true("chi^lambda(tau) = coefficient of s_lambda in p_2 p_1^(n-2), n=4,5", schur_coeff_check(4) and schur_coeff_check(5))
check_true("conjugation negates contents and keeps f", all(ratio(conj(l)) == -ratio(l) and f_hook(conj(l)) == f_hook(l) for n in range(2, 10) for l in partitions(n)))

check_true("ex:catalan: f^(n,n) = Catalan", all(f_hook((n, n)) == math.comb(2 * n, n) // (n + 1) for n in range(1, 12)))
check_true("ex:standardrep: f^(n-j,j) = C(n,j) - C(n,j-1)", all(f_hook((n - j, j) if j else (n,)) == math.comb(n, j) - (math.comb(n, j - 1) if j else 0) for n in range(2, 14) for j in range(0, n // 2 + 1)))
def frob(l):
    k = len(l); L = [l[i] + k - 1 - i for i in range(k)]
    return math.factorial(sum(l)) * math.prod(L[i] - L[j] for i in range(k) for j in range(i + 1, k)) // math.prod(math.factorial(x) for x in L)
check_true("ex:frobeniusdim: Frobenius' formula = hook formula", all(frob(l) == f_hook(l) for n in range(1, 13) for l in partitions(n)))
# Erdos-Szekeres bound is sharp: some sequence of rs numbers has no increasing r+1 and no decreasing s+1
r, s = 3, 4
w = [s * (r - 1 - i) + j for i in range(r) for j in range(s)]   # r increasing blocks of length s, in decreasing order
check_true("Erdos-Szekeres: rs numbers can avoid both", lis(w) == s and lis([-x for x in w]) == r)
# the limit shape: Omega(u) = (2/pi)(u arcsin(u/2) + sqrt(4-u^2)) meets |u| at u = +-2, and Omega(0) = 4/pi
Om = lambda u: 2 / math.pi * (u * math.asin(u / 2) + math.sqrt(max(0, 4 - u * u)))
check("Omega(2) = 2", Om(2), 2, 1e-12); check("Omega(0) = 4/pi", Om(0), 4 / math.pi, 1e-12)
# ---- numbers added in the rewrite (opening, examples, workshop, new exercises) ----
from fractions import Fraction as Fr
def content(l): return sum(j - i for i in range(len(l)) for j in range(l[i]))
check_true("opening: f for partitions of 4 is 1,3,2,3,1; squares sum 24; S3 gives 1,2,1", [f_hook(l) for l in partitions(4)] == [1, 3, 2, 3, 1] and [f_hook(l) for l in partitions(3)] == [1, 2, 1])
check_true("dim M^(2,1)=3, dim M^(2,2)=6", math.factorial(3)//2 == 3 and math.factorial(4)//4 == 6)
def dom(a, b):
    sa = sb = 0
    for i in range(max(len(a), len(b))):
        sa += a[i] if i < len(a) else 0; sb += b[i] if i < len(b) else 0
        if sa < sb: return False
    return True
P6 = list(partitions(6))
incomp = {frozenset((a, b)) for a in P6 for b in P6 if a != b and not dom(a, b) and not dom(b, a)}
check_true("fig:dominance: exactly two incomparable pairs for n=6", incomp == {frozenset(((4, 1, 1), (3, 3))), frozenset(((3, 1, 1, 1), (2, 2, 2)))})
check_true("dominance on partitions of 4 is a chain", all(dom(a, b) or dom(b, a) for a in partitions(4) for b in partitions(4)))
# example: kappa_T u for T=12/3, u=(5,2,-1): u - (13)u = (6,0,-6) = -6 (e3 - e1)
u = (5, 2, -1); v = tuple(a - b for a, b in zip(u, (u[2], u[1], u[0])))
check_true("example one vector: kappa_T u = -6 e_T", v == (6, 0, -6))
# polytabloids of shape (2,2), tabloids named by top pair
def sgnp(p): return (-1) ** sum(1 for i in range(len(p)) for j in range(i + 1, len(p)) if p[i] > p[j])
def poly(T):
    cols = [[r[j] for r in T if j < len(r)] for j in range(len(T[0]))]
    out = {}
    for perms in itertools.product(*[list(itertools.permutations(c)) for c in cols]):
        m = {}; sg = 1
        for c, pc in zip(cols, perms):
            m.update(zip(c, pc)); sg *= sgnp([c.index(x) for x in pc])
        key = frozenset(m[x] for x in T[0]); out[key] = out.get(key, 0) + sg
    return {k: v for k, v in out.items() if v}
def comb(*terms):
    out = {}
    for c, d in terms:
        for k, v in d.items(): out[k] = out.get(k, 0) + c * v
    return {k: v for k, v in out.items() if v}
A, B = poly([[1, 2], [3, 4]]), poly([[1, 3], [2, 4]])
check_true("(2,2): e_{14/23} = -e_{13/24}", poly([[1, 4], [2, 3]]) == comb((-1, B)))
check_true("ex polytabloids22: e_{34/12}=e_{12/34}, e_{21/34}=e_{12/34}-e_{13/24}, e_{23/14}=-e_{13/24}", poly([[3, 4], [1, 2]]) == A and poly([[2, 1], [3, 4]]) == comb((1, A), (-1, B)) and poly([[2, 3], [1, 4]]) == comb((-1, B)))
# RS on S3 table and 31452 stages
check_true("RS on S3: 231 -> (13/2, 12/3), 312 -> (12/3, 13/2)", rsk((2, 3, 1)) == (((1, 3), (2,)), ((1, 2), (3,))) and rsk((3, 1, 2)) == (((1, 2), (3,)), ((1, 3), (2,))))
check_true("RS of 31452 is (125/34, 134/25), LIS 3", rsk((3, 1, 4, 5, 2)) == (((1, 2, 5), (3, 4)), ((1, 3, 4), (2, 5))) and lis((3, 1, 4, 5, 2)) == 3)
check_true("hooks (3,2): product 24, f=5; f^(4,1,1)=10; (4,2,1): content 3, f=35", math.prod(hooks((3, 2))) == 24 and f_hook((3, 2)) == 5 and f_hook((4, 1, 1)) == 10 and content((4, 2, 1)) == 3 and content((3, 2, 1, 1)) == -3 and f_hook((4, 2, 1)) == 35)
# class sum on the standard rep of S4 acts by 2 = content sum of (3,1)
import numpy as np
X = np.zeros((4, 4))
for a, b in itertools.combinations(range(4), 2):
    M = np.eye(4); M[[a, b]] = M[[b, a]]; X += M
vv = np.array([1, -1, 0, 0.])
check_true("example class sum: X(e1-e2) = 2(e1-e2), content of (3,1) = 2", np.allclose(X @ vv, 2 * vv) and content((3, 1)) == 2)
check_true("(n-1,1): content sum = n(n-3)/2", all(2 * content((n - 1, 1)) == n * (n - 3) for n in range(2, 20)))
# think: smallest non-self-conjugate shape with content sum 0 has 15 cells, e.g. (6,3,2,2,2)
first = next(n for n in range(2, 30) if any(content(l) == 0 and conj(l) != l for l in partitions(n)))
check_true("first non-self-conjugate zero-content shape at n=15; (6,3,2,2,2) qualifies", first == 15 and content((6, 3, 2, 2, 2)) == 0 and conj((6, 3, 2, 2, 2)) == (5, 5, 2, 1, 1, 1))
# four-card shuffle scalars and multiplicities
sc = [Fr(1, 4) + Fr(3, 4) * Fr(content(l), 6) for l in partitions(4)]
check_true("four-card shuffle: scalars 1,1/2,1/4,0,-1/2, blocks 1,9,4,9,1", sc == [1, Fr(1, 2), Fr(1, 4), 0, Fr(-1, 2)] and [f_hook(l) ** 2 for l in partitions(4)] == [1, 9, 4, 9, 1])
# workshop: random fillings of (2,2); cells a b / c d
cnt = {"std": 0, "B": 0, "C": 0, "BC": 0, "AB": 0, "ABC": 0}
for a, b, c, d in itertools.permutations(range(4)):
    Aev = a < b and a < c; Bev = b < d; Cev = c < d
    cnt["std"] += Aev and Bev and Cev; cnt["B"] += Bev; cnt["C"] += Cev; cnt["BC"] += Bev and Cev; cnt["AB"] += Aev and Bev; cnt["ABC"] += Aev and Bev and Cev
check_true("workshop (2,2): P(B)=P(C)=1/2, P(BC)=1/3, P(AB)=1/8, P(ABC)=1/12", cnt["B"] == 12 and cnt["C"] == 12 and cnt["BC"] == 8 and cnt["AB"] == 3 and cnt["ABC"] == 2 == cnt["std"])
check_true("workshop: P(standard) = prod 1/h for (2,1),(2,2),(3,2)", all(Fr(f_hook(l), math.factorial(sum(l))) == Fr(1, math.prod(hooks(l))) for l in [(2, 1), (2, 2), (3, 2)]))
check_true("workshop: f of hook shape (n-j,1^j) = C(n-1,j)", all(f_hook((n - j,) + (1,) * j) == math.comb(n - 1, j) for n in range(1, 12) for j in range(n)))
# ex orthogonality5
chi5 = [Fr(f_hook(l) * content(l), 10) for l in partitions(5)]
check_true("ex orthogonality5: chi(tau) = 1,2,1,0,-1,-2,-1; sum f chi = 0; sum chi^2 = 12", chi5 == [1, 2, 1, 0, -1, -2, -1] and sum(f_hook(l) * x for l, x in zip(partitions(5), chi5)) == 0 and sum(x * x for x in chi5) == 12 and [math.prod(hooks(l)) for l in partitions(5)] == [120, 30, 24, 20, 24, 30, 120])
# ex threecards: brute force against the formula
perms3 = list(itertools.permutations(range(3))); idx = {p: i for i, p in enumerate(perms3)}
mu = [Fr(0)] * 6
for a in range(3):
    for b in range(3):
        p = list(range(3)); p[a], p[b] = p[b], p[a]; mu[idx[tuple(p)]] += Fr(1, 9)
dist = mu[:]; ok3 = True
for t in range(1, 8):
    ok3 &= dist[idx[(0, 1, 2)]] == Fr(1, 6) * (1 + Fr(4, 3 ** t) + Fr(1, (-3) ** t))
    new = [Fr(0)] * 6
    for p in perms3:
        for q in perms3: new[idx[tuple(p[q[i]] for i in range(3))]] += dist[idx[p]] * mu[idx[q]]
    dist = new
check_true("ex threecards: p_t formula for t=1..7, p_1=1/3, p_2=7/27", ok3 and Fr(1, 6) * (1 + Fr(4, 3) - Fr(1, 3)) == Fr(1, 3) and Fr(1, 6) * (1 + Fr(4, 9) + Fr(1, 9)) == Fr(7, 27))
# bridge: U(2), a=3: permutations of 3 with LIS <= 2
check_true("bridge: 5 permutations of three letters have LIS <= 2", sum(1 for w in itertools.permutations((1, 2, 3)) if lis(w) <= 2) == 5)
finish()
