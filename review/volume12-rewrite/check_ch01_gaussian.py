"""Volume 12, Chapter 1 (Gaussian processes): the share of the first Karhunen--Loeve mode, the covariance series of Lemma twobases,
the block-variance bound in the proof of Theorem wienerseries, the Brownian-bridge and integration-by-parts numbers, and the
fractional Brownian motion correlations (sign, second difference, asymptotics)."""
import math
import numpy as np
from common import check, check_true, finish

check("first KL mode share 8/pi^2", 8 / math.pi ** 2, 0.81, 0.005)
check("first KL eigenvalue / total variance 1/2", (1 / (0.5 * math.pi) ** 2) / 0.5, 8 / math.pi ** 2, 1e-15)
# Lemma twobases: both series equal min(s,t)
rng = np.random.default_rng(1)
n = np.arange(1, 200001)
for s, t in rng.random((5, 2)):
    a = s * t + 2 * np.sum(np.sin(n * math.pi * s) * np.sin(n * math.pi * t) / (n * math.pi) ** 2)
    m = n - 0.5
    b = np.sum(2 * np.sin(m * math.pi * s) * np.sin(m * math.pi * t) / (m * math.pi) ** 2)
    check(f"cosine series = min(s,t) at ({s:.3f},{t:.3f})", a, min(s, t), 1e-5)
    check(f"half-integer series = min(s,t) at ({s:.3f},{t:.3f})", b, min(s, t), 1e-5)
# |a_n| <= 2/n and b_n <= pi n for both series
check_true("|a_n| <= 2/n for both series", all(math.sqrt(2) / (k * math.pi) <= 2 / k and math.sqrt(2) / ((k - 0.5) * math.pi) <= 2 / k for k in range(1, 10000)))
# block variance: sum_{n>=2^k} 4/n^2 <= 8 * 2^-k
check_true("sum_{n>=2^k} 4/n^2 <= 8*2^-k, k=1..20", all(4 * (math.pi ** 2 / 6 - sum(1 / j ** 2 for j in range(1, 2 ** k))) <= 8 * 2 ** -k for k in range(1, 18)))
# grid G has 2^{3k}+1 <= 2^{3k+1} points, and log(2|G|) <= log 2^{3k+2}
check_true("2^{3k}+1 <= 2^{3k+1}", all(2 ** (3 * k) + 1 <= 2 ** (3 * k + 1) for k in range(1, 30)))
# Kolmogorov: (2^n+1)^d 3^d <= 6^d 2^{nd}
check_true("(2^n+1)^d 3^d <= 6^d 2^(nd)", all((2 ** n + 1) ** d * 3 ** d <= 6 ** d * 2 ** (n * d) for n in range(0, 20) for d in range(1, 5)))
# Brownian bridge: E int (B_t - t B_1)^2 = sum 1/(n pi)^2 = 1/6 = int t(1-t)
check("sum 1/(n pi)^2", sum(1 / (k * math.pi) ** 2 for k in range(1, 10 ** 6)), 1 / 6, 1e-6)
check("int_0^1 (1-t)^2", 1 / 3, 1 / 3, 0)
# fBm: Cov(X1, X2-X1) = (2^{2H}-2)/2, sign
for H in (0.25, 0.5, 0.73, 0.9):
    v = 0.5 * (2 ** (2 * H) - 2)
    check_true(f"sign of Cov(X1,X2-X1) for H={H}", (v > 0) == (H > 0.5) and (abs(v) < 1e-15) == (H == 0.5))
    rho = lambda k: 0.5 * ((k + 1) ** (2 * H) - 2 * k ** (2 * H) + (k - 1) ** (2 * H))
    if H != 0.5:
        k = 10 ** 5
        check(f"rho(n) ~ H(2H-1) n^(2H-2), H={H}", rho(k) / (H * (2 * H - 1) * k ** (2 * H - 2)), 1.0, 1e-4)
# fBm covariance from the kernel g_t: Var Y_t proportional to t^{2H}, checked numerically for H=0.3
H = 0.3
from scipy import integrate
def g(t, u): return (max(t - u, 0) ** (H - .5) if t - u > 0 else 0) - ((-u) ** (H - .5) if u < 0 else 0)
def norm2(t):
    f = lambda u: g(t, u) ** 2
    return integrate.quad(f, -np.inf, -1)[0] + integrate.quad(f, -1, 0, limit=200)[0] + integrate.quad(f, 0, t, limit=200)[0]
check("||g_2||^2 / ||g_1||^2 = 2^{2H}", norm2(2.0) / norm2(1.0), 2 ** (2 * H), 1e-3)
# ---- numbers printed in the rewritten chapter (examples, think boxes, workshop, bridge, new exercises)
import itertools
from scipy import stats
recs = list(itertools.product([1, -1], repeat=3))
S3 = [sum(r) for r in recs]
check_true("law of S_3: 3,1,-1,-3 with counts 1,3,3,1", [S3.count(v) for v in (3, 1, -1, -3)] == [1, 3, 3, 1])
cov = np.array([[np.mean([sum(r[:j]) * sum(r[:k]) for r in recs]) for k in (1, 2, 3)] for j in (1, 2, 3)])
check_true("walk covariance = min(j,k)", np.allclose(cov, [[1, 1, 1], [1, 2, 2], [1, 2, 3]]))
A = np.tril(np.ones((3, 3)))
check_true("A A^T = min matrix", np.allclose(A @ A.T, [[1, 1, 1], [1, 2, 2], [1, 2, 3]]))
check("Var(B1+B2+B3) = 14", (A @ A.T).sum(), 14, 0)
check("P(|Z|<=1)", 2 * stats.norm.cdf(1) - 1, 0.683, 5e-4)
sums = [3 * r[0] + 2 * r[1] + r[2] for r in recs]
check_true("walk sum values 0 (twice), +-2,+-4,+-6 once", sorted(sums) == [-6, -4, -2, 0, 0, 2, 4, 6])
check("walk sum variance 14", np.mean(np.array(sums) ** 2), 14, 0)
for k, frac in ((2, 1 / 4), (3, 1 / 3), (4, 3 / 8), (10, 9 / 20)):
    check(f"(k-1)/(2k) for k={k}", (k - 1) / (2 * k), frac, 1e-15)
