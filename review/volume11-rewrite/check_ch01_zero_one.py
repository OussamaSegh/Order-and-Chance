"""Volume 11, Chapter 1 (Independence and zero-one laws): the random harmonic series X = sum eps_n/n.
Its characteristic function prod cos(t/n), the bound |phi(t)| <= exp(-pi t/6) for t >= pi, the density g at 0 and its
flatness on [-1/2,1/2], g(2) close to 1/8, the tail P(X >= 4), the numbers of Exercise ex:subgauss, and the Paley-Zygmund 1/12."""
import math
import numpy as np
from scipy import integrate, special
from common import check, check_true, finish

N = 20000
n = np.arange(1, N + 1, dtype=float)
z2t = math.pi ** 2 / 6 - np.sum(1 / n ** 2)
z4t = math.pi ** 4 / 90 - np.sum(1 / n ** 4)
def phi(t):
    """prod_{n<=N} cos(t/n) times the tail exp(-t^2/2 zeta_N(2) - t^4/12 zeta_N(4)); the next tail term is below 1e-15."""
    t = np.atleast_1d(t).astype(float)
    out = np.empty_like(t)
    for a in range(0, len(t), 200):
        c = np.cos(np.outer(t[a:a + 200], 1 / n))
        sign = np.prod(np.sign(c), axis=1)
        out[a:a + 200] = sign * np.exp(np.sum(np.log(np.abs(c)), axis=1) - t[a:a + 200] ** 2 / 2 * z2t - t[a:a + 200] ** 4 / 12 * z4t)
    return out

ts = np.linspace(math.pi, 40, 400)
check_true("|phi(t)| <= exp(-pi t/6) on [pi, 40]", np.all(np.abs(phi(ts)) <= np.exp(-math.pi * ts / 6)))

T = np.linspace(0, 45, 18001); P = phi(T)
def g(x): return integrate.simpson(np.cos(x * T) * P, x=T) / math.pi
check("g(0)", g(0), 0.249994, 1e-6)
xs = np.linspace(0, 0.5, 51); gs = np.array([g(x) for x in xs])
check_true("0.2495 <= g <= 0.25 on [0, 1/2]", np.all((gs >= 0.2495) & (gs <= 0.25)))
check("g(2) close to 1/8 (Schmuland: within 1e-42; double precision here)", g(2), 0.125, 1e-9)
# P(X >= 4) = 1/2 - int_0^4 g = 1/2 - (1/pi) int sin(4t)/t phi(t) dt
sinc = np.where(T > 0, np.sin(4 * T) / np.where(T > 0, T, 1), 4.0)
tail = 0.5 - integrate.simpson(sinc * P, x=T) / math.pi
check("P(X >= 4)", tail, 2.0e-7, 0.1e-7)
check("ex:subgauss bound e^{-48/pi^2}", math.exp(-48 / math.pi ** 2), 7.7e-3, 0.05e-3)
sd = math.pi / math.sqrt(6)
check("standard deviation pi/sqrt 6", sd, 1.2825, 1e-4)
check("4/sd", 4 / sd, 3.119, 1e-3)
check("P(N(0,1) >= 3.119)", 0.5 * special.erfc(4 / sd / math.sqrt(2)), 9.1e-4, 0.05e-4)
check("Paley-Zygmund with theta=1/2 and E T^4 <= 3 sigma^4", (1 - 0.5) ** 2 / 3, 1 / 12, 1e-15)
# Polya urn: probability of a sequence with r reds among n is r! g!/(n+1)!
from fractions import Fraction
import itertools
def seqprob(seq):
    r, gg, p = 1, 1, Fraction(1)
    for x in seq:
        p *= Fraction(r if x else gg, r + gg)
        if x: r += 1
        else: gg += 1
    return p
check_true("Polya urn: P(sequence) = r! g!/(n+1)! for n <= 8", all(seqprob(s) == Fraction(math.factorial(sum(s)) * math.factorial(len(s) - sum(s)), math.factorial(len(s) + 1)) for m in range(1, 9) for s in itertools.product([0, 1], repeat=m)))

