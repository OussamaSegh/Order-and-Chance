"""Volume 12, Chapter 2 (fine structure): the constants of Lemma hitprob, the count E N_n in Theorem dimension, the joint
reflection density, the bridge maximum, the arcsine law for zeros, and the walk-zero asymptotics; plus a simulated modulus."""
import math
import numpy as np
from scipy import integrate, stats
from common import check, check_true, finish

# Lemma hitprob: 4/sqrt(2 pi a) * sqrt(2h/pi) = (4/pi) sqrt(h/a)
a, h = 0.7, 0.01
check("zero-hitting constant", 4 / math.sqrt(2 * math.pi * a) * math.sqrt(2 * h / math.pi), 4 / math.pi * math.sqrt(h / a), 1e-15)
check("E|B_h| = sqrt(2h/pi)", integrate.quad(lambda x: abs(x) * stats.norm.pdf(x, scale=math.sqrt(h)), -1, 1)[0], math.sqrt(2 * h / math.pi), 1e-10)
check_true("sum_{j<n} j^-1/2 <= 2 sqrt n", all(sum(j ** -0.5 for j in range(1, n)) <= 2 * math.sqrt(n) for n in range(2, 3000, 37)))
# exact probability that B has a zero in [a, a+h]: 1 - (2/pi) arcsin sqrt(a/(a+h)) <= (4/pi) sqrt(h/a)
for a, h in [(0.5, 0.01), (0.1, 0.05), (1, 1)]:
    exact = 1 - 2 / math.pi * math.asin(math.sqrt(a / (a + h)))
    check_true(f"exact zero probability {exact:.4f} <= bound, a={a}, h={h}", exact <= 4 / math.pi * math.sqrt(h / a))
# joint density of (M_t, B_t) integrates to 1, and marginal of M - B is that of |B_t|
t = 1.3
f = lambda b, a: 2 * (2 * a - b) / math.sqrt(2 * math.pi * t ** 3) * math.exp(-(2 * a - b) ** 2 / (2 * t))
tot = integrate.dblquad(f, 0, 12, lambda a: -12, lambda a: a)[0]
check("joint reflection density has mass 1", tot, 1.0, 1e-6)
y = 0.4
m = integrate.quad(lambda a: f(a - y, a), 0, 20)[0]
check("density of M-B at y = density of |B_t|", m, 2 * stats.norm.pdf(y, scale=math.sqrt(t)), 1e-8)
# bridge maximum: P(max >= a) = exp(-2a^2), simulated
rng = np.random.default_rng(2)
n, N = 4000, 4000
W = np.cumsum(rng.normal(scale=math.sqrt(1 / n), size=(N, n)), axis=1)
br = W - np.outer(np.ones(N), np.arange(1, n + 1) / n) * W[:, -1:]
check("P(bridge max >= 0.8) ~ exp(-1.28)", np.mean(br.max(axis=1) >= 0.8), math.exp(-2 * 0.64), 0.03)
# arcsine law for no zero in ]a,b[
a_, b_ = 0.3, 1.0
Z = rng.normal(size=(2, 400000))
check("P(no zero in ]a,b[) = (2/pi) arcsin sqrt(a/b)", np.mean(np.abs(math.sqrt(b_ - a_) * Z[1]) < np.abs(math.sqrt(a_) * Z[0])), 2 / math.pi * math.asin(math.sqrt(a_ / b_)), 0.003)
# walk zeros: E Z_{2n} ~ 2 sqrt(n/pi)
n = 200000
u = 1.0; s = 0.0
for j in range(1, n + 1):
    u *= (2 * j - 1) / (2 * j); s += u
