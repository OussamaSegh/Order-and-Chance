"""Chapter 10 (ergodic theory): check every printed number."""
import math
from mpmath import mp, mpf, log, pi, nsum, inf, quad, khinchin, e as E, sqrt
from common import check, check_true, finish
mp.dps = 30

# Gauss measure of cylinder a1=k
for k in [1, 2, 5]:
    g = math.log2(1 + 1 / k) - math.log2(1 + 1 / (k + 1))
    check("gamma(a1=%d)" % k, g, math.log2(1 + 1 / (k * (k + 2))), 1e-15)
# Khinchin's constant
# the slowly convergent product: sum to 10^5, then the tail sum log k/(k^2 log 2) by an integral
N = 10 ** 5
S = sum(math.log(k) * math.log1p(1 / (k * (k + 2))) for k in range(1, N))
S += float(quad(lambda t: log(t) / t ** 2, [N - 0.5, inf]))
K = math.exp(S / math.log(2))
check("Khinchin K (truncated 2.68545...)", K, 2.685452, 2e-6)
check("mpmath khinchin agrees", float(khinchin), K, 2e-6)
# Levy constant
L = pi ** 2 / (12 * log(2))
check_true("Levy 1.18656... (%.8f)" % float(L), str(float(L)).startswith("1.18656"))
I = quad(lambda x: -log(x) / ((1 + x) * log(2)), [0, 1])
check("int -log x dgamma", float(I), float(L), 1e-20)
check("int x^j log(1/x)", float(quad(lambda x: x ** 3 * -log(x), [0, 1])), 1 / 16, 1e-20)
check("golden log phi", float(log((1 + sqrt(5)) / 2)), 0.4812, 5e-5)
check("2L", float(2 * L), 2.373, 5e-4)
check("e^{2L}", float(mp.exp(2 * L)), 10.73, 0.005)
check("e^{2.37}~10.7", math.exp(2.37), 10.7, 0.05)

# continued fraction of e-2
x = E - 2; digs = []
for _ in range(8):
    x = 1 / x; a = int(mp.floor(x)); digs.append(a); x -= a
check_true("e-2 = [0;1,2,1,1,4,1,1,6,...] (%s)" % digs, digs == [1, 2, 1, 1, 4, 1, 1, 6])

# HH: mean return 4 (Kac), first occurrence 6
check("Kac 1/mu(A)", 1 / 0.25, 4, 0)
check("HH from scratch (2+4)", 2 + 4, 6, 0)  # Volume 4 monkey formula: 2^1+2^2
# rotation: lambda(A cap (A - t)) = 1/2 - |t| for |t|<=1/2
check("overlap at shift 1/8", 0.5 - 0.125, 0.375, 0)
# bounded distortion: q_n/(q_n+q_{n-1}) >= 1/2
# Cantor-type base-3 set has density 0: count up to 3^m is 2^m
check_true("density of {0,1}-digit base-3 integers -> 0", 2 ** 20 / 3 ** 20 < 1e-3)
# gas: 2^-N
# ---- numbers added in the Volume 1 style rewrite ----
import itertools
from fractions import Fraction as Fr
# opening: continued fraction digits of pi
mp.dps = 2100
x = pi - 3; dig = []
for _ in range(1000):
    x = 1 / x; a = int(mp.floor(x)); dig.append(a); x -= a
