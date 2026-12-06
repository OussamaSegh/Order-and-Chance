"""Volume 11, Chapter 2 (Laws of large numbers): the St Petersburg tail bounds and truncated moments, Etemadi's tail sum,
the Pareto mean, the laws of Exercises ex:feller and ex:seriesiid, and a simulation of Feller's theorem."""
import math
import numpy as np
from scipy import integrate
from common import check, check_true, finish

# St Petersburg: P(X >= 2^j) = 2^{1-j}; P(X > x) <= 2/x; P(X > x) >= 1/(2x) for x >= 2
def tail(x):  # P(X > x) = sum_{j: 2^j > x} 2^{-j}
    j = math.floor(math.log2(x)) + 1
    return 2.0 ** (1 - j)
xs = np.exp(np.linspace(math.log(2), math.log(1e9), 20000))
check_true("St Petersburg: 1/(2x) <= P(X>x) <= 2/x for 2 <= x <= 1e9", all(1 / (2 * x) <= tail(x) <= 2 / x for x in xs))
for b in [10.0, 1e3, 1e6, 1e9]:
    s2 = sum(2 ** j for j in range(1, 80) if 2 ** j <= b)
    check_true(f"E[X^2 1(X<=b)] <= 2b at b={b:g}", s2 <= 2 * b)
# Etemadi: sum_{k >= y, k >= 1} k^{-2} <= 2/y for y >= 1
check_true("sum_{k>=y} k^-2 <= 2/y on [1, 200]", all(sum(1 / k ** 2 for k in range(math.ceil(y), 20000)) + 1 / 20000 <= 2 / y for y in np.linspace(1, 200, 2000)))
# Pareto P(X>x) = x^{-3/2}: mean 3
check("Pareto mean", 1 + integrate.quad(lambda x: x ** -1.5, 1, np.inf)[0], 3.0, 1e-9)
# ex:feller (b): P(|X|>e) = 1
check("ex:feller law at x=e", math.e / (math.e * math.log(math.e)), 1.0, 1e-15)
# ex:seriesiid (b): E Y = 2e
# substitute y = e^u: int_t^oo e dy/(y log^2 y) = int_{log t}^oo e du/u^2
check("ex:seriesiid E Y", math.e + integrate.quad(lambda u: math.e / u ** 2, 1, np.inf)[0], 2 * math.e, 1e-9)
check("ex:seriesiid tail integral from t: e/log t (t=100)", integrate.quad(lambda u: math.e / u ** 2, math.log(100), np.inf)[0], math.e / math.log(100), 1e-9)
# Feller's theorem by simulation: S_n/(n log2 n) at n = 10^6, median over 200 players, close to 1
rng = np.random.default_rng(11)
n = 10 ** 6
ratios = []
for _ in range(200):
    j = rng.geometric(0.5, size=n)
    ratios.append(np.sum(2.0 ** j) / (n * math.log2(n)))
check("St Petersburg median S_n/(n log2 n), n=1e6 (convergence is slow: (log2 log2 n)/log2 n correction)", float(np.median(ratios)), 1.0, 0.25)

# ---- numbers added in the Volume 1 style rewrite ----
from fractions import Fraction as F
from scipy import stats
# worked example: a hundred rolls of a die
var1 = F(sum(k*k for k in range(1,7)),6) - F(7,2)**2
check_true("die: variance 35/12", var1 == F(35,12))
check("die: Chebyshev bound 35/300", float(var1/100/F(1,4)), 0.117, 5e-4)
p = np.zeros(601); p[0] = 1.0
for _ in range(100):
    q = np.zeros(601)
    for f in range(1,7): q[f:] += p[:601-f]/6
    p = q
tot = np.arange(601)
check("die: exact P(|mean-3.5|>=0.5)", float(p[np.abs(tot-350) >= 50].sum()), 0.0036, 5e-5)
# worked example: one prize cut at 16
check_true("cut16: mean 4, second moment 30, tail 1/16",
           sum(F(2**j,2**j) for j in range(1,5)) == 4 and sum(2**j for j in range(1,5)) == 30
           and 1 - sum(F(1,2**j) for j in range(1,5)) == F(1,16))
