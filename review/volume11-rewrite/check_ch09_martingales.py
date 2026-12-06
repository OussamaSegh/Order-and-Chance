"""Chapter 9 (martingales II): check every printed number."""
import math
import numpy as np
from math import comb, factorial
from fractions import Fraction
from common import check, check_true, finish

check("roulette (18/19)^20", (18 / 19) ** 20, 0.34, 0.005)

# peeking: |S_k|/sqrt k > 1.96 for some k <= K (Gaussian increments)
rng = np.random.default_rng(2026)
def rate(K, R=40000):
    hits = 0
    for _ in range(R // 4000):
        Z = rng.standard_normal((4000, K)).cumsum(1) / np.sqrt(np.arange(1, K + 1))
        hits += (np.abs(Z) > 1.96).any(1).sum()
    return hits / R
check("30 looks", rate(30), 0.28, 0.01)
check("100 looks", rate(100), 0.37, 0.01)

# Gaussian Hellinger affinity
from scipy.integrate import quad
from scipy.stats import norm
for a in [0.3, 1.0, 2.0]:
    rho = quad(lambda x: math.sqrt(norm.pdf(x) * norm.pdf(x - a)), -20, 20)[0]
    check("rho N(0,1),N(%s,1)" % a, rho, math.exp(-a * a / 8), 1e-9)
# coin affinity and expansion
e = 0.01
rho = (math.sqrt(1 + 2 * e) + math.sqrt(1 - 2 * e)) / 2
check("coin rho = sqrt(p q) sum", rho, math.sqrt(.5 * (.5 + e)) + math.sqrt(.5 * (.5 - e)), 1e-15)
check("coin rho ~ 1-e^2/2", (1 - rho) / (e * e / 2), 1, 1e-3)
check_true("eps_n = n^-1/2 /2 is a valid bias for n>=1", 0.5 * 1 ** -0.5 <= 0.5)
# Poisson affinity
lam, mu = 2.0, 5.0
rho = sum(math.sqrt(math.exp(-lam) * lam ** k / factorial(k) * math.exp(-mu) * mu ** k / factorial(k)) for k in range(120))
check("Poisson rho", rho, math.exp(-(math.sqrt(lam) - math.sqrt(mu)) ** 2 / 2), 1e-12)

# anytime test: M_n formula and martingale property
for n in range(0, 8):
    for s in range(n + 1):
        Mn = Fraction(2 ** n * factorial(s) * factorial(n - s), factorial(n + 1))
        up = Fraction(2 ** (n + 1) * factorial(s + 1) * factorial(n - s), factorial(n + 2))
        dn = Fraction(2 ** (n + 1) * factorial(s) * factorial(n + 1 - s), factorial(n + 2))
        assert (up + dn) / 2 == Mn
check_true("M_n martingale under fair coin (exact, n<8)", True)
check("M_0", 2 ** 0 * 1 * 1 / factorial(1), 1, 0)

# Polya urn a,b: sequence probability equals Beta ratio
a, b, n, s = 2, 3, 6, 2
seq = [1, 0, 1, 0, 0, 0]
p = Fraction(1); r = g = 0
for x in seq:
    if x: p *= Fraction(a + r, a + b + r + g); r += 1
    else: p *= Fraction(b + g, a + b + r + g); g += 1
B = lambda x, y: Fraction(factorial(x - 1) * factorial(y - 1), factorial(x + y - 1))
check_true("Polya(a,b) = B(a+s,b+n-s)/B(a,b)", p == B(a + s, b + n - s) / B(a, b))
# Polya (1,1): s!(n-s)!/(n+1)!
check_true("Polya(1,1)", B(1 + s, 1 + n - s) / B(1, 1) == Fraction(factorial(s) * factorial(n - s), factorial(n + 1)))
# sample variance identity
x = np.array([1.0, 4.0, 2.5, 7.0, -1.0])
lhs = sum((x[i] - x[j]) ** 2 for i in range(5) for j in range(i + 1, 5))
check("sum_{i<j}(xi-xj)^2 = n sum (xi-xbar)^2", lhs, 5 * ((x - x.mean()) ** 2).sum(), 1e-9)

# ---- numbers added in the Volume 1 style rewrite ----
# all-in bet tail
check_true("2^19 = 524288 < 10^6 <= 2^20", 2 ** 19 == 524288 and 2 ** 19 < 10 ** 6 <= 2 ** 20)
# prediction tree: M_n = S_n + (3-n)/2, P(X>=2 | F_n)
def pA(heads, n):
    from itertools import product
    rest = list(product([0, 1], repeat=3 - n))
    return Fraction(sum(1 for r in rest if heads + sum(r) >= 2), len(rest))
check_true("tree: P(A)=1/2, 3/4, 1/4", (pA(0, 0), pA(1, 1), pA(0, 1)) == (Fraction(1, 2), Fraction(3, 4), Fraction(1, 4)))
check_true("tree: M_2 after HT = 1.5", 1 + Fraction(1, 2) == Fraction(3, 2))
# house edge
check("(18/19)^1", 18 / 19, 0.95, 0.005)
check("(18/19)^10", (18 / 19) ** 10, 0.58, 0.005)
check("(18/19)^50", (18 / 19) ** 50, 0.067, 0.0005)
# dice running means
r = [6, 2, 5, 5, 3]
check_true("dice running means 6,4,13/3,4.5,4.2", [Fraction(sum(r[:n]), n) for n in range(1, 6)] == [6, 4, Fraction(13, 3), Fraction(9, 2), Fraction(21, 5)])
# coin drawn from a box (fair or two-headed)
def box(n_heads_run):
    return Fraction(1, 2) * Fraction(1, 2 ** n_heads_run) + Fraction(1, 2)
check_true("box: 3/4, 5/8, 5/6, 9/16, 8/9", (box(1), box(2), box(2) / box(1), box(3), Fraction(1, 2) / box(3)) == (Fraction(3, 4), Fraction(5, 8), Fraction(5, 6), Fraction(9, 16), Fraction(8, 9)))
check("box: P(X11=1 | ten heads)", float(box(11) / box(10)), 0.9995, 0.00005)
# urn formula
check_true("urn 3 of 4: 1/2", Fraction(3 * 2, 4 * 3) == Fraction(1, 2))
check("urn 60 of 100", 60 * 59 / (100 * 99), 0.3576, 0.00005)
# posteriors
def beta_ms(a, b):
    return a / (a + b), math.sqrt(a * b / ((a + b) ** 2 * (a + b + 1)))
m, sd = beta_ms(8, 4); check("Beta(8,4) mean", m, 0.667, 0.0005); check("Beta(8,4) sd", sd, 0.131, 0.0005)
m, sd = beta_ms(71, 31); check("Beta(71,31) mean", m, 0.696, 0.0005); check("Beta(71,31) sd", sd, 0.045, 0.0005)
check_true("Laplace 10 of 10: 11/12", Fraction(10 + 1, 10 + 2) == Fraction(11, 12))
# fair vs 0.6 coin
rho6 = math.sqrt(.3) + math.sqrt(.2)
check("sqrt(0.3)", math.sqrt(.3), 0.5477, 0.00005); check("sqrt(0.2)", math.sqrt(.2), 0.4472, 0.00005)
check("rho(1/2,0.6)", rho6, 0.99494, 0.000005)
check("rho^100", rho6 ** 100, 0.60, 0.005); check("rho^1000", rho6 ** 1000, 0.0062, 0.00005)
check("drift (1/2)log 0.96", 0.5 * math.log(0.96), -0.0204, 0.00005)
e = 1e-3
check("rho for eps=1/(4n): 1-eps^2/2", (1 - (math.sqrt(1 + 2 * e) + math.sqrt(1 - 2 * e)) / 2) / (e * e / 2), 1, 1e-4)
# Gaussian affinity products
check("exp(-pi^2/48)", math.exp(-math.pi ** 2 / 48), 0.814, 0.0005)
H = float(np.sum(1.0 / np.arange(1, 10 ** 6 + 1)))
check("exp(-H_{10^6}/8)", math.exp(-H / 8), 0.17, 0.005)
# peeking at 1 and 1000 looks
check("1 look", rate(1), 0.05, 0.005)
check_true("1000 looks above one half", rate(1000, 20000) > 0.5)
# betting gambler: 2^n/(n+1)
vals = [2 ** n / (n + 1) for n in range(9)]
for v, pr in zip(vals, [1, 1, 4 / 3, 2, 3.2, 5.33, 9.14, 16, 28.4]):
    check("2^n/(n+1)", v, pr, 0.05)
check_true("first passes 20 at n=8", vals[7] < 20 <= vals[8])
check("8 heads in 10", 2 ** 10 * factorial(8) * factorial(2) / factorial(11), 2.07, 0.005)
check("D(0.6||1/2)", 0.6 * math.log(1.2) + 0.4 * math.log(0.8), 0.0201, 0.00005)
# workshop
check_true("w = 1/2 + w/4 gives 2/3", Fraction(1, 2) / (1 - Fraction(1, 4)) == Fraction(2, 3))
check("L=10 fair", 10 / 11, 0.91, 0.005); check("L=60 fair", 60 / 61, 0.98, 0.005)
rr = 19 / 18
P10 = (1 - rr ** 10) / (1 - rr ** 11)
check("roulette L=10", P10, 0.883, 0.0005); check("roulette L=10 mean", P10 - (1 - P10) * 10, -0.29, 0.005)
check_true("doubling: mean 0", Fraction(1023, 1024) - Fraction(1023, 1024) == 0 and sum(2 ** k for k in range(10)) == 1023)
q = 19 / 37
check("(19/37)^10", q ** 10, 0.0013, 0.00005); check("doubling at roulette", (1 - q ** 10) - q ** 10 * 1023, -0.31, 0.005)
# new exercises
for L in range(1, 8):
    # gambler's ruin exact: P(hit 1 before -L) and E T by linear solve
    import numpy.linalg as la
    states = list(range(-L + 1, 1))
    A = np.eye(len(states)); bw = np.zeros(len(states)); bt = np.ones(len(states))
    for i, x in enumerate(states):
        for y in (x - 1, x + 1):
            if y == 1: bw[i] += .5
            elif y == -L: pass
            else: A[i, states.index(y)] -= .5
    w = la.solve(A, bw)[states.index(0)]; ET = la.solve(A, bt)[states.index(0)]
    assert abs(w - L / (L + 1)) < 1e-12 and abs(ET - L) < 1e-9
check_true("up 1 or down L: P = L/(L+1), E T = L (L<8)", True)
check("n for rho^n <= 0.01", math.log(0.01) / math.log(rho6), 907.1, 0.05)
check_true("908 suffices, 907 does not", rho6 ** 908 <= 0.01 < rho6 ** 907)
check("threshold log1.25/log1.5", math.log(1.25) / math.log(1.5), 0.5503, 0.00005)
n, s_ = 9, 4
num = Fraction(comb(n, s_) * factorial(s_ + 1) * factorial(n - s_), factorial(n + 2))
check_true("Laplace (s+1)/((n+1)(n+2))", num == Fraction(s_ + 1, (n + 1) * (n + 2)))
check_true("box n=0 gives 3/4", (1 + Fraction(1, 2)) / (1 + 1) == Fraction(3, 4))
finish()
