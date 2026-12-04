"""Number checks for Volume 6, Chapter 7 (the explicit formula). Sieves to 10^7."""
import math
import numpy as np
import mpmath as mp
from common import GAMMA, primes_upto, check, check_true, finish

mp.mp.dps = 20
X = 10 ** 7
P = primes_upto(X)

# --- psi(x) - x up to 10^7 (Schoenfeld remark): psi jumps at prime powers
pts, w = [], []
for p in P:
    p = int(p); q = p
    while q <= X:
        pts.append(q); w.append(math.log(p)); q *= p
order = np.argsort(pts)
pts = np.array(pts, dtype=np.float64)[order]; w = np.array(w)[order]
psi_at = np.cumsum(w)                       # psi(q) at each prime power q
psi_before = psi_at - w                     # psi(q-)
def worst_ratio(lo, f):
    m = pts >= lo
    a = np.abs(psi_at[m] - pts[m]) / f(pts[m])
    b = np.abs(psi_before[m] - pts[m]) / f(pts[m])
    return max(a.max(), b.max())
r1 = worst_ratio(73.2, lambda x: np.sqrt(x) * np.log(x) ** 2)
check("max |psi-x|/(sqrt x log^2 x) for 73.2 <= x <= 10^7", r1, 0.0365, 5e-4)
check("1/(8 pi)", 1 / (8 * math.pi), 0.0398, 5e-5)
r2 = worst_ratio(1000, np.sqrt)
check_true("|psi-x|/sqrt x < 0.81 on [10^3, 10^7] (max %.4f)" % r2, r2 < 0.81)

# --- the race mod 4 up to 10^7: integers n with pi(n;4,1) > pi(n;4,3)
d = np.zeros(X + 1, dtype=np.int32)
d[P[P % 4 == 1]] += 1
d[P[P % 4 == 3]] -= 1
lead = np.cumsum(d)
check("integers <= 10^7 where class 1 leads", int((lead > 0).sum()), 3406, 0)
check("first such integer", int(np.argmax(lead > 0)), 26861, 0)

# --- zeros of L(s, chi_-4)
Lf = lambda t: mp.dirichlet(mp.mpf(0.5) + 1j * t, [0, 1, 0, -1])
for guess, printed in ((6.02, 6.0209), (10.24, 10.24), (12.99, 12.99)):
    g = mp.findroot(lambda t: Lf(t), mp.mpf(guess))
    check("zero of L(s,chi_-4) near %g" % guess, float(mp.re(g)), printed, 5e-3 if printed != 6.0209 else 5e-5)

# --- bias modulo 8 at 10^6 and log-averaged over [10^3, 10^7]
th = np.zeros(X + 1)
for a in (1, 3, 5, 7):
    pass
cls = {}
for a in (1, 3, 5, 7):
    arr = np.zeros(X + 1)
    sel = P[P % 8 == a]
    arr[sel] = np.log(sel.astype(np.float64))
    cls[a] = np.cumsum(arr)
tot = cls[1] + cls[3] + cls[5] + cls[7] + math.log(2)   # theta(x), including p = 2
x = 10 ** 6
for a, printed in zip((1, 3, 5, 7), (-0.84, 0.34, -0.07, 0.57)):
    check("theta(10^6;8,%d) normalised" % a, (cls[a][x] - tot[x] / 4) / math.sqrt(x), printed, 5e-3)
us = np.linspace(math.log(1e3), math.log(1e7), 200001)
xs = np.exp(us).astype(np.int64)
for a, printed in zip((1, 3, 5, 7), (-0.72, 0.23, 0.25, 0.23)):
    vals = (cls[a][xs] - tot[xs] / 4) / np.sqrt(xs)
    check("log-average for a = %d" % a, float(vals.mean()), printed, 6e-3)

