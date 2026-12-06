#!/usr/bin/env python3
"""Recompute the printed numbers of Chapter 5 (ch05-short.tex): singular series, pair average, variance of psi in short intervals.

Needs about 4 GB of memory (Lambda and psi up to 10^8) and runs in a few minutes.
"""
import math, numpy as np
from scipy.integrate import quad
from common import check, check_true, finish, primes_upto

g = 0.5772156649015329
L2PI = math.log(2 * math.pi)
C2 = 0.66016181584686957392781211  # twin prime constant (Wrench); checked against a partial product below
P = primes_upto(10**7)
part = math.exp(np.sum(np.log1p(-1.0 / (P[1:].astype(float) - 1) ** 2)))
check("C2 partial product to 1e7", part, C2, 1e-7)
check("C2 (printed 0.6601...)", math.floor(C2 * 1e4) / 1e4, 0.6601, 1e-12)
check("2 C2", 2 * C2, 1.32, 5e-3)
check("(1-gamma-log 2pi)/2", (1 - g - L2PI) / 2, -0.7075, 5e-5)
check("gamma + log 2pi", g + L2PI, 2.4151, 5e-5)
check("gamma + log 2pi - 1", g + L2PI - 1, 1.415, 5e-4)
I1 = sum(quad(lambda t: (t - k) / t**2, k, k + 1)[0] for k in range(1, 20000)) + 0.5 / 20000
check("int {t}/t^2 = 1-gamma", I1, 1 - g, 1e-4)
check("I = 2 - log 2pi", 2 - L2PI, 0.1621, 5e-5)
I2 = sum(quad(lambda t: (t - k) * (1 - t + k) / t**2, k, k + 1)[0] for k in range(1, 20000)) + (1 / 6) / 20000
check("int beta(t)/t^2 numerically", I2, 2 - L2PI, 1e-5)

# ---------- table of Theorem pairexpansion ----------
HMAX = 10**5
S = np.zeros(HMAX + 1)
odd_part_factor = np.ones(HMAX + 1)
for p in primes_upto(HMAX):
    if p == 2: continue
    odd_part_factor[p::p] *= (p - 1) / (p - 2)
S[2::2] = 2 * C2 * odd_part_factor[2::2]
check("S(2) = 2 C2", S[2], 2 * C2, 1e-15)
# brute force singular series for a few h from the definition (product over p <= 10^5)
def S_def(hs, pmax=10**5):
    k = len(hs); val = 1.0
    for p in primes_upto(pmax):
        nu = len({h % p for h in hs})
        val *= (1 - nu / p) / (1 - 1 / p) ** k
    return val
for h in [2, 6, 30]:
    check(f"S(0,{h}) from definition", S_def([0, h]), S[h], 2e-5)
for H, printed in [(10**2, 1.8), (10**3, 2.6), (10**4, 9.2), (10**5, 3.0)]:
    lhs = math.fsum((H - h) * S[h] for h in range(1, H + 1))
    main = H * H / 2 - 0.5 * H * math.log(H) + 0.5 * (1 - g - L2PI) * H
    check(f"pair sum minus main terms, H={H}", lhs - main, printed, 0.05)
    if H == 10**5:
        check("left side at H=1e5 (about 5e9)", lhs / 1e9, 5.0, 0.01)
        check("third term at 1e5", -0.5 * (1 - g - L2PI) * H, 70755, 1)
check("two thirds at H = X^(1/3)", 1 - 1 / 3, 2 / 3, 1e-15)

# ---------- Exercises ----------
check("b_5 for (0,2,6)", (1 - 3 / 5) / (1 - 1 / 5) ** 3, 50 / 64, 1e-15)
check("4 * 9/8", 4 * 9 / 8, 4.5, 0)
check("log 21", math.log(21), 3.045, 5e-4)
check("log 1e9", math.log(1e9), 20.72, 5e-3)
check("ratio with 2.415", 1 - (math.log(21) + g + L2PI) / math.log(1e9), 0.737, 5e-4)
check("ratio with 1.415", 1 - (math.log(21) + g + L2PI - 1) / math.log(1e9), 0.785, 5e-4)
check("0.785 * 1.01", 0.785 * 1.01, 0.79, 5e-3)
check("0.785 lambda with log X=20.7", 1 - (math.log(21) + 1.415) / 20.7, 0.785, 5e-4)
check("0.785 * 1.01", 0.785 * 1.01, 0.79, 5e-3)
check("1 - 1 + 1/2", 0.5, 0.5, 0)
check("1 - 1 + 1/2 - 1/6", 1 - 1 + 0.5 - 1 / 6, 0.333, 5e-4)
check("e^-1", math.exp(-1), 0.368, 5e-4)
check("log 1e8", math.log(1e8), 18.4, 0.05)