check("E Z_2n / (2 sqrt(n/pi)) -> 1", s / (2 * math.sqrt(n / math.pi)), 1.0, 0.005)
# simulated Levy modulus on 2^16 points, h = 2^-8: ratio of max increment to psi(h) near 1
n = 2 ** 16
B = np.concatenate([[0], np.cumsum(rng.normal(scale=math.sqrt(1 / n), size=n))])
k = 2 ** 8
hh = k / n
ratio = np.max(np.abs(B[k:] - B[:-k])) / math.sqrt(2 * hh * math.log(1 / hh))
check_true(f"simulated Levy ratio at h=2^-8 is between 0.6 and 1.3 ({ratio:.3f})", 0.6 < ratio < 1.3)

# ---- numbers added in the Volume 1 style rewrite ----
from math import comb
import itertools
from scipy.stats import multivariate_normal as mvn
# opening: returns of a 10000-toss walk, and of a million tosses
ret = lambda n: sum(math.exp(math.lgamma(2*j+1)-2*math.lgamma(j+1)-2*j*math.log(2)) for j in range(1, n+1))
check("expected returns in 10000 tosses ~ 78.8", ret(5000), 78.8, 0.05)
check("expected returns in 4 tosses = 7/8", ret(2), 7/8, 1e-12)
check("expected returns in a million tosses ~ 800 (797)", ret(500000), 800, 5)
check("h=1e-6: sqrt(2h log 1/h) ~ 0.0053", math.sqrt(2e-6*math.log(1e6)), 0.0053, 5e-5)
check("h=1e-6: sqrt(2h loglog 1/h) ~ 0.0023", math.sqrt(2e-6*math.log(math.log(1e6))), 0.0023, 5e-5)
# example: orthant probabilities 3/8 and 7/24, and the 8th bar 0.092
for times, val in [([0.5, 1.0], 3/8), ([0.25, 0.5, 1.0], 7/24)]:
    t = np.array(times); C = np.minimum.outer(t, t)
    check(f"orthant probability at times {times}", mvn(mean=np.zeros(len(t)), cov=C).cdf(np.zeros(len(t))), val, 1e-4)
rho = lambda s, t: math.sqrt(s/t)
check("three-point orthant formula gives 7/24", 1/8 + (math.asin(rho(.25,.5))+math.asin(rho(.25,1))+math.asin(rho(.5,1)))/(4*math.pi), 7/24, 1e-12)
t = np.array([2.0**-j for j in range(8)]); C = np.minimum.outer(t, t)
check("8-time orthant bar ~ 0.092", mvn(mean=np.zeros(8), cov=C).cdf(np.zeros(8)), 0.092, 2e-3)
# example: waiting for level 1
for tt, v in [(1, 0.317), (100, 0.920), (10**4, 0.992)]:
    check(f"P(M_t >= 1), t={tt}", 2*stats.norm.sf(1/math.sqrt(tt)), v, 6e-4)
# example: worst of 1024 increments
x = math.sqrt(2*math.log(1024))
check("sqrt(2 log 1024) = 3.72", x, 3.72, 5e-3)
check("union bound at 1.1x ~ 0.04", 1024*2*stats.norm.sf(1.1*x), 0.04, 5e-3)
check("union bound at x=4.10 ~ 0.04", 1024*2*stats.norm.sf(4.10), 0.04, 5e-3)
check("exp(-1024 P(|Z|>0.8x)) ~ e^-2.96 ~ 0.052", math.exp(-1024*2*stats.norm.sf(0.8*x)), 0.052, 5e-4)
check("1024 P(|Z|>0.8x) ~ 2.96", 1024*2*stats.norm.sf(0.8*x), 2.96, 5e-3)
check("3.72 * 2^-5 = psi(2^-10) ~ 0.116", math.sqrt(2*2**-10*math.log(2**10)), 0.116, 5e-4)
from scipy.optimize import brentq
check("median of max of 1024 |Z| = 3.40", brentq(lambda y: (2*stats.norm.cdf(y)-1)**1024-0.5, 1, 6), 3.40, 5e-3)
# example: six-step walk, and exercise walkreflect
def count(n, a, b):
    c = 0
    for st in itertools.product([1, -1], repeat=n):
        S = np.cumsum(st)
        if max(0, S.max()) >= a and S[-1] <= b: c += 1
    return c
