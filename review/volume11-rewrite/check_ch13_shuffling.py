"""Chapter 13 (shuffling cards): check every printed number."""
import math
from fractions import Fraction
from scipy.stats import norm
from common import check, check_true, finish

n = 52
check("1/2 n ln n, n=52", 0.5 * n * math.log(n), 103, 0.5)
check("1/2 n ln n + n", 0.5 * n * math.log(n) + n, 155, 0.5)

def partitions(n, maxpart=None):
    if maxpart is None: maxpart = n
    if n == 0: yield (); return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest

def hook_f(lam):
    n = sum(lam); conj = [sum(1 for r in lam if r > j) for j in range(lam[0])]
    logh = sum(math.log(lam[i] - j + conj[j] - i - 1) for i in range(len(lam)) for j in range(lam[i]))
    return math.lgamma(n + 1) - logh

def s_of(lam, n):
    content = sum(j - i for i in range(len(lam)) for j in range(lam[i]))
    r = content / math.comb(n, 2)
    return 1 / n + (n - 1) / n * r

t = 155
S = 0.0
for lam in partitions(n):
    if lam == (n,): continue
    s = s_of(lam, n)
    if s == 0: continue
    S += math.exp(2 * hook_f(lam) + 2 * t * math.log(abs(s)))
check_true("n=52: d(155) <= 1/2 sqrt(S) = %.4f <= 0.06" % (0.5 * math.sqrt(S)), 0.5 * math.sqrt(S) <= 0.06)

# proof constants of Theorem 13.8
check_true("e^{1+2/e} <= e^2.1 < 8.2", math.exp(1 + 2 / math.e) <= math.exp(2.1) < 8.2)
check_true("1+ln3-ln(1e4)/3 <= 2.1", 1 + math.log(3) - math.log(1e4) / 3 <= 2.1)
q = 8.2 * math.exp(-4)
check_true("q<0.151", q < 0.151)
check_true("2q/(1-q) <= 2.36 q", 2 / (1 - 0.151) <= 2.36)
check_true("2.36*8.2 < 19.4", 2.36 * 8.2 < 19.4)
check("x+ln(1-2x+2x^2) at 1/3", 1 / 3 + math.log(1 - 2 / 3 + 2 / 9), -0.254, 0.0005)
check("x+ln(1-2x+2x^2) at 1/2", 0.5 + math.log(0.5), -0.193, 0.0005)
check_true("1/2+ln(0.5001)<-0.19", 0.5 + math.log(0.5001) < -0.19)
check_true("ln 0.56 < -0.57", math.log(0.56) < -0.57)
check_true("x(1-ln x)<=0.85 at 1/2", 0.5 * (1 - math.log(0.5)) <= 0.85)
check_true("ln 1e4 >= 9.2", math.log(1e4) >= 9.2)
check_true("middle: -0.19*9.2+0.85 <= -0.89", -0.19 * 9.2 + 0.85 <= -0.89)
check_true("short: ln2-0.19*9.2+0.85 <= -0.20", math.log(2) - 0.19 * 9.2 + 0.85 <= -0.20)
check_true("2 ln 2 >= 1.38", 2 * math.log(2) >= 1.38)
check_true("1/2 sqrt(19.5) < 3", 0.5 * math.sqrt(19.5) < 3)
check_true("3e^{-8/3}<0.21", 3 * math.exp(-8 / 3) < 0.21)
check_true("1-6e^{-3} > 1/4", 1 - 6 * math.exp(-3) > 0.25)

# three cards: exact d(t)
from itertools import permutations
perms = list(permutations(range(3)))
def compose(a, b): return tuple(a[b[i]] for i in range(3))
Q = {p: Fraction(0) for p in perms}
Q[(0, 1, 2)] += Fraction(1, 3)
for i in range(3):
    for j in range(3):
        if i != j:
            p = list(range(3)); p[i], p[j] = p[j], p[i]; Q[tuple(p)] += Fraction(1, 9)