check("cutoff b_n=n: 1-e^-1", 1 - math.exp(-1), 0.632, 5e-4)
# worked example: Feller's recipe at n=1024 and n=2^20
for m, A, B, C in [(10, 1/8, 0.160, 1.3), (20, 1/16, 0.080, 1.2)]:
    n = 2**m; b = n*m; J = math.floor(math.log2(b))
    check(f"Feller n=2^{m}: n P(X>b)", n*2.0**-J, A, 1e-12)
    check(f"Feller n=2^{m}: n b^-2 E[X^2;X<=b]", n*(2**(J+1)-2)/b**2, B, 5e-4)
    check(f"Feller n=2^{m}: a_n/b_n", J/m, C, 1e-12)
check("Feller scale at n=2^64: 70/64", math.floor(math.log2(2**64*64))/64, 1.09, 5e-3)
# St Petersburg: a best game above 10n has chance at least 1-exp(-1/10)
check("best game above 10n: lower bound", 1 - math.exp(-0.1), 0.1, 0.01)
# typewriter: omega = 0.3 is hit at n = 1, 2, 5, 10 among n < 16
hits = [n for n in range(1,16) for m in [n.bit_length()-1] for j in [n-2**m] if j/2**m <= 0.3 < (j+1)/2**m]
check_true("typewriter: 0.3 hit at n=1,2,5,10", hits == [1,2,5,10])
check_true("sandwich checkpoints floor(1.5^n)", sorted(set(math.floor(1.5**k) for k in range(16))) == [1,2,3,5,7,11,17,25,38,57,86,129,194,291,437])
# sparse series
check("sum_{n>=2} 1/n^2", math.pi**2/6 - 1, 0.645, 5e-4)
# a coin walk that stays near home: |S_k| <= 2 for k <= 100
v = np.zeros(5); v[2] = 1.0
for _ in range(100):
    w = np.zeros(5); w[1:] += 0.5*v[:-1]; w[:-1] += 0.5*v[1:]; v = w
check("stay home: P(|S_k|<=2, k<=100)", v.sum()/1e-7, 7.6, 0.05)
# bulbs and buses
T = np.cumsum([1,3,3,1,1,3,1,3])
check_true("bulbs: T = 1,4,7,8,9,12,13,16", list(T) == [1,4,7,8,9,12,13,16])
check_true("workshop: area 20 over 16 minutes", sum(F(g*g,2) for g in [1,3,3,1,1,3,1,3]) == 20)
check_true("workshop: E xi^2/(2 mu) = 5/4", F(5,4) == F(1+9,2)/(2*2))
check_true("exponential mean 10: wait 200/20 = 10", 2*10**2/(2*10) == 10)
check_true("bulb year: 8760/10 = 876", 8760/10 == 876)
# exercise c2:ex:capped
m = 20
mean = sum(1 for j in range(1,m+1)) + 1
sec = sum(2**j for j in range(1,m+1)) + 2**m
check_true("capped: mean 21, second moment 3145726, variance 3145285",
           mean == 21 and sec == 3*2**m-2 == 3145726 and sec - mean**2 == 3145285)
check_true("capped: Chebyshev n = 314528500", math.ceil((sec-mean**2)/0.01) == 314528500)
# exercise c2:ex:inspection
check_true("inspection: long gaps fill 3/4", F(3,2)/2 == F(3,4))
check("inspection: uniform[0,2] wait", integrate.quad(lambda y: y*y/2, 0, 2)[0]/2, 2/3, 1e-12)
# exercise ex:v11-ch02-renewal
check_true("renewal exercise: P(N(3)=1,2,3) = 3/4, 1/8, 1/8", F(1,2)+F(1,4) == F(3,4) and F(1,8)+F(1,8)+F(3,4) == 1)
check_true("renewal exercise: E N(3) = 11/8, E N(3)/3 = 11/24", 1*F(3,4)+2*F(1,8)+3*F(1,8) == F(11,8) and abs(float(F(11,24))-0.458)<5e-4 and abs(0.5-float(F(11,24))-0.042)<5e-4)
# bridge: P(max_{k<=n} S_k <= sqrt n) -> P(|Z|<=1)
check("bridge: P(|Z|<=1)", 2*stats.norm.cdf(1) - 1, 0.683, 5e-4)
finish()
