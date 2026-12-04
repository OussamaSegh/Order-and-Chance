"""Volume 10, Chapter 11 (Compact groups): Weyl's dimension formula against the hook-content formula, the exercise dimensions,
Theorem 11.9 (moments of tr U = permutations with bounded longest increasing subsequence) exactly and by Monte Carlo,
Gaussian moments, E|det(I-U)|^2 = n+1, the U(2) Catalan count, and the Keating--Snaith constants 42 and 24024."""
import itertools, math, bisect
from fractions import Fraction
import numpy as np
from common import check, check_true, finish

def partitions(n, m=None):
    m = n if m is None else m
    if n == 0: yield (); return
    for k in range(min(n, m), 0, -1):
        for p in partitions(n - k, k): yield (k,) + p
def conj(l): return tuple(sum(1 for r in l if r > j) for j in range(l[0])) if l else ()
def f_hook(l):
    lc = conj(l); return math.factorial(sum(l)) // math.prod(l[i] - j - 1 + lc[j] - i for i in range(len(l)) for j in range(l[i]))
def weyl_dim(lam, n):
    lam = list(lam) + [0] * (n - len(lam)); nu = [lam[j] + n - 1 - j for j in range(n)]
    return Fraction(math.prod(nu[j] - nu[k] for j in range(n) for k in range(j + 1, n)), math.prod(k - j for j in range(n) for k in range(j + 1, n)))
def hook_content(lam, n):
    lc = conj(lam)
    return math.prod(Fraction(n + j - i, lam[i] - j - 1 + lc[j] - i) for i in range(len(lam)) for j in range(lam[i]))
check_true("Weyl dimension = hook-content formula (n<=5, |lambda|<=7, at most n rows)", all(weyl_dim(l, n) == hook_content(l, n) for n in range(1, 6) for k in range(1, 8) for l in partitions(k) if len(l) <= n))
check_true("ex:dims: Sym^k = C(n+k-1,k), Lambda^k = C(n,k), V_(1,0..0,-1) = n^2-1", all(weyl_dim((k,), n) == math.comb(n + k - 1, k) and (k > n or weyl_dim((1,) * k, n) == math.comb(n, k)) for n in range(2, 7) for k in range(1, 6)) and all(weyl_dim([2] + [1] * (n - 2), n) == n * n - 1 for n in range(2, 7)))
check_true("ex:tensorsquare: n^2 = n(n+1)/2 + n(n-1)/2", all(weyl_dim((2,), n) + weyl_dim((1, 1), n) == n * n for n in range(2, 9)))

def lis(w):
    t = []
    for x in w:
        i = bisect.bisect(t, x)
        if i == len(t): t.append(x)
        else: t[i] = x
    return len(t)
ok = True
for n in range(1, 5):
    for a in range(0, 8):
        rhs = sum(1 for w in itertools.permutations(range(a)) if lis(w) <= n)
        lhs = sum(f_hook(l) ** 2 for l in partitions(a) if len(l) <= n) if a else 1
        ok &= lhs == rhs and (a > n or rhs == math.factorial(a))