# --- the Cesaro formula at x = 10
x = 10.0
lam = {2: math.log(2), 3: math.log(3), 4: math.log(2), 5: math.log(5), 7: math.log(7), 8: math.log(2), 9: math.log(3)}
lhs = sum(v * (1 - n / x) for n, v in lam.items())
check("left side at x = 10", lhs, 3.37642, 5e-6)
ratio = float(mp.zeta(-1, derivative=1) / mp.zeta(-1))
check("zeta'(-1)/zeta(-1)", ratio, 1.98505, 5e-6)
zs = [mp.zetazero(n) for n in range(1, 201)]
S = sum(2 * mp.re(mp.power(x, r) / (r * (r + 1))) for r in zs)
tail = sum(x ** (-2 * k) / (2 * k * (2 * k - 1)) for k in range(1, 60))
rhs = x / 2 - float(S) - math.log(2 * math.pi) + ratio / x - tail
check("right side with 200 pairs", rhs, 3.37645, 5e-6)

# --- explicit formula figure: 100 pairs, x in [1.5, 30], away from integers by > 0.3
zs100 = zs[:100]
def psi0(y):
    s = 0.0
    for n in range(2, int(y) + 1):
        m, p = n, None
        for q in range(2, n + 1):
            if m % q == 0:
                p = q; break
        while m % p == 0: m //= p
        if m == 1:
            s += math.log(p) * (0.5 if n == y else 1)
    return s
worst = 0.0
for y in np.arange(1.5, 30.0001, 0.01):
    if abs(y - round(y)) <= 0.3: continue
    approx = y - float(sum(2 * mp.re(mp.power(y, r) / r) for r in zs100)) - math.log(2 * math.pi) - 0.5 * math.log(1 - y ** -2)
    worst = max(worst, abs(psi0(y) - approx))
check_true("100 pairs: error below 0.34 away from integers (max %.3f)" % worst, worst < 0.34)

# --- zeta'/zeta(0) = log 2 pi
check("zeta'(0)/zeta(0)", float(mp.zeta(0, derivative=1) / mp.zeta(0)), math.log(2 * math.pi), 1e-12)
# --- rewrite: new worked examples, workshop and exercises
def rhsN(y, N):
    return y - float(sum(2 * mp.re(mp.power(y, r) / r) for r in zs[:N])) - math.log(2 * math.pi) - 0.5 * math.log(1 - y ** -2)
check("psi(8) = log 840", math.log(840), 6.733, 5e-4)
check("log 420", math.log(420), 6.040, 5e-4)
check("psi_0(8)", math.log(840) - 0.5 * math.log(2), 6.387, 5e-4)
check("RHS at 8 with 100 pairs", rhsN(8.0, 100), 6.344, 5e-4)
line10 = 10 - math.log(2 * math.pi) - 0.5 * math.log(0.99)
check("x - log 2pi - 1/2 log(1-x^-2) at 10", line10, 8.1671, 5e-5)
check("what the zeros supply at 10", line10 - math.log(2520), 0.3351, 5e-5)
check("10 pairs take away", line10 - rhsN(10.0, 10), 0.3803, 5e-5)
check("100 pairs take away", line10 - rhsN(10.0, 100), 0.3407, 5e-5)
def Iyt(y, T):
    f = lambda t: mp.re(mp.power(y, 1 + 1j * t) / (1 + 1j * t))
    return float(mp.quad(f, mp.linspace(-T, T, 9)) / (2 * mp.pi))
check("I(2,4)", Iyt(2, 4), 1.192, 5e-4)
check("I(1/2,4)", Iyt(0.5, 4), -0.032, 5e-4)
check("I(1,4)", Iyt(1, 4), 0.4220, 5e-5)
check("bound at y=2", 2 / (math.pi * 4 * math.log(2)), 0.230, 5e-4)
check("bound at y=1/2", 0.5 / (math.pi * 4 * math.log(2)), 0.057, 5e-4)
check("I(1,16)", math.atan(16) / math.pi, 0.4801, 5e-5)
check("ratio at T=4", 4 * math.atan(0.25), 0.980, 5e-4)
check("ratio at T=16", 16 * math.atan(1 / 16), 0.9987, 5e-5)
r1z = zs[0]
check("|rho_1|", float(abs(r1z)), 14.1436, 5e-5)
check("2/|rho_1|", 2 / float(abs(r1z)), 0.1414, 5e-5)
lamb = np.zeros(X + 1)
for p in P:
    q = int(p)
    while q <= X: lamb[q] = math.log(p); q *= int(p)
