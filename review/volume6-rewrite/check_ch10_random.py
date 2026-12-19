"""Number checks for Volume 6, Chapter 10 (random models of the primes)."""
import math
import numpy as np
import sympy
from common import GAMMA, primes_upto, check, check_true, finish

# Lemma oneminus
check("4(log 2 - 1/2)", 4 * (math.log(2) - 0.5), 0.77, 5e-3)

# Record gaps (Figure fig:gaps): consecutive primes and ratios g/log^2 p
for p, g, printed in ((4302407359, 354, 0.72), (1693182318746371, 1132, 0.92),
                      (1425172824437699411, 1476, 0.84)):
    check_true(f"{p} and {p}+{g} are consecutive primes",
               sympy.isprime(p) and sympy.nextprime(p) == p + g)
    check(f"ratio g/log^2 p for gap {g}", g / math.log(p) ** 2, printed, 5e-3)
check("Granville 2e^-gamma", 2 * math.exp(-GAMMA), 1.1229, 5e-5)

# Singular series
P = primes_upto(10 ** 7)
pf = P[1:].astype(np.float64)
C2 = float(np.prod(pf * (pf - 2) / (pf - 1) ** 2))
check("2C_2 (primes to 10^7)", 2 * C2, 1.3203, 5e-5)
check("C_2", C2, 0.66, 5e-3)
def S(d, C2=C2):
    if d % 2: return 0.0
    r = 2 * C2
    for p in sympy.primefactors(d):
        if p > 2: r *= (p - 1) / (p - 2)
    return r
check("S({0,6})", S(6), 2.64, 5e-3)
check("S({0,30})", S(30), 3.52, 5e-3)

# Gallagher sums: sum_{d<=h} S({0,d}) - h
H = 10 ** 5
fac = np.ones(H + 1)
for p in P[1:]:
    if p > H: break
    fac[p::p] *= (p - 1) / (p - 2)
Sd = np.zeros(H + 1); Sd[2::2] = 2 * C2 * fac[2::2]
cs = np.cumsum(Sd)
for e, printed in ((2, -2.8), (3, -3.9), (4, -4.9), (5, -6.2)):
    h = 10 ** e
    check(f"Gallagher sum minus h at h=10^{e}", cs[h] - h, printed, 0.05)
    print(f"      (-1/2 log h = {-0.5*math.log(h):.2f})")

# Twins and sexy pairs below 10^7
s = np.zeros(10 ** 7 + 7, dtype=bool); s[P] = True
tw = int(np.sum(s[P[P <= 10 ** 7 - 2] + 2]))
check("twin pairs (p, p+2), p+2 <= 10^7", tw, 58980, 0)
sx = int(np.sum(s[P + 6]))
check("pairs (p, p+6), p <= 10^7", sx, 117207, 0)
check("ratio sexy/twins", sx / tw, 1.99, 5e-3)
n = np.arange(3, 10 ** 7 + 1, dtype=np.float64)
model = float(np.sum(1 / (np.log(n) * np.log(n + 2))))
check("Cramer model twins below 10^7", model, 44500, 300)

# Poisson figure: ]10^9, 10^9 + 21*10^6], blocks of 21
A, L = 10 ** 9, 21 * 10 ** 6
seg = np.ones(L, dtype=bool)            # seg[i] <-> A+1+i
for p in primes_upto(int(math.isqrt(A + L)) + 1):
    p = int(p); start = (-(A + 1)) % p
    seg[start::p] = False
cnt = seg.reshape(-1, 21).sum(axis=1)
check("number of blocks", len(cnt), 10 ** 6, 0)
check("mean count per block", cnt.mean(), 1.013, 5e-4)
check("variance of count per block", cnt.var(), 0.79, 5e-3)
check("log 10^9", math.log(1e9), 20.7, 0.05)
c = GAMMA + math.log(2 * math.pi) - 1
check("gamma + log 2pi - 1", c, 1.415, 5e-4)
check("Montgomery-Soundararajan variance", 1.013 * (1 - (math.log(21) + 1.415) / 20.7), 0.79, 5e-3)
print("   empty blocks: data %.4f, Poisson %.4f" % ((cnt == 0).mean(), math.exp(-cnt.mean())))