mu = {p: Fraction(int(p == (0, 1, 2))) for p in perms}
ok = True
for tt in range(8):
    d = sum(abs(v - Fraction(1, 6)) for v in mu.values()) / 2
    ok &= d == Fraction(11 - (-1) ** tt, 12) / 3 ** tt
    new = {p: Fraction(0) for p in perms}
    for a, va in mu.items():
        for b, vb in Q.items():
            new[compose(b, a)] += va * vb
    mu = new
check_true("three cards d(t) = (11-(-1)^t)/12 3^-t", ok)

# riffle shuffles: exact distance via Eulerian numbers
def eulerian(n):
    A = [1]
    for m in range(2, n + 1):
        B = [0] * m
        for k in range(m):
            B[k] = (k + 1) * (A[k] if k < len(A) else 0) + (m - k) * (A[k - 1] if k >= 1 else 0)
        A = B
    return A  # A[k] = number of perms of n with k descents
def riffle_d(n, a):
    A = eulerian(n); nf = math.factorial(n); tot = Fraction(0)
    for k, cnt in enumerate(A):
        r = k + 1
        q = Fraction(math.comb(a + n - r, n), a ** n) if a + n - r >= n else Fraction(0)
        diff = Fraction(1, nf) - q
        if diff > 0: tot += cnt * diff
    return float(tot)
check("6 riffles, 52 cards", riffle_d(52, 2 ** 6), 0.614, 0.0005)
check("7 riffles, 52 cards", riffle_d(52, 2 ** 7), 0.334, 0.0005)
check("theta for 7 riffles of 52", 7 - 1.5 * math.log2(52), -1.55, 0.005)
worst = 0
for i in range(-60, 61):
    th = i / 20
    a = max(1, round(2 ** th * 52 ** 1.5))
    lim = 1 - 2 * norm.cdf(-1 / (4 * math.sqrt(3) * (a / 52 ** 1.5)))
    worst = max(worst, abs(riffle_d(52, a) - lim))
check_true("52 cards: within 0.02 of the limit (max %.4f)" % worst, worst <= 0.02)

# ---- numbers added in the Volume-1-style rewrite ----
from collections import Counter
import numpy as np, scipy.sparse as sp

# opening: untouched cards and fixed points after 50 swaps
check("52(51/52)^100 untouched", 52 * (51 / 52) ** 100, 7.46, 0.005)
check("~7.5 untouched", 52 * (51 / 52) ** 100, 7.5, 0.05)
check("E F after 50 swaps", 1 + 51 * (50 / 52) ** 50, 8.18, 0.005)
check("E F near t=103", 1 + 51 * (50 / 52) ** 103, 1.9, 0.05)

# exact d(t) for 52 cards via the chain of cycle types
def parts_all(n, m=None):
    if m is None: m = n
    if n == 0: yield (); return
    for k in range(min(n, m), 0, -1):
        for r in parts_all(n - k, k): yield (k,) + r
def exact_d(n, T):
    P = list(parts_all(n)); idx = {p: i for i, p in enumerate(P)}
    rows, cols, vals = [], [], []; w = 2 / n ** 2
    for i, p in enumerate(P):
        acc = Counter(); acc[p] += 1 / n; L = list(p)
        for a in range(len(L)):
            for b in range(a + 1, len(L)):
                q = L[:a] + L[a+1:b] + L[b+1:] + [L[a] + L[b]]
                acc[tuple(sorted(q, reverse=True))] += w * L[a] * L[b]
            c = L[a]
            for j in range(1, c):
                q = L[:a] + L[a+1:] + [j, c - j]
                acc[tuple(sorted(q, reverse=True))] += w * c / 2
        for q, v in acc.items(): rows.append(idx[q]); cols.append(i); vals.append(v)
    M = sp.csr_matrix((vals, (rows, cols)), shape=(len(P), len(P)))
    def logz(p):
        return sum(m * math.log(k) + math.lgamma(m + 1) for k, m in Counter(p).items())
    u = np.array([math.exp(-logz(p)) for p in P])
    x = np.zeros(len(P)); x[idx[tuple([1] * n)]] = 1; out = []
    for _ in range(T + 1):
        out.append(0.5 * np.abs(x - u).sum()); x = M @ x
    return out