check_true("Thm 11.9: sum over l(lambda)<=n of (f^lambda)^2 = #{sigma in S_a: LIS <= n}, = a! for a <= n", ok)
check_true("ex:catalanu2: 321-avoiding count is Catalan", all(sum(1 for w in itertools.permutations(range(a)) if lis([-x for x in w]) <= 2) == math.comb(2 * a, a) // (a + 1) for a in range(1, 9)))
check_true("Gaussian moments: (2r)!/(4^r r!) * 2^r = (2r)!/(2^r r!)", all(Fraction(math.factorial(2 * r), 4 ** r * math.factorial(r)) * 2 ** r == Fraction(math.factorial(2 * r), 2 ** r * math.factorial(r)) for r in range(10)))
check_true("binomial(2r, r) r!/4^r = (2r)!/(4^r r!)", all(Fraction(math.comb(2 * r, r) * math.factorial(r), 4 ** r) == Fraction(math.factorial(2 * r), 4 ** r * math.factorial(r)) for r in range(10)))

# Monte Carlo with Haar unitaries (QR of a complex Gaussian with phase correction, as in Volume 9, Chapter 8)
rng = np.random.default_rng(1)
def haar(n, N):
    Z = (rng.standard_normal((N, n, n)) + 1j * rng.standard_normal((N, n, n))) / math.sqrt(2)
    Q, R = np.linalg.qr(Z)
    d = np.diagonal(R, axis1=1, axis2=2)
    return Q * (d / abs(d))[:, None, :]
N = 200000
U2 = haar(2, N); t = np.trace(U2, axis1=1, axis2=2)
check("U(2): E|tr U|^6 = 5 (Catalan)", float(np.mean(abs(t) ** 6)), 5, 0.15)
U3 = haar(3, N); t3 = np.trace(U3, axis1=1, axis2=2)
check("U(3): E|tr U|^4 = 2", float(np.mean(abs(t3) ** 4)), 2, 0.05)
check("U(3): E|det(I-U)|^2 = n+1 = 4", float(np.mean(abs(np.linalg.det(np.eye(3) - U3)) ** 2)), 4, 0.08)
check("U(3): E[tr U^2 conj(tr U^2)] = 2", float(np.mean(abs(np.trace(U3 @ U3, axis1=1, axis2=2)) ** 2)), 2, 0.05)

# Keating--Snaith: g_k = (k^2)! prod_{j<k} j!/(j+k)!
g = lambda k: Fraction(math.factorial(k * k)) * math.prod(Fraction(math.factorial(j), math.factorial(j + k)) for j in range(k))
check_true("Keating-Snaith g_1..g_4 = 1, 2, 42, 24024", [g(k) for k in range(1, 5)] == [1, 2, 42, 24024])

# ---- Numbers added in the Volume-1-style rewrite (examples, workshop, new exercises, figures, bridge) ----
import sympy as sp
th = np.linspace(0, 2 * np.pi, 200001)[:-1]
avg = lambda f: float(np.mean(f))
c, s_ = np.cos(th), np.sin(th)
# ellipse example: rho(theta) = diag(2,1) R diag(1/2,1)
r1 = np.array([c, s_ / 2]); r2 = np.array([-2 * s_, c])
check("ellipse: (e1,e1)_G = 5/8", avg((r1 * r1).sum(0)), 5 / 8, 1e-9)
check("ellipse: (e2,e2)_G = 5/2", avg((r2 * r2).sum(0)), 5 / 2, 1e-9)
check("ellipse: (e1,e2)_G = 0", avg((r1 * r2).sum(0)), 0, 1e-9)
check("ellipse: quarter turn (0,1/2) has new squared length 5/8", 5 / 2 * 0.25, 5 / 8, 1e-12)
# SU(2) coefficients via Haar SU(2) = uniform S^3
X = rng.standard_normal((400000, 4)); X /= np.linalg.norm(X, axis=1)[:, None]
a_, b_ = X[:, 0] + 1j * X[:, 1], X[:, 2] + 1j * X[:, 3]
check("SU(2): E|a|^2 = 1/2", float(np.mean(abs(a_) ** 2)), 0.5, 0.005)
check("SU(2): E[a conj b] = 0", float(abs(np.mean(a_ * np.conj(b_)))), 0, 0.005)
check("SU(2): E[a^2] = 0", float(abs(np.mean(a_ ** 2))), 0, 0.005)
# corner example |theta|
S = lambda N, t: math.pi / 2 - 4 / math.pi * sum(math.cos(k * t) / k ** 2 for k in range(1, N + 1, 2))
check("corner: S_1(0) = 0.298", S(1, 0), 0.298, 5e-4)
check("corner: S_5(0) = 0.105", S(5, 0), 0.105, 5e-4)
tt = np.linspace(-math.pi, math.pi, 4001)
check_true("corner: worst error of S_1 and S_5 is at theta = 0", all(abs(max(abs(S(N, t) - abs(t)) for t in tt) - S(N, 0)) < 1e-9 for N in (1, 5)))
thg = np.linspace(-math.pi, math.pi, 400001)
check_true("corner: c_k = ((-1)^k - 1)/(pi k^2)", all(abs(np.trapezoid(abs(thg) * np.cos(k * thg), thg) / (2 * math.pi) - ((-1) ** k - 1) / (math.pi * k * k)) < 1e-6 for k in range(1, 8)))
# U(2) Weyl integration on a grid (exact for trigonometric polynomials)
M = 64; g = 2 * np.pi * np.arange(M) / M
T1, T2 = np.meshgrid(np.exp(1j * g), np.exp(1j * g))
w2 = abs(T1 - T2) ** 2 / 2
E2 = lambda F: float(np.mean(F * w2))
check("U(2): E|tr U|^2 = 1 (opening question)", E2(abs(T1 + T2) ** 2), 1, 1e-12)
check("U(2): E|tr U^2|^2 = 2 (think box)", E2(abs(T1 ** 2 + T2 ** 2) ** 2), 2, 1e-12)
check("U(2): ||s_(1,-1)||^2 = 1", E2(abs(T1 / T2 + 1 + T2 / T1) ** 2), 1, 1e-12)
check("U(2): sixth moment E|tr U|^6 = 5", E2(abs(T1 + T2) ** 6), 5, 1e-12)
check("U(2) gap density (1-cos)/(2pi) integrates to 1", float(np.mean(1 - np.cos(th))), 1, 1e-4)
t1, t2, t3 = sp.symbols('t1 t2 t3')
alt = lambda mu, v: sp.Matrix(len(v), len(v), lambda j, k: v[k] ** mu[j]).det()
q2 = sp.simplify(alt((2, -1), (t1, t2)) / alt((1, 0), (t1, t2)))
check_true("U(2): s_(1,-1) = t1/t2 + 1 + t2/t1", sp.simplify(q2 - (t1 / t2 + 1 + t2 / t1)) == 0)
check_true("U(2): s_(1,1) = t1 t2, Pieri p1 s_(1,0) = s_(2,0)+s_(1,1), p1 s_(1,1) = s_(2,1)",
  sp.simplify(alt((2, 1), (t1, t2)) / alt((1, 0), (t1, t2)) - t1 * t2) == 0 and sp.expand((t1 + t2) ** 2 - (t1 ** 2 + t1 * t2 + t2 ** 2) - t1 * t2) == 0
  and sp.simplify(alt((3, 1), (t1, t2)) / alt((1, 0), (t1, t2)) - t1 * t2 * (t1 + t2)) == 0)
s210 = sp.Poly(sp.cancel(alt((4, 2, 0), (t1, t2, t3)) / alt((2, 1, 0), (t1, t2, t3))), t1, t2, t3)
check_true("U(3): s_(2,1,0) has t1t2t3 with coefficient 2 and dimension 8; dim V_(3,0,0) = 10",
  s210.coeff_monomial(t1 * t2 * t3) == 2 and sum(s210.coeffs()) == 8 and weyl_dim((3,), 3) == 10 and weyl_dim((2, 1), 3) == 8)
# beads: p_2 a_delta for n = 4 has two surviving terms (5,2,1,0) and (3,4,1,0)
d4 = [3, 2, 1, 0]
surv = [i for i in range(4) if len(set(d4[:i] + [d4[i] + 2] + d4[i + 1:])) == 4]
check_true("beads: n=4, k=2 -> rows 1 and 2 survive", surv == [0, 1])
# simulation example (seed 2026, 100000 samples)
rs = np.random.default_rng(2026)
def haar_r(n, N):
    Z = (rs.standard_normal((N, n, n)) + 1j * rs.standard_normal((N, n, n))) / math.sqrt(2)
    Q, R = np.linalg.qr(Z); d = np.diagonal(R, axis1=1, axis2=2)
    return Q * (d / abs(d))[:, None, :]
tr3 = np.trace(haar_r(3, 100000), axis1=1, axis2=2)
for a, pr in ((1, 1.00), (2, 2.01), (3, 6.04)): check(f"simulation U(3): mean |tr U|^{2*a} printed {pr}", float(np.mean(abs(tr3) ** (2 * a))), pr, 0.005)
zz = np.exp(2j * np.pi * rs.random((100000, 3))).sum(1)
for a, pr in ((1, 3.00), (2, 15.01), (3, 93.17)): check(f"simulation, 3 independent points: mean |sum|^{2*a} printed {pr}", float(np.mean(abs(zz) ** (2 * a))), pr, 0.005)
words = lambda a: sum(1 for x in itertools.product(range(3), repeat=a) for y in itertools.product(range(3), repeat=a) if sorted(x) == sorted(y))
check_true("independent points exact values 3, 15, 93 = pairs of words with equal letter counts", [words(a) for a in (1, 2, 3)] == [3, 15, 93])
# repulsion figure (seed 2026: one U(12), then 12 uniform angles)
rf = np.random.default_rng(2026)
Z = (rf.standard_normal((1, 12, 12)) + 1j * rf.standard_normal((1, 12, 12))) / math.sqrt(2)
Q, R = np.linalg.qr(Z); d = np.diagonal(R, axis1=1, axis2=2); U12 = (Q * (d / abs(d))[:, None, :])[0]
def gaps(x):
    x = np.sort(np.mod(x, 2 * np.pi)); gg = np.diff(np.concatenate([x, [x[0] + 2 * np.pi]])); return gg.min(), gg.max()
ge, gi = gaps(np.angle(np.linalg.eigvals(U12))), gaps(2 * np.pi * rf.random(12))
check_true(f"repulsion caption gaps 0.36/0.91 and 0.05/1.73 (computed {ge}, {gi})", [round(v, 2) for v in ge] == [0.36, 0.91] and [round(v, 2) for v in gi] == [0.05, 1.73])
# workshop table and deficits
mom = lambda n, a: sum(1 for w in itertools.permutations(range(a)) if lis(w) <= n) if a else 1
tab = [[mom(n, a) for a in range(6)] for n in (1, 2, 3)]
check_true("workshop table rows U(1), U(2), U(3)", tab == [[1] * 6, [1, 1, 2, 5, 14, 42], [1, 1, 2, 6, 23, 103]])
check_true("workshop: E|tr U|^{2(n+1)} = (n+1)! - 1 and E|tr U|^{2(n+2)} = (n+2)! - 1 - (n+1)^2 (n = 1..4)",
  all(mom(n, n + 1) == math.factorial(n + 1) - 1 and mom(n, n + 2) == math.factorial(n + 2) - 1 - (n + 1) ** 2 for n in range(1, 5)))
check_true("workshop: f^(2,1^n) = n+1", all(f_hook((2,) + (1,) * n) == n + 1 for n in range(1, 8)))
check_true("workshop: 9! > 4^9 = 262144, 8! < 4^8", math.factorial(9) == 362880 > 4 ** 9 == 262144 and math.factorial(8) < 4 ** 8)
check_true("Gaussian E|Z|^{2a} = a! (gamma integral)", all(abs(float(sp.integrate(sp.Symbol('r') ** (2 * a) * sp.exp(-sp.Symbol('r') ** 2) * 2 * sp.Symbol('r'), (sp.Symbol('r'), 0, sp.oo))) - math.factorial(a)) < 1e-9 for a in range(6)))
# exercise firstfailure (b)
bnd = {r: Fraction(math.factorial(r), 9 ** r) for r in range(1, 11)}
best = min(bnd.values())
check_true("firstfailure: minimum of r!/9^r over r<=10 at r = 8 and 9, equal to 40320/43046721", [r for r in bnd if bnd[r] == best] == [8, 9] and best == Fraction(40320, 43046721))
check("firstfailure: best bound 9.4e-4", float(best), 9.4e-4, 5e-6)
check("firstfailure: e^-9 = 1.2e-4", math.exp(-9), 1.2e-4, 5e-6)
# new exercise averageform
ra, rb = np.array([c + s_, s_]), np.array([-2 * s_, c - s_])
check_true("averageform: Gram = (3/2)[[1,-1],[-1,2]]", np.allclose([avg((ra * ra).sum(0)), avg((rb * rb).sum(0)), avg((ra * rb).sum(0))], [1.5, 3, -1.5]))
Rq = np.array([[1, -2], [1, -1]]); Mq = np.array([[1, -1], [-1, 2]])
check_true("averageform: rho(pi/2)^T M rho(pi/2) = M", np.array_equal(Rq.T @ Mq @ Rq, Mq))
# new exercise notinvariant
check("notinvariant: int z dnu = 1/2", float(np.mean(np.exp(1j * th) * (1 + c)).real), 0.5, 1e-9)
# new exercise su2catalan
al = np.linspace(0, math.pi, 400001)
check_true("su2catalan: E(2cos a)^{2a} = Catalan, odd moments 0", all(abs(np.trapezoid((2 * np.cos(al)) ** j * 2 / math.pi * np.sin(al) ** 2, al) - (math.comb(j, j // 2) // (j // 2 + 1) if j % 2 == 0 else 0)) < 1e-6 for j in range(0, 12)))
# bridge: random transpositions on 52 cards
check_true("bridge: 1/52 + (51/52)(49/51) = 25/26", Fraction(1, 52) + Fraction(51, 52) * Fraction(49, 51) == Fraction(25, 26))
check("bridge: 1 + 51 (25/26)^103 = 1.90", 1 + 51 * (25 / 26) ** 103, 1.90, 0.005)
check("bridge: 1 + 51 (25/26)^200 = 1.02", 1 + 51 * (25 / 26) ** 200, 1.02, 0.005)
check("bridge: (1/2) 52 ln 52 = 102.7", 0.5 * 52 * math.log(52), 102.7, 0.05)
# exact check of the fixed-point formula 1 + (n-1)((n-2)/n)^t for n = 5
n5 = 5; perms = list(itertools.permutations(range(n5))); idx = {p: i for i, p in enumerate(perms)}
ok = True
dist = np.zeros(len(perms)); dist[idx[tuple(range(n5))]] = 1
for t in range(1, 7):
    new = np.zeros_like(dist)
    for p, i in idx.items():
        if dist[i] == 0: continue
        for x in range(n5):
            for y in range(n5):
                q = list(p); q[x], q[y] = q[y], q[x]; new[idx[tuple(q)]] += dist[i] / n5 ** 2
    dist = new
    fp = sum(dist[i] * sum(1 for k in range(n5) if p[k] == k) for p, i in idx.items())
    ok &= abs(fp - (1 + (n5 - 1) * ((n5 - 2) / n5) ** t)) < 1e-12
check_true("bridge: expected fixed cards = 1 + (n-1)(1-2/n)^t, exact for n = 5, t <= 6", ok)
finish()