# Hawkins recursion: 1/q_n - log n
q, inv = 1.0, 1.0
N = 10 ** 7
for k in range(2, N):
    inv += 1 / (k - q); q = 1 / inv
check("Hawkins limit 1/q_n - log n (n=10^7)", inv - math.log(N), 1.2400, 5e-4)

# Last digit of the next prime, after a prime ending in 1, 7 <= p < 10^8
Q = primes_upto(10 ** 8)
Q = Q[Q >= 7]
a, b = Q[:-1], Q[1:]
m = (a % 10 == 1) & (b < 10 ** 8)
nxt = b[m] % 10
tot = m.sum()
for dgt, printed in ((1, 17.7), (3, 30.4), (7, 31.0), (9, 20.9)):
    check(f"frequency 1 -> {dgt} (%)", 100 * np.mean(nxt == dgt), printed, 0.05)
qq = 2.5 / np.log(a[m].astype(np.float64))
den = 1 - (1 - qq) ** 4
for j, dgt, printed in ((1, 3, 31.1), (2, 7, 26.6), (3, 9, 22.8), (4, 1, 19.5)):
    check(f"model 1 -> {dgt} (%)", 100 * np.mean(qq * (1 - qq) ** (j - 1) / den), printed, 0.05)
# ---- numbers added in the rewrite
import mpmath
check("sum_{n=3}^{30} 1/log n", sum(1/math.log(k) for k in range(3, 31)), 11.48, 5e-3)
check("sum_{n=3}^{100} 1/log n", sum(1/math.log(k) for k in range(3, 101)), 28.5, 0.05)
rng = np.random.default_rng(1); u = rng.random(101)
Cm = [k for k in range(3, 101) if u[k] < 1/math.log(k)]
check("strip: Cramer primes in one outcome", len(Cm), 30, 0)
check("strip: even ones", sum(1 for c in Cm if c % 2 == 0), 13, 0)
check_true("strip: consecutive pairs 4,18,27,54", [c for c in Cm if c+1 in Cm] == [4, 18, 27, 54])
nn = np.arange(1e9+1, 1e9+101); check("model: 100 empty after 1e9", np.prod(1-1/np.log(nn)), 0.0071, 5e-5)
check("e^{-100/20.7}", math.exp(-100/math.log(1e9)), 0.0080, 5e-5)
nn = np.arange(1e9+1, 1e9+22); check("model: 21 empty", np.prod(1-1/np.log(nn)), 0.354, 5e-4)
check("data: empty blocks of 21", (cnt == 0).mean(), 0.317, 5e-4)
N6 = 10**6; m6 = np.arange(3, N6+1, dtype=np.float64); p6 = 1/np.log(m6)
check("E pi_C(10^6)", p6.sum(), 78625.9, 0.05)
check("Li(10^6) from 2", float(mpmath.li(N6) - mpmath.li(2)), 78626.5, 0.05)
check("pi(10^6)", int(sympy.primepi(N6)), 78498, 0)
check("sd at 10^6", math.sqrt(np.sum(p6*(1-p6))), 269, 0.5)
check("band at 10^6", math.sqrt(N6*math.log(N6)), 3717, 0.5)
check("band at 10^7", math.sqrt(1e7*math.log(1e7)), 12700, 10)
check("log 10^6", math.log(1e6), 13.816, 5e-4)
check("128.5/3717", 128.5/3717, 0.035, 5e-4)
check("pi(10^9)", int(sympy.primepi(10**9)), 50847534, 0)
check("20.7 log(5.08e7)", math.log(1e9)*math.log(50847534), 368, 0.5)
check("log(5.08e7)", math.log(50847534), 17.74, 5e-3)
check("log^2 10^9", math.log(1e9)**2, 429, 0.5)
check_true("gap 282 after 436273009", sympy.isprime(436273009) and sympy.nextprime(436273009) == 436273009 + 282)
Q9 = primes_upto(10**9)
check("max gap below 10^9", int(np.max(np.diff(Q9))), 282, 0)
# S_A({0,2})
def SA(A):
    r = 1.0
    for pp in sympy.primerange(2, A+1):
        nu = len({0 % pp, 2 % pp}); r *= (1 - nu/pp)/(1 - 1/pp)**2
    return r