d4 = exact_d(4, 3)
check("four cards d(1)=17/24", d4[1], 17 / 24, 1e-12)
check("four cards d(2)=9/32", d4[2], 9 / 32, 1e-12)
check("four cards d(3)=65/384", d4[3], 65 / 384, 1e-12)
check("65/384", 65 / 384, 0.169, 0.0005)
d52 = exact_d(52, 250)
check("d(50), 52 cards", d52[50], 0.978, 0.0005)
check("d(155), 52 cards", d52[155], 0.043, 0.0005)
check("d(109), 52 cards", d52[109], 0.249, 0.0005)
first = lambda th: next(t for t, v in enumerate(d52) if v <= th)
check_true("d > 0.95 until t=55", first(0.95) == 55)
check_true("d > 0.9 until t=60", first(0.9) == 60)
check_true("d <= 0.1 from t=134", first(0.1) == 134 and all(v <= 0.1 for v in d52[134:]))
check_true("t_mix = 109", first(0.25) == 109)
check_true("d(200) < 0.01", d52[200] < 0.01)

# two and three cards
check_true("two cards: (3/4)^2+(1/4)^2 = 5/8 = (1+1/4)/2", Fraction(3,4)**2 + Fraction(1,4)**2 == Fraction(5,8) == (1 + Fraction(1,4)) / 2)
check_true("three cards: sign coeff -1/3, std trace 2/3", Fraction(1,3) - 3*Fraction(2,9) == Fraction(-1,3) and Fraction(2,3) == Fraction(1,3)*2)
check_true("three cards: 1/4(4/9+1/9) = 5/36 >= d(1)^2 = 1/9", Fraction(1,4)*(Fraction(4,9)+Fraction(1,9)) == Fraction(5,36) >= Fraction(1,9))
check("sqrt5/2", math.sqrt(5) / 2, 1.12, 0.005)

# four cards: eigenvalues and bound
def s_frac(lam, n):
    c = sum(j - i for i in range(len(lam)) for j in range(lam[i]))
    return Fraction(1, n) + Fraction(n - 1, n) * Fraction(c, math.comb(n, 2))
check_true("four-card table", [s_frac(l, 4) for l in [(4,), (3,1), (2,2), (2,1,1), (1,1,1,1)]] == [1, Fraction(1,2), Fraction(1,4), 0, Fraction(-1,2)])
def f_of(lam):
    m = sum(lam); conj = [sum(1 for r in lam if r > j) for j in range(lam[0])]
    return round(math.factorial(m) / math.prod(lam[i] - j + conj[j] - i - 1 for i in range(len(lam)) for j in range(lam[i])))
check_true("four-card f", [f_of(l) for l in [(4,), (3,1), (2,2), (2,1,1), (1,1,1,1)]] == [1, 3, 2, 3, 1])
B = lambda t: 0.25 * (10 * 4 ** -t + 4 * 16 ** -t)
check("bound^2 t=3", B(3), 0.0393, 0.00005)
check("bound t=3", math.sqrt(B(3)), 0.198, 0.0005)
check("bound^2 t=1", B(1), 0.6875, 1e-12)
check("bound t=1", math.sqrt(B(1)), 0.829, 0.0005)
check("bound^2 t=2", B(2), 0.160, 0.0005)
check("bound t=2", math.sqrt(B(2)), 0.400, 0.0005)