mp.dps = 30
check_true("pi = [3;7,15,1,292,1,1,1,2,1,3,...]", dig[:10] == [7, 15, 1, 292, 1, 1, 1, 2, 1, 3])
check("ones among 1000 digits of pi", dig.count(1), 413, 0)
check("twos among 1000 digits of pi", dig.count(2), 178, 0)
check("geometric mean of 1000 digits", math.exp(sum(math.log(a) for a in dig) / 1000), 2.663, 5e-4)
check("Gauss freq k=1", math.log2(1 + 1 / 3), 0.415, 5e-4)
check("Gauss freq k=2", math.log2(1 + 1 / 8), 0.170, 5e-4)
# measure-preserving examples
check("D^-1[0.2,0.5) length", (0.25 - 0.1) + (0.75 - 0.6), 0.3, 1e-12)
check("two-coin space average", 0.5 * 1 + 0.5 * 0.5, 0.75, 0)
# weather chain: rain->sun 0.3, sun->rain 0.1
piR = 0.1 / (0.1 + 0.3)
check("long-run rain share", piR, 0.25, 1e-15)
check("mean return to rain", 0.7 * 1 + 0.3 * (1 + 1 / 0.1), 4, 1e-12)
check("mean return to sun (exercise)", 0.9 + 0.1 * (1 + 1 / 0.3), 4 / 3, 1e-12)
check("gas 2^100 ~ 10^30", math.log10(2 ** 100), 30.1, 0.05)
# binary digits of 1/7
b = [(Fr(1, 7) * 2 ** (k + 1)) // 1 % 2 for k in range(300)]
check("ones in 1/7", sum(b) / 300, 1 / 3, 1e-12)
# doubling overlaps with A=[0,1/3)
def dov(n):
    w = Fr(1, 3) / 2 ** n
    return sum(min(Fr(k, 2 ** n) + w, Fr(1, 3)) - Fr(k, 2 ** n) for k in range(2 ** n) if Fr(k, 2 ** n) < Fr(1, 3))
check_true("doubling overlaps 1/3,1/6,1/6,1/8,1/8", [dov(n) for n in range(5)] == [Fr(1, 3), Fr(1, 6), Fr(1, 6), Fr(1, 8), Fr(1, 8)])
check("doubling overlap n=12 near 1/9", float(dov(12)), 1 / 9, 1e-3)
# Gauss map and length
terms = [math.log2(1 + 1 / k) - math.log2(1 + 1 / (k + 0.5)) for k in (1, 2, 3)]
check_true("Gauss-weighted terms 0.2630,0.0995,0.0525", [round(t, 4) for t in terms] == [0.2630, 0.0995, 0.0525])
check("Lebesgue G^-1[0,1/2)", float(nsum(lambda k: 1 / k - 1 / (k + 0.5), [1, inf])), 2 - 2 * math.log(2), 1e-12)
check("2-2log2", 2 - 2 * math.log(2), 0.6137, 5e-5)
check("log2 3/2", math.log2(1.5), 0.5850, 5e-5)
check("gamma(a1=1)=gamma(a1>=3)", math.log2(2) - math.log2(1.5), math.log2(4 / 3), 1e-15)
# triple returns for the golden rotation, A=[0,0.1)
al = (math.sqrt(5) - 1) / 2
dist = lambda t: min(t % 1, 1 - t % 1)
check_true("||n alpha|| >= 0.0557 for n<=12", min(dist(n * al) for n in range(1, 13)) > 0.0557 - 5e-5)
check("||13 alpha||", dist(13 * al), 0.0344, 5e-5)
check("triple-return measure n=13", 0.1 - 2 * dist(13 * al), 0.0311, 5e-5)
check("average triple return", 2 * (0.1 * 0.05 - 0.05 ** 2), 0.005, 1e-15)
# rotation overlap average 1/2 - 1/4
check("int (1/2-||t||)", float(quad(lambda t: 0.5 - min(t, 1 - t), [0, 0.5, 1])), 0.25, 1e-12)
# workshop: r(N)
def apfree(S):
    s = set(S)
    return not any(2 * b - a in s for a, b in itertools.combinations(S, 2))
def r(n):
    best = 0
    def rec(i, S, Ss):
        nonlocal best
        if len(S) + (n - i) <= best: return
        if i == n: best = len(S); return
        if not any((2 * b - i) in Ss and 2 * b - i < b for b in S):
            S.append(i); Ss.add(i); rec(i + 1, S, Ss); S.pop(); Ss.discard(i)
        rec(i + 1, S, Ss)
    rec(0, [], set())
    return best
tab = {N: r(N) for N in (5, 9, 13, 14, 20, 27)}
check_true("r(N) table %s" % tab, tab == {5: 4, 9: 5, 13: 7, 14: 8, 20: 9, 27: 11})
check_true("{0,1,3,7,8} progression-free", apfree((0, 1, 3, 7, 8)))
greedy = [];
for m in range(27):
    if apfree(tuple(greedy + [m])): greedy.append(m)
check_true("greedy = base-3 set below 27", greedy == [m for m in range(27) if '2' not in __import__('numpy').base_repr(m, 3)] and len(greedy) == 8)
# Kac in the two-coin system
check("E[tau|x0=1]", 2 / 3 * 1 + 1 / 3 * 2, 4 / 3, 1e-15)
check("int_{x0=0} tau", 0.25 * 2, 0.5, 0)

# period-4 word 1100: average of nu(A & T^-n A & T^-2n A), n=1..4
w = [1, 1, 0, 0]
vals = [Fr(sum(w[i] * w[(i + n) % 4] * w[(i + 2 * n) % 4] for i in range(4)), 4) for n in range(1, 5)]
check_true("cylinders: average 1/8 = nu(A)^3", sum(vals) / 4 == Fr(1, 8) == Fr(1, 2) ** 3)

finish()