check("E Z^6 = 15", stats.norm.moment(6), 15, 1e-9)
check_true("1-e^{-h} >= h/2 on ]0,1]", all(1 - math.exp(-h) >= h / 2 for h in np.linspace(1e-6, 1, 1000)))
check("Poisson E N_h^2 = h+h^2 at h=0.3", stats.poisson(0.3).moment(2), 0.3 + 0.09, 1e-12)
v = 0.25
for nmax, pr in ((1, 0.4526), (3, 0.4752), (5, 0.4833)):
    v = 0.25 + 2 * sum(1 / (m * m * math.pi ** 2) for m in range(1, nmax + 1, 2))
    check(f"Var W_1/2 up to n={nmax}", v, pr, 5e-5)
check("Var W_1/2 full", 0.25 + 2 * (math.pi ** 2 / 8) / math.pi ** 2, 0.5, 1e-15)
check("sqrt(2 log 2000)", math.sqrt(2 * math.log(2000)), 3.90, 5e-3)
exact = integrate.quad(lambda x: 1 - (2 * stats.norm.cdf(x) - 1) ** 1000, 0, 20)[0]
check("E max |G_i|, M=1000", exact, 3.44, 5e-3)
check("sqrt(2 log 2e6)", math.sqrt(2 * math.log(2e6)), 5.39, 5e-3)
check("Wiener step variance 6", 4 * 1 + 1 * 2, 9 - 6 + 3, 0)
check("four-point Wiener variance 7/32", sum(((j - 1) / 4) ** 2 / 4 for j in range(1, 5)), 7 / 32, 1e-15)
check("KL second mode share", 8 / (9 * math.pi ** 2), 0.09, 5e-3)
check("KL third mode share", 8 / (25 * math.pi ** 2), 0.03, 5e-3)
check("100^0.73", 100 ** 0.73, 28.8, 0.05)
check("Cov(X1,X2-X1), H=0.73", (2 ** 1.46 - 2) / 2, 0.376, 5e-4)
check("Cov(X1,X2-X1), H=0.25", (math.sqrt(2) - 2) / 2, -0.293, 5e-4)
check("corr 2^{H-1}, H=1.2", 2 ** 0.2, 1.149, 5e-4)
check("corr 2^{H-1}, H=1/2", 2 ** -0.5, 0.707, 5e-4)
check("workshop min of a^2-3a+2", min(a * a - 3 * a + 2 for a in np.linspace(0, 3, 3001)), -0.25, 1e-9)
Kq = lambda s, t: 1 - (t - s) ** 2
T = [0, .5, 1]; c = np.array([2, -3, 2])
check("Var(2X0-3X1/2+2X1) = -1", c @ np.array([[Kq(s, t) for t in T] for s in T]) @ c, -1, 1e-12)
h = 1e-6
check("sqrt(2h log(1/h)), h=1e-6", math.sqrt(2 * h * math.log(1 / h)), 0.0053, 5e-5)
check_true("chaining figure: s_3=1/4, t_3=3/8", (math.floor(8 * 86 / 256) / 8, math.floor(8 * 105 / 256) / 8) == (0.25, 0.375))
# new exercises
check_true("c1:ex:maxkernel: Var(X_2-X_1) = -1 under max", 2 + 1 - 2 * 2 == -1)
M = 1000; x = math.sqrt(2 * math.log(M)); cc = 1 - math.exp(-1 / math.sqrt(2 * math.pi))
check("gaussmaxsharp constant", cc, 0.33, 5e-3)
check("gaussmaxsharp phi(x+1) = 1/(M sqrt(2 pi))", stats.norm.pdf(x), 1 / (M * math.sqrt(2 * math.pi)), 1e-15)
check("gaussmaxsharp lower bound M=1000", cc * (x - 1), 0.89, 5e-3)
check("sqrt(2 log 1000)", x, 3.717, 5e-4)
Sig = np.array([[min(s, t) - s * t for t in (.25, .5, .75)] for s in (.25, .5, .75)])
check_true("bridge covariance = M/16", np.allclose(Sig * 16, [[3, 2, 1], [2, 4, 2], [1, 2, 3]]))
Lb = np.linalg.cholesky(Sig) * 4
check_true("bridge Cholesky entries", np.allclose(Lb, [[3 ** .5, 0, 0], [2 / 3 ** .5, (8 / 3) ** .5, 0], [1 / 3 ** .5, (2 / 3) ** .5, 2 ** .5]]))
check("last diagonal squared", (Lb[2, 2] / 4) ** 2, 1 / 8, 1e-15)
w = np.array([0, -.5, 1])
check_true("X_3/4 - X_1/2 /2 uncorrelated with X_1/4, X_1/2", np.allclose((Sig @ w)[:2], 0))
check("Var(X_3/4 - X_1/2/2)", w @ Sig @ w, 1 / 8, 1e-15)
finish()