# workshop
mu50 = 51 * (25 / 26) ** 50
check("mu at t=50", mu50, 7.18, 0.005)
lb = lambda mu: 1 - 4 * (2 + mu) / mu ** 2
check("workshop bound t=50", lb(mu50), 0.287, 0.0005)
check("Volume 4 bound t=50", 1 - 6 / (52 * (51 / 52) ** 100), 0.196, 0.0005)
pF = lambda k, n=52: sum((-1) ** j / math.factorial(j) for j in range(n - k + 1)) / math.factorial(k)
check("uniform P(F>=5), 52 cards", 1 - sum(pF(k) for k in range(5)), 0.004, 0.0005)
mu0 = (16 + math.sqrt(640)) / 6
check("mu0", mu0, 6.883, 0.0005)
check("t threshold", math.log(51 / mu0) / math.log(26 / 25), 51.06, 0.005)
check("mu at 51", 51 * (25 / 26) ** 51, 6.90, 0.005)
check("bound at 51", lb(51 * (25 / 26) ** 51), 0.252, 0.0005)
check("bound at 52", lb(51 * (25 / 26) ** 52), 0.215, 0.0005)
check_true("n^2-3n+1 = (n-1)^2 - n", all(n*n-3*n+1 == (n-1)**2 - n for n in range(4, 60)))
# exercise c13:ex:secondmoment
check("ln10/10*2", 2 * math.log(10) / 10, 0.461, 0.0005)
check_true("e^-0.461 >= 0.63", math.exp(-0.461) >= 0.63 and 0.9 * 0.63 >= 0.56)
check("6e", 6 * math.e, 16.3, 0.05)
# exercise c13:ex:fourriffle and the three-card riffle
check_true("one riffle of 4 cards: distance 1/2", Fraction(5,16) + 11*Fraction(1,16) == 1 and (Fraction(5,16)-Fraction(1,24)) + 11*(Fraction(1,16)-Fraction(1,24)) == Fraction(1,2))
check_true("one riffle of 3 cards: distance 1/3", Fraction(1,2) + 4*Fraction(1,8) == 1 and Fraction(1,2) - Fraction(1,6) == Fraction(1,3))

# riffle section
A52 = eulerian(52); nf = math.factorial(52)
check("P(r<=16), uniform 52", sum(A52[:16]) / nf, 4.7e-7, 0.05e-7)
check("5 riffles", riffle_d(52, 32), 0.924, 0.0005)
check("8 riffles", riffle_d(52, 256), 0.167, 0.0005)
check("9 riffles", riffle_d(52, 512), 0.085, 0.0005)
check("10 riffles", riffle_d(52, 1024), 0.043, 0.0005)
s7 = (52 / 128) * math.sqrt(52 / 12)
check("s for 7 riffles", s7, 0.846, 0.0005)
check("52/128", 52 / 128, 0.406, 0.0005)
check("sqrt(52/12)", math.sqrt(52 / 12), 2.082, 0.0005)
check("profile at 7 riffles", 2 * norm.cdf(s7 / 2) - 1, 0.328, 0.0005)
m7 = sum((k + 1) * A52[k] * math.comb(128 + 52 - k - 1, 52) / 128 ** 52 for k in range(52))
check("mean r after 7 riffles", m7, 24.71, 0.005)
check("gap in sd", (26.5 - m7) / math.sqrt(53 / 12), 0.85, 0.005)
check("sd of r", math.sqrt(53 / 12), 2.1, 0.05)
check("2Phi(1/2)-1", 2 * norm.cdf(0.5) - 1, 0.383, 0.0005)
check("2Phi(1/4)-1", 2 * norm.cdf(0.25) - 1, 0.197, 0.0005)
check("P(r=26), uniform 52", A52[25] / nf, 0.18407, 0.000005)
check("normal density at 26", norm.pdf(26, 26.5, math.sqrt(53 / 12)), 0.18453, 0.000005)
check_true("Tanny n=3: 1,4,1", eulerian(3) == [1, 4, 1])
finish()