# ---------- opening: a million intervals of length 21 starting at 10^9 ----------
lo = 10**9; n_int = 10**6; L = 21
seg = np.ones(L * n_int + 1, dtype=bool)
for p in primes_upto(int(math.isqrt(lo + L * n_int)) + 1):
    st = ((lo + 1 + p - 1) // p) * p
    seg[st - (lo + 1)::p] = False
counts = seg[:L * n_int].reshape(n_int, L).sum(axis=1)
check("mean count near 1e9 (V6 Fig 10.7)", counts.mean(), 1.013, 5e-4)
check("variance of the count near 1e9", counts.var(), 0.79, 5e-3)

# ---------- V(X,H) at X = 10^8 ----------
X = 10**8; HM = 10**4
N = X + HM + 1
sieve = np.ones(N + 1, dtype=bool); sieve[:2] = False
for p in range(2, int(N ** 0.5) + 1):
    if sieve[p]: sieve[p * p::p] = False
Lam = np.zeros(N + 1)
pr = np.nonzero(sieve)[0]
Lam[pr] = np.log(pr)
del sieve
for p in pr[pr <= int(N ** 0.5) + 1]:
    q = p * p
    while q <= N:
        Lam[q] = math.log(p); q *= p
psi = np.cumsum(Lam); del Lam
def V(H, a=1, b=X):
    n = np.arange(a, b + 1)
    th = psi[n + H] - psi[n] - H
    return float(np.dot(th, th)) / (b - a + 1)
def pred(H, XX, const=g + L2PI):
    return H * math.log(XX / H) - const * H
v100, v1000 = V(100), V(1000)
check("V(1e8,100)", v100, 1142.8, 0.05)
check("prediction H=100", pred(100, X), 1140.0, 0.05)
check("Cramer H=100", 100 * math.log(X), 1842.1, 0.05)
check("V(1e8,1000)", v1000, 9076.5, 0.05)
check("prediction H=1000", pred(1000, X), 9097.8, 0.05)
check("Cramer H=1000", 1000 * math.log(X), 18420.7, 0.05)
# the remark: window ]0.9e8, 1e8]
vw = V(100, 9 * 10**7 + 1, X)
check("window variance H=100", vw, 1237.8, 0.05)
check("formula 1.415 at X=0.95e8", pred(100, 0.95e8, g + L2PI - 1), 1234.9, 0.05)
check("formula 2.415 at X=0.95e8", pred(100, 0.95e8), 1134.9, 0.05)
# the figure: relative deviation up to 3000, and near 1e4
devs = {}
for H in [10, 20, 30, 50, 100, 200, 300, 500, 1000, 2000, 3000, 5000, 10000]:
    devs[H] = abs(V(H) / pred(H, X) - 1)
    print(f"   H={H}: V/H={V(H)/H:.3f}, prediction {pred(H, X)/H:.3f}, rel dev {devs[H]*100:.2f}%")
check_true("within 1% up to H=3000", max(d for H, d in devs.items() if H <= 3000) <= 0.01)
check("deviation at H=1e4 (1.6%)", devs[10000] * 100, 1.6, 0.1)
# ---------- the worked examples, workshop, figures and new exercises ----------
import itertools
NN = 2*10**6 + 20
sv = np.ones(NN+1, dtype=bool); sv[:2] = False
for p in range(2, int(NN**0.5)+1):
    if sv[p]: sv[p*p::p] = False
isp = sv
# opening: ten windows of length 14 after 10^6
ten = [int(isp[10**6+14*i+1:10**6+14*i+15].sum()) for i in range(10)]
check_true(f"ten windows {ten}", ten == [1,0,3,0,0,1,0,1,2,1])
for j, pr in enumerate([3.7, 3.7, 1.8, 0.6]):
    check(f"10 * Poisson(1) at {j}", 10*math.exp(-1)/math.factorial(j), pr, 0.05)
# twins
pi6 = int(isp[:10**6].sum()); check("pi(1e6)", pi6, 78498, 0)
tw = int(np.sum(isp[:10**6-2] & isp[2:10**6])); check("twin pairs below 1e6", tw, 8169, 0)
Itw = quad(lambda t: 1/math.log(t)**2, 2, 1e6, limit=200)[0]; check("int dt/log^2", Itw, 6247, 0.5)
check("8169/6247", 8169/6247, 1.31, 5e-3)
P = primes_upto(10**6)
def Sz(hs, z):
    k = len(hs); v = 1.0
    for p in P[P <= z]:
        nu = len({h % p for h in hs}); v *= (1-nu/p)/(1-1/p)**k
    return v
for z, pr in [(10,1.3672),(100,1.3228),(1000,1.3205),(10**4,1.3203),(10**6,1.3203)]:
    check(f"S_z(0,2) z={z}", Sz([0,2], z), pr, 5e-5)
check("S_3(0,2)", Sz([0,2],3), 1.5, 1e-12)
for z, pr in [(10,3.1901),(100,2.8741),(1000,2.8593),(10**4,2.8583),(10**6,2.8582)]:
    check(f"S_z(0,2,6) z={z}", Sz([0,2,6], z), pr, 5e-5)
S026 = Sz([0,2,6], 10**6)
tr = int(np.sum(isp[:10**6] & isp[2:10**6+2] & isp[6:10**6+6])); check("triples p,p+2,p+6 below 1e6", tr, 1393, 0)
tr2 = int(np.sum(isp[:10**6] & isp[4:10**6+4] & isp[6:10**6+6])); check("triples p,p+4,p+6 below 1e6", tr2, 1444, 0)
I3 = quad(lambda t: 1/math.log(t)**3, 2, 1e6, limit=200)[0]; check("conjectured triple count", S026*I3, 1446, 0.5)
# singular series of a pair, and the H=10, H=14 sums
def Spair(h):
    if h % 2: return 0.0
    v = 2*C2; m = h
    for p in range(3, h+1):
        if all(p % q for q in range(2, int(p**0.5)+1)) and h % p == 0: v *= (p-1)/(p-2)
    return v
s10 = sum((10-h)*Spair(h) for h in range(1, 11)); check("weighted sum H=10", s10, 31.69, 5e-3)
check("2C2*24", 2*C2*24, 31.69, 5e-3)
check("50-5log10-7.08 prediction", 50-5*math.log(10)+0.5*(1-g-L2PI)*10, 31.41, 5e-3)
s14 = sum(Spair(h2-h1) for h1 in range(1,15) for h2 in range(h1+1,15)); check("pair sum in [1,14]", s14, 70.4, 0.05)
check("prediction 98-7log14-0.7075*14", 98-7*math.log(14)+0.5*(1-g-L2PI)*14, 69.6, 0.05)
check("70.4/91", s14/91, 0.77, 5e-3)
# k-set sums of S over subsets of [1,14]: exact factors for p<=13, tail for p>13
Pt = primes_upto(10**7).astype(float)
def tail(k):
    q = Pt[Pt > 13]
    return math.exp(np.sum(np.log1p(-k/q) - k*np.log1p(-1/q)))
def Sset(hs):
    k = len(hs); v = 1.0
    for p in [2,3,5,7,11,13]:
        nu = len({h % p for h in hs}); v *= (1-nu/p)/(1-1/p)**k
    return v*tails[k]
tails = {k: tail(k) for k in range(1, 7)}
sums = {k: sum(Sset(c) for c in itertools.combinations(range(1,15), k)) for k in range(1, 6)}
check("sum S over pairs (k-set route)", sums[2], 70.4, 0.05)
check("sum S over 3-sets", sums[3], 154.3, 0.05)
check("sum S over 4-sets", sums[4], 141.1, 0.05)
check("average S over triples", sums[3]/math.comb(14,3), 0.42, 5e-3)
# a million windows ]n,n+14], 10^6 < n <= 2*10^6
c = np.cumsum(isp.astype(np.int64))
n = np.arange(10**6+1, 2*10**6+1)
cnt = c[n+14] - c[n]
check("mean count", cnt.mean(), 0.986, 5e-4)
for j, pr in enumerate([0.314, 0.433, 0.209, 0.041, 0.003]):
    check(f"proportion {j}", np.mean(cnt == j), pr, 5e-4)
lam = cnt.mean()
for j, pr in enumerate([0.373, 0.368, 0.181, 0.060, 0.015]):
    check(f"Poisson {j}", math.exp(-lam)*lam**j/math.factorial(j), pr, 5e-4)
check("variance of window count", cnt.var(), 0.717, 5e-4)
Smeas = {k: float(np.mean([math.comb(int(x), k) for x in cnt])) for k in range(1, 5)}
for k, pr, tol in [(1,0.986,5e-4),(2,0.351,5e-4),(3,0.0548,5e-5),(4,0.0038,5e-5)]:
    check(f"measured S_{k}", Smeas[k], pr, tol)
# coins
ml = np.mean(np.log(np.arange(10**6+1, 2*10**6+15)))
check("mean log n", ml, 14.20, 5e-3)
check("(1-1/14.2)^14", (1-1/14.20)**14, 0.360, 5e-4)
check("(1-2/14.2)^7", (1-2/14.20)**7, 0.346, 5e-4)
# predicted moments: E 1/(log m)^k over m in ]10^6, 2*10^6+14]
pm = {k: sums[k]*float(np.mean(1/np.log(n.astype(float)+7)**k)) for k in range(1,6)}
pm[1] = 14*float(np.mean(1/np.log(n.astype(float)+7)))
print("   predicted moments", pm)
for k, pr, tol in [(1,0.986,2e-3),(2,0.349,5e-4),(3,0.0539,5e-5),(4,0.0035,5e-5),(5,0.00007,5e-6)]:
    check(f"predicted S_{k}", pm[k], pr, tol)
for k, pr, tol in [(2,0.486,5e-4),(3,0.160,5e-4),(4,0.039,5e-4)]:
    check(f"Poisson moment {k}", lam**k/math.factorial(k), pr, tol)
# Bonferroni partial sums with the printed moments
Sp = [1, 0.986, 0.349, 0.0539, 0.0035, 0.00007]
ps = np.cumsum([(-1)**j*Sp[j] for j in range(6)])
for v, pr, tol in zip(ps, [1, 0.014, 0.363, 0.309, 0.313, 0.313], [0,5e-4,5e-4,5e-4,5e-4,5e-4]):
    check("Bonferroni m=0 partial sum", v, pr, tol)
check("e^-0.986", math.exp(-0.986), 0.373, 5e-4)
ps1 = np.cumsum([(-1)**(j-1)*j*Sp[j] for j in range(1,6)])
for v, pr, tol in zip(ps1, [0.986, 0.288, 0.450, 0.436, 0.436], [5e-4,5e-4,5e-4,5e-4,5e-4]):
    check("Bonferroni m=1 partial sum", v, pr, tol)
check("lambda e^-lambda", 0.986*math.exp(-0.986), 0.368, 5e-4)
# exercise: C2 partial product over 3<=p<=29
pp = math.prod(1-1/(p-1)**2 for p in [3,5,7,11,13,17,19,23,29])
check("C2 partial product to 29", pp, 0.6651, 5e-5)
check("tail after 29", C2/pp, 0.9925, 5e-5)
# exercise poissonmoments (c)
check("2*0.3515+0.9861-0.9861^2", 2*0.3515+0.9861-0.9861**2, 0.717, 5e-4)
check("measured S_1 to 4 digits", Smeas[1], 0.9861, 5e-5)
check("measured S_2 to 4 digits", Smeas[2], 0.3515, 5e-5)
check("0.717/0.986", 0.717/0.986, 0.727, 5e-4)
check("0.79/1.013", 0.79/1.013, 0.78, 5e-3)
# figure of the arches
beta = lambda t: (t-math.floor(t))*(1-t+math.floor(t))
for y, pr, pri in [(12, 1.16, 1.95), (1000, 161.5, 162.1)]:
    check(f"arch sum y={y}", sum(beta(y/m) for m in range(1, y+1)), pr, 5e-3 if y==12 else 0.05)
    check(f"I*y, y={y}", (2-L2PI)*y, pri, 5e-3 if y==12 else 0.05)
check_true("six of 12/m are integers", sum(1 for m in range(1,13) if 12 % m == 0) == 6)
# bridge: integers up to 100 with no prime factor below 10
check("coins 2,3,5,7 on 100", 100*0.5*2/3*4/5*6/7, 22.9, 0.05)
check("rough count up to 100", sum(1 for m in range(1,101) if all(m % p for p in [2,3,5,7])), 22, 0)
check("b5 grid average", (5*5/4+20*15/16)/25, 1, 1e-15)
finish()