# ---- numbers added in the Volume 1 style rewrite ----
check("opening: 1-1/2-1/3+1/4", 1-1/2-1/3+1/4, 5/12, 1e-15)
check("opening: first toss flipped", -1-1/2-1/3+1/4, -19/12, 1e-15)
check("fig sign-series: sd of tail after 1000", math.sqrt(math.pi**2/6-sum(1/k**2 for k in range(1,1001))), 0.032, 5e-4)
check("fig sign-series: sqrt(H_1000)", math.sqrt(sum(1/k for k in range(1,1001))), 2.74, 5e-3)
check("runs: (31/32)^8", (31/32)**8, 0.776, 5e-4)
def maxprob(m, a):
    c = 0
    for s in itertools.product([1, -1], repeat=m):
        S = 0; M = 0
        for x in s: S += x; M = max(M, abs(S))
        c += M >= a
    return Fraction(c, 2**m)
check_true("three signs: P(max|S_k|>=a) = 1, 1/2, 1/4 for a = 1,2,3", [maxprob(3,a) for a in (1,2,3)] == [1, Fraction(1,2), Fraction(1,4)])
check_true("three signs: P(|S_3|>=2) = 1/4", Fraction(sum(1 for s in itertools.product([1,-1],repeat=3) if abs(sum(s))>=2),8) == Fraction(1,4))
four = [sum(s) for s in itertools.product([1,-1],repeat=4)]
check_true("four signs: E T^4 = 40, P(T^2>2) = 5/8", Fraction(sum(x**4 for x in four),16) == 40 and Fraction(sum(1 for x in four if x*x>2),16) == Fraction(5,8))
check("four signs: Paley-Zygmund 1/4 * 16/40", 0.25*16/40, 0.1, 1e-15)
v = math.pi**2/6 - 4/3
check("Var V = pi^2/6 - 4/3", v, 0.312, 5e-4)
check("sd V", math.sqrt(v), 0.56, 5e-3)
s2 = math.pi**2/6
check("Gaussian density at 0", 1/math.sqrt(2*math.pi*s2), 0.311, 5e-4)
check("Gaussian density at 2", math.exp(-2/s2)/math.sqrt(2*math.pi*s2), 0.092, 5e-4)
check("8/v", 8/v, 25.7, 0.05)
check_true("P(V>4)/4 <= e^{-8/v}/4 < 2e-12", math.exp(-8/v)/4 < 2e-12)
check_true("e^{-8/v} about 7e-12", abs(math.exp(-8/v) - 7e-12) < 0.5e-12)
check("e^{-2/v}", math.exp(-2/v), 1.6e-3, 0.05e-3)
check_true("g(0) > 0.2491 from the bound", 0.25 - math.exp(-2/v)/2 > 0.2491)
check("P(V>2) from g(0)=1/4-P(V>2)/2", 2*(0.25 - g(0)), 1.1e-5, 0.1e-5)
s = 0
for k in range(3, 10**4):
    if k & (k-1) == 0: continue
    s += 1/k
    if s >= 4: break
check_true("V with all signs + passes 4 at n = 225", k == 225)
check_true("density of V: removing powers of two keeps 5/9 for M>=2", all(1/(M+1) - sum(4.0**-j for j in range(0,60) if 2**j >= M+1) >= 5/9/(M+1) for M in range(2, 5000)))
check_true("long runs: 4(k+1) <= 2^(k+1) for k >= 3", all(4*(k+1) <= 2**(k+1) for k in range(3, 200)))
check_true("long runs: 1-e^{-x} >= x/2 on [0,1]", all(1-math.exp(-x) >= x/2 for x in np.linspace(0,1,1001)))
check("Cantor: sum 9^{-n}", sum(9.0**-n for n in range(1,80)), 1/8, 1e-15)
check("Cantor: sum_{n>m} 3^{-n} = 3^{-m}/2 (m=5)", sum(3.0**-n for n in range(6,80)), 3.0**-5/2, 1e-15)
finish()