psiarr = np.cumsum(lamb)
check("psi(10^6) - 10^6", psiarr[10 ** 6] - 10 ** 6, -413.4, 0.05)
check("wave from a zero at 0.9", 2 * 1e6 ** 0.9 / abs(complex(0.9, float(mp.im(r1z)))), 35500, 100)
xs = np.arange(100, X + 1)
band = max(np.abs((psiarr[xs] - xs) / np.sqrt(xs)).max(), np.abs((psiarr[xs - 1] - xs) / np.sqrt(xs)).max())
check_true("|psi-x|/sqrt x < 1 from 10^2 to 10^7 (max %.3f)" % band, band < 1)
P100 = [int(p) for p in P if p <= 100]
t3 = sum(math.log(p) for p in P100 if p % 4 == 3); t1 = sum(math.log(p) for p in P100 if p % 4 == 1)
chi = lambda n: 0 if n % 2 == 0 else (1 if n % 4 == 1 else -1)
psichi = sum(chi(n) * lamb[n] for n in range(1, 101))
check("race at 100", t3 - t1, 4.7665, 5e-5)
check("theta(10)", math.log(210), 5.3471, 5e-5)
check("psi(100,chi)", psichi, -0.1126, 5e-5)
check("squares part", math.log(210) - math.log(2), 4.6540, 5e-5)
check_true("count: 11 and 13 primes", sum(p % 4 == 1 for p in P100) == 11 and sum(p % 4 == 3 for p in P100) == 13)
ut = np.linspace(math.log(1e3), math.log(1e7), 200001); xt = np.exp(ut).astype(np.int64)
c41 = cls[1] + cls[5]; c43 = cls[3] + cls[7]   # classes mod 8 combined into classes mod 4
check("race log-average", float(((c43[xt] - c41[xt]) / np.sqrt(xt)).mean()), 0.94, 6e-3)
# workshop
pp = [(n, lamb[n]) for n in range(2, 10 ** 4 + 1) if lamb[n] > 0]
check("prime powers up to 100", sum(1 for n, _ in pp if n <= 100), 35, 0)
ns = np.array([n for n, _ in pp], float); Ls = np.array([l for _, l in pp])
def GX(t, XX, sub=True):
    m = ns <= XX; s_ = 0.5 + 1j * t
    v = (Ls[m] * ns[m] ** (-s_)).sum()
    if sub: v -= (XX ** (1 - s_) - 1) / (1 - s_)
    return v.real
gam = [float(mp.im(z)) for z in zs[:6]]
ts = np.arange(5, 40.0001, 0.01)
for XX, tol, lo, hi in ((100, 0.07, -4.2, -3.3), (10 ** 4, 0.03, -9.0, -7.6)):
    g = np.array([GX(t, XX) for t in ts])
    mins = [(ts[i], g[i]) for i in range(1, len(ts) - 1) if g[i] < g[i - 1] and g[i] < g[i + 1] and g[i] < -0.4 * math.log(XX)]
    ok = len(mins) == 6 and all(abs(a - b) <= tol for (a, _), b in zip(mins, gam)) and all(lo <= v <= hi for _, v in mins)
    check_true("X=%d: six dips within %.2f of the ordinates (%s)" % (XX, tol, [(round(a, 2), round(v, 2)) for a, v in mins]), ok)
check("depth at gamma_1, X=100", GX(gam[0], 100), -4.0, 0.05)
check("depth at gamma_1, X=1000", GX(gam[0], 1000), -6.37, 0.01)
check("depth at gamma_1, X=10^4", GX(gam[0], 10 ** 4), -8.86, 0.01)
check("unsubtracted at t=10, X=10^4", GX(10, 10 ** 4, False), -8.57, 0.01)
gu = np.array([GX(t, 10 ** 4, False) for t in ts])
check("deepest false dip", gu.min(), -19, 0.1)
check("spacing 2 pi / log 10^4", 2 * math.pi / math.log(1e4), 0.68, 5e-3)
check("pi / log 10^4", math.pi / math.log(1e4), 0.34, 5e-3)

finish()