for A, printed in ((2, 2.0), (3, 1.5), (5, 1.40625), (7, 1.3671875)):
    check(f"S_A twins A={A}", SA(A), printed, 1e-9)
# triples {0,2,6}
s9 = np.zeros(10**7 + 10, dtype=bool); s9[Q9[Q9 <= 10**7 + 8]] = True
Q7 = Q9[Q9 <= 10**7]
check("triples p,p+2,p+6 to 10^7", int(np.sum(s9[Q7+2] & s9[Q7+6])), 8543, 0)
check("triples p,p+4,p+6 to 10^7", int(np.sum(s9[Q7+4] & s9[Q7+6])), 8677, 0)
check_true("triples below 100", [int(q) for q in Q9[Q9 <= 100] if s9[q+2] and s9[q+6]] == [5, 11, 17, 41])
check_true("{0,4,6} below 100", [int(q) for q in Q9[Q9 <= 100] if s9[q+4] and s9[q+6]] == [7, 13, 37, 67, 97])
pp5 = P[(P >= 5)].astype(np.float64)
prod5 = float(np.prod(pp5**2*(pp5-3)/(pp5-1)**3))
check("prod_{p>=5} p^2(p-3)/(p-1)^3", prod5, 0.6352, 5e-5)
check("S({0,2,6})", 4.5*prod5, 2.858, 5e-4)
I7 = float(mpmath.quad(lambda t: 1/mpmath.log(t)**3, [2, 10**7]))
check("int_2^1e7 dt/log^3 t", I7, 3006, 0.5)
check("HL prediction triples", 4.5*prod5*I7, 8591, 0.5)
# gap histogram near 1e9
A9, L9 = 10**9, 10**7
seg = np.ones(L9 + 200, dtype=bool)
for pp in primes_upto(int(math.isqrt(A9 + L9 + 200)) + 1):
    pp = int(pp); seg[(-(A9 + 1)) % pp::pp] = False
QQ = A9 + 1 + np.nonzero(seg)[0]
gg = np.diff(QQ)[:int(np.sum(QQ <= A9 + L9))]
# one gap after each prime p in (10^9, 10^9+10^7]; the last gap, 1009999999 -> 1010000011, ends outside
# (gaps with both ends inside the interval: 482448)
check("number of gaps in histogram (one per prime in the interval)", len(gg), 482449, 0)
check("gaps with both ends inside", len(gg) - 1, 482448, 0)
check_true("last prime and its successor", int(QQ[len(gg)-1]) == 1009999999 and int(QQ[len(gg)]) == 1010000011)
check("gap 6 / gap 2", np.mean(gg == 6)/np.mean(gg == 2), 1.79, 5e-3)
# bridge to chapter 11: |sum e(sqrt2 n^2)|, n<=10^6
S2 = int(mpmath.floor(mpmath.sqrt(2)*10**30)); k = np.arange(1, 10**6+1, dtype=object)
fr = np.array([((int(j)*int(j)*S2) % 10**30)/1e30 for j in range(1, 10**6+1)])
check("|sum_{n<=1e6} e(sqrt2 n^2)|", abs(np.exp(2j*np.pi*fr).sum()), 853, 0.5)
# empty-block caption numbers unchanged; mission count difference
check("8677/8543 - 1", 8677/8543 - 1, 0.016, 5e-4)
finish()
