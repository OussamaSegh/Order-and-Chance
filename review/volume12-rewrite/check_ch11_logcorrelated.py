"""Chapter 11 numbers: BRW constants, cosine lemma, chaos mass, two variances, maxima of log|Z_n| (simulation)."""
import sys
import numpy as np, mpmath as mp
from math import log, sqrt, pi, e
from common import check, check_true, finish

cstar = sqrt(2*log(2))
check("c* = sqrt(2 log 2)", cstar, 1.1774100225154747, 1e-15)
# half-moment constant C = sum sqrt(2L+2) e^{-L/2}
C = sum(sqrt(2*L+2)*np.exp(-L/2) for L in range(400))
check("half-moment constant 5.39...", C, 5.39, 0.01)
check_true("C < 5.4", C < 5.4)
check("critical BRW: sum e^step", 1/(2*e)*e + e/2/e, 1, 1e-15)
check("critical BRW: sum step e^step", 1/(2*e)*e - e/2/e, 0, 1e-15)
check("mean offspring 1.54", 1/(2*e) + e/2, 1.54, 0.005)
# ballot bound a_n <= n^{-1/2}
from math import comb
check_true("central binomial <= n^{-1/2}", all(comb(n, n//2)/2**n <= n**-0.5 for n in range(1, 400)))
# cosine lemma: |sum_{j<=N} cos(jx)/j - log min(N, 1/|x|)| <= 6
worst = 0
for N in [1, 2, 5, 10, 50, 200, 1000]:
    j = np.arange(1, N+1)
    for x in np.concatenate([np.linspace(1e-4, pi, 3000), [pi]]):
        worst = max(worst, abs(np.sum(np.cos(j*x)/j) - log(min(N, 1/x))))
print("  worst cosine-lemma error:", worst)
check_true("cosine lemma bound 6", worst <= 6)
# covariance of log|Z_n| differs from 1/2 log min(n,1/|x|) by at most 4
worst = 0
for n in [5, 20, 100]:
    r = np.arange(1, 200000)
    for x in np.linspace(1e-3, pi, 400):
        cov = 0.5*np.sum(np.minimum(r, n)/r**2*np.cos(r*x))
        worst = max(worst, abs(cov - 0.5*log(min(n, 1/x))))
print("  worst covariance error:", worst)
check_true("covariance within 4", worst <= 4)
# chaos second moment: int |2 sin(x/2)|^{-g^2/2} dx/2pi = Gamma(1-g^2/2)/Gamma(1-g^2/4)^2
for g in [0.5, 1.0, 1.3]:
    a = mp.mpf(g)**2/2; p = 1/(1-a)
    I = 2*mp.quad(lambda u: (2*mp.sin(mp.pi*u**p/2))**(-a)*mp.pi*p*u**(p-1), [0, 1])/(2*mp.pi)
    check(f"E M(1)^2 gamma={g}", I, mp.gamma(1-g*g/2)/mp.gamma(1-g*g/4)**2, 1e-8)
# C(x) = -1/2 log|2 sin(x/2)|
x = 0.7
check("C(x) closed form", 0.5*mp.nsum(lambda j: mp.cos(j*x)/j, [1, mp.inf]), -0.5*mp.log(abs(2*mp.sin(x/2))), 1e-10)
# two variances: S(k) = sum_{r>=k} 1/r^2
for k in [1, 2, 5, 17]:
    S = mp.mpf(0); t = mp.mpf(1)
    for j in range(1, 20000):
        t *= mp.mpf(j)/(k+j-1); S += t/j**2
    check(f"S({k}) = psi'(k)", S, mp.psi(1, k), 1e-3/k)
# Bernstein: (1+1/n)^n <= e; upper bound exponent
check_true("(1+1/n)^n <= e", all((1+1/n)**n <= e for n in range(1, 10000)))
# figure: log 1000 and log n - 3/4 log log n
check("log 1000", log(1000), 6.91, 0.005)
check("log n - 3/4 log log n at 1000", log(1000) - 0.75*log(log(1000)), 5.46, 0.005)
# independent maximum correction 1/4 log log n
s2 = lambda n: 0.5*log(n)
check("independent correction coefficient", sqrt(s2(1e8))/(2*sqrt(2*log(1e8)))*1, 0.25, 1e-12)

# Figure ch12-maxima: the plotted means (y = 0.31 + 0.62 (value - 1)) against the caption
import re, os
fs = open(os.path.join(os.path.dirname(__file__), "../../volume12-random-motion/figures/ch12-maxima.tex")).read()
pts = [float(y) for x, y in re.findall(r"\\fill\[blue!60!black\] \(([\d.]+),([\d.]+)\) circle", fs)]
ns = [2**k for k in range(4, 11)]
vals = [1 + (y-0.31)/0.62 for y in pts]
d34 = [v-(log(n)-0.75*log(log(n))) for v, n in zip(vals, ns)]
d14 = [v-(log(n)-0.25*log(log(n))) for v, n in zip(vals, ns)]
check_true("seven plotted means", len(vals) == 7)
check("3/4 difference min 0.31", min(d34), 0.31, 0.006)
check("3/4 difference max 0.44", max(d34), 0.44, 0.006)
check("1/4 difference at n=16: -0.11", d14[0], -0.11, 0.006)
check("1/4 difference at n=1024: -0.66", d14[-1], -0.66, 0.006)
check_true("1/4 difference drifts steadily down", all(a > b for a, b in zip(d14, d14[1:])))
best = max(float(y) for line in fs.splitlines() if line.count("--") > 20
           for x, y in re.findall(r"\(([\d.]+),([\d.-]+)\)", line) if float(x) <= 5.45)
check("left panel maximum 5.62 (plot resolution)", (best-2.6)/0.28, 5.62, 0.06)


# ---- Numbers added in the Volume 1 style rewrite ----
from fractions import Fraction as Fr
from math import exp
from itertools import product as iprod
# opening: coin tree of depth 3 versus eight separate walkers (brute force over 2^14 tosses)
cnt = 0
for bits in iprod((0, 1), repeat=14):
    a, b, c = bits[0:2], bits[2:6], bits[6:14]
    cnt += any(a[i] and b[2*i+j] and c[4*i+2*j+k] for i in (0, 1) for j in (0, 1) for k in (0, 1))
check_true("coin tree depth 3: 8463 of 16384 tosses", cnt == 8463)
check("separate walkers 1-(7/8)^8 = 0.656", 1-(7/8)**8, 0.656, 0.0005)
# workshop recursion q_n = q_{n-1} - q_{n-1}^2/4
q = Fr(1); qs = []
for _ in range(3):
    q = q - q*q/4; qs.append(q)
check_true("q_1, q_2, q_3 = 3/4, 39/64, 8463/16384", qs == [Fr(3, 4), Fr(39, 64), Fr(8463, 16384)])
check_true("39/64 - 1521/16384 = 8463/16384", Fr(39, 64) - Fr(1521, 16384) == Fr(8463, 16384))
qf, ok = 1.0, True
for n in range(1, 2001):
    qf = qf - qf*qf/4; ok &= 3/(n+3) <= qf <= 4/(n+4)
check_true("3/(n+3) <= q_n <= 4/(n+4), n <= 2000", ok)
check("n q_n -> 4", 2000*qf, 4, 0.05)
for n, v in [(1, 0.750), (2, 0.684), (3, 0.656)]:
    check(f"separate walkers n={n}", 1-(1-2**-n)**(2**n), v, 0.0005)
check("1 - 1/e = 0.632", 1-exp(-1), 0.632, 0.0005)
# second moment E N_n^2 = 1 + n/2 (brute force n = 3) and the lower bound 2/(n+2) <= 3/(n+3)
s1 = s2 = 0
for bits in iprod((0, 1), repeat=14):
    a, b, c = bits[0:2], bits[2:6], bits[6:14]
    N = sum(a[i] and b[2*i+j] and c[4*i+2*j+k] for i in (0, 1) for j in (0, 1) for k in (0, 1))
    s1 += N; s2 += N*N
check_true("E N_3 = 1 and E N_3^2 = 1 + 3/2", Fr(s1, 2**14) == 1 and Fr(s2, 2**14) == Fr(5, 2))
check_true("2/(n+2) <= 3/(n+3)", all(Fr(2, n+2) <= Fr(3, n+3) for n in range(1, 500)))
check_true("offspring 0,1,2 w.p. 1/4,1/2,1/4: variance 1/2", Fr(0*1+1*2+4*1, 4) - 1 == Fr(1, 2))
# biased coins: survival limit (2p-1)/p^2
for pp in [0.6, 0.75, 0.9]:
    qq = 1.0
    for _ in range(5000): qq = 1-(1-pp*qq)**2
    check(f"p={pp}: limit (2p-1)/p^2", qq, (2*pp-1)/pp**2, 1e-6)
# exercise ternary
q = Fr(1); tq = []
for _ in range(2):
    q = 1-(1-q/2)**3; tq.append(q)
check_true("ternary q_1, q_2 = 7/8, 3367/4096", tq == [Fr(7, 8), Fr(3367, 4096)])
qf = 1.0
for _ in range(500): qf = 1-(1-qf/2)**3
check("ternary limit 3 - sqrt 5", qf, 3-sqrt(5), 1e-9)
check("(sqrt5-1)^3 = 8(sqrt5-2)", (sqrt(5)-1)**3, 8*(sqrt(5)-2), 1e-12)
# exercise onepoint: covariance at x = pi and correlation
check("-pi^2/24 = -0.411", -pi**2/24, -0.411, 0.0005)
check("pi^2/12 = 0.822", pi**2/12, 0.822, 0.0005)
check("one-eigenvalue covariance series at pi", 0.5*float(mp.nsum(lambda j: (-1)**j/j**2, [1, mp.inf])), -pi**2/24, 1e-10)
# ballot counts
def below(n): return sum(all(sum(s[:k]) <= 0 for k in range(1, n+1)) for s in iprod((1, -1), repeat=n))
check_true("4 steps: 6 of 16 never above 0", below(4) == 6 == comb(4, 2))
check_true("6 steps: 20 of 64 never above 0", below(6) == 20 == comb(6, 3))
check("C(100,50)/2^100 = 0.080", comb(100, 50)/2**100, 0.080, 0.0005)
check("2/sqrt 6 = 0.816", 2/sqrt(6), 0.816, 0.0005)
# critical tree, one generation
check("no children e^{-1.543} = 0.214", exp(-(1/(2*e)+e/2)), 0.214, 0.0005)
check("mean children 0.184 + 1.359 = 1.543", 1/(2*e)+e/2, 1.543, 0.0005)
check("half-moment bound n=10^4: 0.54", C/10, 0.54, 0.005)
check("half-moment bound n=10^8: 0.054", C/100, 0.054, 0.0005)
# bridge: y^2 = x^3 + x + 1 over F_5
pts = 1 + sum(sum(1 for y in range(5) if (y*y - (x**3+x+1)) % 5 == 0) for x in range(5))
check_true("9 points on y^2=x^3+x+1 over F_5", pts == 9)
check_true("Hasse: |9-6| <= 2 sqrt 5 = 4.47", abs(pts-6) <= 2*sqrt(5) and abs(2*sqrt(5)-4.47) < 0.005)
# block length table m_K = 2^K P(N(0,1) >= sqrt K), b = 1
from math import erfc
mK = lambda K: 2**K*0.5*erfc(sqrt(K)/sqrt(2))
for K, v in [(4, 0.36), (8, 0.60), (10, 0.80), (12, 1.09), (16, 2.08)]:
    check(f"m_K at K={K}", mK(K), v, 0.005)
# cosine sum table at N = 1000
jj = np.arange(1, 1001)
for x, v in [(0.001, 7.245), (0.01, 4.559), (0.1, 2.298), (1, 0.043)]:
    check(f"cosine sum at x={x}", np.sum(np.cos(jj*x)/jj), v, 0.0005)
H = lambda N: sum(1/j for j in range(1, N+1))
check("H_1000 = 7.485", H(1000), 7.485, 0.0005)
check("sd of X_16 = 1.30", sqrt(H(16)/2), 1.30, 0.005)
check("sd of X_128 = 1.65", sqrt(H(128)/2), 1.65, 0.005)
v1000 = 0.5*(H(1000) + 1000*float(mp.zeta(2, 1001)))
check("Var log|Z_1000| = 4.24", v1000, 4.24, 0.005)
check("1/2 log 1000 = 3.45", 0.5*log(1000), 3.45, 0.005)
check("V_1000 = 3.74", H(1000)/2, 3.74, 0.005)
check("e^3.74 ~ 42", exp(H(1000)/2), 42, 0.5)
check("sigma = 1.93", sqrt(H(1000)/2), 1.93, 0.005)
# grid bound at n = 1000
check_true("K = ceil(1000^1.5) = 31623", int(mp.ceil(mp.mpf(1000)**1.5)) == 31623)
check("2 pi e 1000 = 17079", 2*pi*e*1000, 17079, 0.5)
check("31623 * 1001 / (10^12/4) = 1.3e-4", 31623*1001/(0.25e12), 1.3e-4, 0.05e-4)
check("2 log 1000 = 13.8", 2*log(1000), 13.8, 0.05)
check_true("eps=1/2 grid: ceil(1000^1.25) = 5624 < 17079", int(mp.ceil(mp.mpf(1000)**1.25)) == 5624)
check("grid of 8: ceil(2 pi e 8) = 137", mp.ceil(2*pi*e*8), 137, 0)
check("c* 10 = 11.77", cstar*10, 11.77, 0.005)
check("c* 10 - 3/(2c*) log 10 = 8.84", cstar*10 - 1.5/cstar*log(10), 8.84, 0.005)

if "--sim" in sys.argv:
    rng = np.random.default_rng(2024)
    def haar_angles(n):
        Z = (rng.standard_normal((n, n)) + 1j*rng.standard_normal((n, n)))/sqrt(2)
        Q, R = np.linalg.qr(Z); d = np.diag(R); Q = Q*(d/abs(d))
        return np.angle(np.linalg.eigvals(Q))
    def maxlog(th, n):
        grid = np.linspace(0, 2*pi, 16*n, endpoint=False)
        best = -np.inf
        for chunk in np.array_split(grid, 16):
            v = np.sum(np.log(np.abs(1 - np.exp(1j*(th[None, :] - chunk[:, None])))), axis=1)
            best = max(best, v.max())
        return best
    d34, d14 = [], []
    for n, reps in [(16, 400), (32, 300), (64, 200), (128, 150), (256, 100), (512, 60), (1024, 40)]:
        m = np.mean([maxlog(haar_angles(n), n) for _ in range(reps)])
        d34.append(m - (log(n) - 0.75*log(log(n)))); d14.append(m - (log(n) - 0.25*log(log(n))))
        print(f"  n={n}: mean max {m:.3f}, minus 3/4 form {d34[-1]:.3f}, minus 1/4 form {d14[-1]:.3f}", flush=True)
    check_true("independent re-simulation: 3/4 differences stay in [0.2, 0.55]", min(d34) > 0.2 and max(d34) < 0.55)
    ms = [maxlog(haar_angles(1000), 1000) for _ in range(20)]
    print("  n=1000 single-sample maxima:", np.round(sorted(ms), 2))
    check_true("5.62 is a typical single maximum at n=1000", min(ms) < 5.62 < max(ms))

# ---- review pass 2 ----
import re as _re, os as _os
_j = np.arange(1, 400001); _w = np.minimum(_j, 50)/_j**2
_xs = np.exp(np.linspace(np.log(1e-5), np.log(pi), 2000))
_d = max(abs(0.5*np.sum(_w*np.cos(_j*x)) - 0.5*log(min(50, 1/x))) for x in _xs)
check_true("logcov caption: never differ by more than 0.8", _d < 0.8)
_f = open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '../../volume12-random-motion/figures/c11-field.tex')).read()
_line = [l for l in _f.splitlines() if l.startswith(r'\draw[gray!70')][0]
_pts = np.array([(float(a), float(b)) for a, b in _re.findall(r'\(([-\d.]+),([-\d.]+)\)', _line)])
_X = _pts[:, 1]/0.45; _m = _pts[:, 0] < 5.34-1e-9; _V = sum(1/j for j in range(1, 129))/2
check("chaos caption: total mass gamma=0.5", np.mean(np.exp(0.5*_X[_m]-0.125*_V)), 0.95, 0.01)
check("chaos caption: total mass gamma=1.3", np.mean(np.exp(1.3*_X[_m]-0.845*_V)), 0.59, 0.01)
check("cos 1 = 0.54", np.cos(1), 0.54, 0.0005)

# ---- review pass 3 ----
_H = sum(1/j for j in range(1, 1001))
check("harmonic solution: log 1001 = 6.909", log(1001), 6.909, 0.0005)
check("harmonic solution: H_1000 = 7.485", _H, 7.485, 0.0005)
check("harmonic solution: 1+log 1000 = 7.908", 1+log(1000), 7.908, 0.0005)
check_true("v12chaosnorm: E Y^p = exp(p(p-1)g^2 v/2), p=2 gives e^{g^2 v}", abs(2*(2-1)/2 - 1) < 1e-15)
finish()