check("six-step walk: #{max>=2, S6<=0} = 7", count(6, 2, 0), 7, 0)
check("six-step walk: #{S6>=4} = 7", sum(comb(6, k) for k in range(6+1) if 2*k-6 >= 4), 7, 0)
check("eight-step walk: #{max>=3, S8<=1} = 9", count(8, 3, 1), 9, 0)
check("P(B_1 >= 2) ~ 0.0228", stats.norm.sf(2), 0.0228, 5e-5)
check("P(M_1 >= 1) ~ 0.317", 2*stats.norm.sf(1), 0.317, 5e-4)
check("ratio ~ 7%", stats.norm.sf(2)/(2*stats.norm.sf(1)), 0.072, 1e-3)
# example: zero in [1, 1.01], and E N_100
check("bound for a zero in [1,1.01] ~ 0.127", 4/math.pi*math.sqrt(0.01), 0.127, 5e-4)
check("exact zero probability in [1,1.01] ~ 0.0635", 1-2/math.pi*math.asin(math.sqrt(1/1.01)), 0.0635, 5e-5)
EN = lambda n: 1 + sum(2/math.pi*math.atan(1/math.sqrt(j)) for j in range(1, n))
check("exact E N_100 ~ 12.4", EN(100), 12.4, 0.05)
check("bound 1 + (8/pi) 10 ~ 26.5", 1+80/math.pi, 26.5, 0.05)
check_true("E N_n >= sqrt n (exercise boxlower)", all(EN(n) >= math.sqrt(n) for n in range(1, 400)))
check("P(zero in I_k) arctan form = arcsin form, k=5", 2/math.pi*math.atan(1/2), 1-2/math.pi*math.asin(math.sqrt(4/5)), 1e-12)
# workshop: time of the maximum
law = lambda n: [comb(n, n//2)] + [comb(k-1, (k-1)//2)*comb(n-k, (n-k)//2) for k in range(1, n+1)]
check_true("4-step first-max counts 6,3,2,2,3", law(4) == [6, 3, 2, 2, 3])
def brute(n):
    c = [0]*(n+1)
    for st in itertools.product([1, -1], repeat=n):
        S = [0]+list(np.cumsum(st)); c[S.index(max(S))] += 1
    return c
check_true("first-max product formula agrees with brute force, n=12", law(12) == brute(12))
check("arcsine at 1/2", 2/math.pi*math.asin(math.sqrt(0.5)), 0.5, 1e-12)
check("arcsine at 0.1 ~ 0.205", 2/math.pi*math.asin(math.sqrt(0.1)), 0.205, 5e-4)
Zs = rng.normal(size=(2, 400000)); s_ = 0.3
check("P(sqrt s |Z| >= sqrt(1-s)|Z'|) = (2/pi) arcsin sqrt s", np.mean(math.sqrt(s_)*abs(Zs[0]) >= math.sqrt(1-s_)*abs(Zs[1])), 2/math.pi*math.asin(math.sqrt(s_)), 0.003)
# bridge: quadratic variation over 1024 pieces
check("sd of sum of squares over 1024 pieces ~ 0.044", math.sqrt(1024*2*(1/1024)**2), 0.044, 5e-4)
# pass 3: exercise on time spent near zero
from scipy import integrate
check("sqrt(8/pi) ~ 1.60", math.sqrt(8/math.pi), 1.60, 5e-3)
for eps in [1e-2, 1e-3]:
    EL = integrate.quad(lambda t: 2*stats.norm.cdf(eps/math.sqrt(t))-1, 0, 1, limit=200)[0]
    check_true(f"E L_eps <= sqrt(8/pi) eps (quadrature tol 1e-6), eps={eps}", EL <= math.sqrt(8/math.pi)*eps*(1+1e-6))
    check(f"E L_eps/eps near sqrt(8/pi), eps={eps}", EL/eps, math.sqrt(8/math.pi), 0.02)
finish()
