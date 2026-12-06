"""Chapter 10 numbers: number variance, Keating-Snaith constants, log-det variance, gap expansion, zero counts."""
import mpmath as mp, numpy as np
from math import comb, factorial, log, sqrt, pi
from fractions import Fraction as F
from common import check, check_true, finish

# number variance formula vs tr M - tr M^2 (exact), and 0.84
for n, alpha in [(40, 0.3), (60, 0.125)]:
    c = lambda m: alpha if m == 0 else (np.exp(2j*np.pi*m*alpha)-1)/(2j*np.pi*m)
    M = np.array([[c(a-b) for b in range(n)] for a in range(n)])
    v = np.trace(M).real - np.trace(M@M).real
    form = 2/pi**2*sum(np.sin(pi*m*alpha)**2/m for m in range(1, n)) + 2*n/pi**2*sum(np.sin(pi*m*alpha)**2/m**2 for m in range(n, 200000))
    check(f"number variance n={n}", v, form, 1e-4)
check("binomial sd at L=1000, n=1e5", sqrt(990), 31, 0.5)

# Keating-Snaith: exact formula vs product formula, constants and (m^2)! products
def ks(n, m):
    r = F(1)
    for l in range(m):
        for i in range(1, m+1): r *= F(n+l+i, l+i)
    return r
check_true("m=1 gives n+1", all(ks(n, 1) == n+1 for n in range(1, 20)))
check_true("m=2 formula", all(ks(n, 2) == F((n+1)*(n+2)**2*(n+3), 12) for n in range(1, 20)))
def G(k):  # G(k) = prod_{j=0}^{k-2} j!
    r = 1
    for j in range(k-1): r *= factorial(j)
    return r
consts = [F(G(m+1)**2, G(2*m+1)) for m in range(1, 5)]
check_true("constants 1,1/12,1/8640,1/870912000", consts == [1, F(1, 12), F(1, 8640), F(1, 870912000)])
check_true("times (m^2)! = 1,2,42,24024", [c*factorial(m*m) for m, c in zip(range(1, 5), consts)] == [1, 2, 42, 24024])
# Monte Carlo check of E|det(I-U)|^4 for n=6 via the BHNY factorisation
rng = np.random.default_rng(3)
def gam(k, size):
    g = rng.standard_normal((size, k)) + 1j*rng.standard_normal((size, k))
    return g[:, 0]/np.linalg.norm(g, axis=1)
n = 6; Z = np.ones(400000, dtype=complex)
for k in range(1, n+1): Z *= 1 - gam(k, 400000)
check("BHNY Monte Carlo E|Z|^4 n=6", np.mean(np.abs(Z)**4)/float(ks(6, 2)), 1.0, 0.03)
# Ingham: a_2 = 6/pi^2, g_2/4! * a_2 = 1/(2 pi^2)
check("Ingham constant", 2/24*6/pi**2, 1/(2*pi**2), 1e-15)

# log-det variance for n=50: sum_k 1/2 sum_j j!/(j^2 (k)_j)
def varX(k):
    s = mp.mpf(0); term = mp.mpf(1)
    for j in range(1, 4000):
        term *= mp.mpf(j)/(k+j-1)
        s += term/j**2
    return s/2
V = sum(varX(k) for k in range(1, 51))
check("Var log|det(I-U)|, n=50", V, 2.74, 0.006)
check("1/2 log 50", 0.5*log(50), 1.96, 0.005)

# gap probability small s: 1 - s + pi^2/36 s^4
def E0(s, m=40):
    x, w = np.polynomial.legendre.leggauss(m)
    y = (x+1)*s/2; w = w*s/2
    S = np.sinc(y[:, None]-y[None, :])
    return np.linalg.det(np.eye(m) - np.sqrt(w)[:, None]*S*np.sqrt(w)[None, :])
for s in [0.05, 0.1]:
    check(f"E(0;s) expansion s={s}", (E0(s) - (1 - s))/s**4, pi**2/36, 0.02)
# p(s) = E''(s) ~ pi^2/3 s^2
h = 1e-3; s = 0.05
pp = (E0(s+h) - 2*E0(s) + E0(s-h))/h**2
check("p(s) ~ pi^2/3 s^2", pp/s**2, pi**2/3, 0.05)
# zeros between 1e6 and 1e6+5000: smooth Riemann-von Mangoldt count
def Nsmooth(T): return float(mp.siegeltheta(T)/mp.pi + 1)
check("RvM prediction 9533", Nsmooth(1e6+5000) - Nsmooth(1e6), 9533, 3)
# Montgomery/GUE: Wigner surmise integrates to 1 with mean 1
check("unitary surmise mass", mp.quad(lambda x: 32/mp.pi**2*x**2*mp.e**(-4*x*x/mp.pi), [0, mp.inf]), 1, 1e-12)
check("unitary surmise mean", mp.quad(lambda x: 32/mp.pi**2*x**3*mp.e**(-4*x*x/mp.pi), [0, mp.inf]), 1, 1e-12)

# ---- numbers added in the Volume-1-style rewrite ----
import re, os
fig = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../volume12-random-motion/figures/c10-twocircles.tex')).read()
pts = re.findall(r'\\fill\[(\w+)\] \(([-\d.]+),([-\d.]+)\)', fig)
def gaps(col, cx):
    a = np.sort([np.arctan2(float(y), float(x)-cx) % (2*pi) for c, x, y in pts if c == col])
    return np.diff(np.r_[a, a[0]+2*pi])
gi, ge = gaps('BrickRed', 0), gaps('MidnightBlue', 5)
check("opening: closest independent pair", gi.min(), 0.06, 0.005)
check("opening: widest independent gap", gi.max(), 1.2, 0.01)
check_true("opening: eigenvalue gaps in [0.25,0.75]", ge.min() >= 0.25 and ge.max() <= 0.76)
check("2pi/12", 2*pi/12, 0.52, 0.005)
d = pi/10
check("U(2): P(|phi|<pi/10)", (d-np.sin(d))/pi, 0.0016, 0.00005)
check("U(2): ratio to independent (about sixty)", 0.1/((d-np.sin(d))/pi), 60, 2)
check("half circle n=2: P(N=0)", 0.25-1/pi**2, 0.149, 0.0005)
check("half circle n=2: P(N=1)", 1-2*(0.25-1/pi**2), 0.703, 0.0005)
check("half circle n=2: p+", 0.5+1/pi, 0.818, 0.0005)
def Mmat(n, al):
    c = lambda m: al if m == 0 else (np.exp(2j*pi*m*al)-1)/(2j*pi*m)
    return np.array([[c(a-b) for b in range(n)] for a in range(n)])
p = np.sort(np.linalg.eigvalsh(Mmat(20, 0.25)))[::-1]
check_true("coins n=20: three above 0.99, twelve below 0.001", (p > 0.99).sum() == 3 and (p < 0.001).sum() == 12)
check_true("coins n=20: middle 0.955,0.718,0.280,0.046,0.004", np.allclose(p[3:8], [0.955, 0.718, 0.280, 0.046, 0.004], atol=6e-4))
check("coins n=20: variance", (p*(1-p)).sum(), 0.498, 0.0005)
check("coins n=20: binomial variance", 20*0.25*0.75, 3.75, 1e-12)
def numvar(n, L):
    al = L/n; m = np.arange(1, n); m2 = np.arange(n, 4*10**7)
    return 2/pi**2*np.sum(np.sin(pi*m*al)**2/m) + 2*n/pi**2*np.sum(np.sin(pi*m2*al)**2/m2**2)
v = numvar(100000, 1000)
check("number variance n=1e5, L=1000", v, 1.04, 0.01)
check("log(1000)/pi^2", log(1000)/pi**2, 0.70, 0.005)
check("offset above log L/pi^2", v - log(1000)/pi**2, 0.35, 0.005)
# sine kernel examples
S4 = 1/(4*np.sin(pi/8))
check("n=2 pair density at 1/2", np.sin(pi/4)**2, 0.500, 0.0005)
check("S_4(1/2)", S4, 0.653, 0.0005); check("1-S_4(1/2)^2", 1-S4**2, 0.573, 0.0005)
check("S(1/2)=2/pi", 2/pi, 0.637, 0.0005); check("1-S(1/2)^2", 1-(2/pi)**2, 0.595, 0.0005)
nb = mp.quad(lambda u: 1-mp.sinc(mp.pi*u)**2, [-0.1, 0.1])
check("neighbours within 0.1", nb, 0.0022, 0.00005)
check("2 pi^2/9 * 0.001", 2*pi**2/9*1e-3, 0.0022, 0.00005)
check("ratio to 0.2 (about ninety)", 0.2/nb, 90, 3)
check("1-S(0.1)^2 exact", 1-np.sinc(0.1)**2, 0.0325, 0.00005)
check("pi^2/3 * 0.01", pi**2/3*0.01, 0.0329, 0.00005)
def E0b(s, m=60):
    x, w = np.polynomial.legendre.leggauss(m); y = (x+1)*s/2; w = w*s/2
    return np.linalg.det(np.eye(m) - np.sqrt(w)[:, None]*np.sinc(y[:, None]-y[None, :])*np.sqrt(w)[None, :])
check("E(0;1)", E0b(1), 0.170, 0.0005); check("e^-1", np.exp(-1), 0.368, 0.0005)
check("E(0;1/2)", E0b(0.5), 0.5151, 0.00005); check("e^-1/2", np.exp(-0.5), 0.6065, 0.00005)
k2 = mp.quad(lambda a, b: 1-mp.sinc(mp.pi*(a-b))**2, [0, 0.5], [0, 0.5])/2
check("gap series k=2 term at s=1/2", k2, 0.01508, 0.000005)
k3 = -mp.quad(lambda a, b, c: mp.det(mp.matrix([[mp.sinc(mp.pi*(x-y)) for y in (a, b, c)] for x in (a, b, c)])), [0, 0.5], [0, 0.5], [0, 0.5])/6
check("gap series k=3 term at s=1/2", k3, -0.0000056, 0.0000002)
check("second term ratio (about eight)", 0.125/k2, 8.3, 0.1)
check("E(0;2)", E0b(2), 0.0035, 0.00005); check("e^-2", np.exp(-2), 0.135, 0.0005)
# the 2x2 matrix and its peeling
U2 = np.array([[1, 1j], [1j, 1]])/np.sqrt(2)
check("det(I-U) for the 2x2 example", np.linalg.det(np.eye(2)-U2).real, 2-sqrt(2), 1e-12)
check("|1-e^{i pi/4}|", abs(1-np.exp(1j*pi/4)), 0.765, 0.0005)
m = U2[:, 0]; w = np.array([1, 0])-m; c = 1-np.conj(m[0]); R = np.eye(2)-np.outer(w, w.conj())/c
check_true("peel: R^{-1}U = diag(1,-1)", np.allclose(np.linalg.solve(R, U2), np.diag([1, -1])))
check("1-1/sqrt2", 1-1/sqrt(2), 0.293, 0.0005)
check_true("second moment n=10 is 11 vs 2^10=1024", ks(10, 1) == 11 and 2**10 == 1024)
check_true("fourth moment n=2: 6 * 10/3 = 20", F(6)*F(10, 3) == 20 == ks(2, 2))
check_true("fourth moments n=1,2,3: 6,20,50", [ks(n, 2) for n in (1, 2, 3)] == [6, 20, 50])
# log-det: sd and the sampled shares (BHNY sampling, n=50)
check("sd log|det|, n=50", float(mp.sqrt(V)), 1.66, 0.005)
check("2 sd", 2*float(mp.sqrt(V)), 3.3, 0.05)
rng2 = np.random.default_rng(10); N = 10**6; lz = np.zeros(N)
for k in range(1, 51):
    r2 = rng2.beta(1, k-1, N) if k > 1 else np.ones(N)
    lz += np.log(np.abs(1-np.sqrt(r2)*np.exp(1j*rng2.uniform(0, 2*pi, N))))
x = np.sort(np.exp(2*lz))[::-1]; cs = np.cumsum(x)/x.sum()
check("n=50 sample median", np.median(x), 1.28, 0.02)
check("n=50 share above the mean (one in ten)", (x > 51).mean(), 0.10, 0.01)
check("n=50 top 1% share", cs[N//100-1], 0.57, 0.02)
# zeta dictionary
check("log(1e6/2pi)", log(1e6/(2*pi)), 11.98, 0.005)
check("log(1e21/2pi)", log(1e21/(2*pi)), 46.5, 0.05)
check("sqrt(1/2 log 1000)", sqrt(0.5*log(1000)), 1.9, 0.05)
check("log 1000", log(1000), 6.91, 0.005)
# workshop: trace moments for n=2 against the density (1-cos phi)/2pi
av = lambda g: mp.quad(lambda ph: g(ph)*(1-mp.cos(ph))/(2*mp.pi), [-mp.pi, mp.pi])
for kk, val in [(1, 1), (2, 2), (3, 5)]:
    check(f"E|tr U|^{2*kk}, n=2", av(lambda ph: (2+2*mp.cos(ph))**kk), val, 1e-10)
check("E|tr U^2|^2, n=2", av(lambda ph: 2+2*mp.cos(2*ph)), 2, 1e-10)
check("E|tr U^3|^2, n=2", av(lambda ph: 2+2*mp.cos(3*ph)), 2, 1e-10)
import itertools
def lis(pm):
    best = [1]*len(pm)
    for i in range(len(pm)):
        for j in range(i):
            if pm[j] < pm[i]: best[i] = max(best[i], best[j]+1)
    return max(best)
check_true("Rains count k=3, n=2 is 5", sum(lis(q) <= 2 for q in itertools.permutations(range(3))) == 5)
check_true("n=3 traces: 1,2,3,3", [min(j, 3) for j in (1, 2, 3, 4)] == [1, 2, 3, 3])
# new exercises
p3 = np.sort(np.linalg.eigvalsh(Mmat(3, 0.5)))
check_true("half circle n=3 coins", np.allclose(p3, [0.5-sqrt(2)/pi, 0.5, 0.5+sqrt(2)/pi]))
check("half circle n=3: P(N=0)", np.prod(1-p3), 1/8-1/pi**2, 1e-12); check("1/8-1/pi^2", 1/8-1/pi**2, 0.024, 0.0005)
check("half circle n=3: variance", (p3*(1-p3)).sum(), 0.75-4/pi**2, 1e-12); check("3/4-4/pi^2", 0.75-4/pi**2, 0.345, 0.0005)
check("0.5+sqrt2/pi", 0.5+sqrt(2)/pi, 0.950, 0.0005)

# ---- review pass 2 ----
rng3 = np.random.default_rng(11); N3 = 10**6; lz3 = np.zeros(N3)
for k in range(1, 201):
    r2 = rng3.beta(1, k-1, N3) if k > 1 else np.ones(N3)
    lz3 += np.log(np.abs(1-np.sqrt(r2)*np.exp(1j*rng3.uniform(0, 2*pi, N3))))
x3 = np.sort(np.exp(2*lz3))[::-1]
check("lorenz caption: n=200 top 1% share 75%", (np.cumsum(x3)/x3.sum())[N3//100-1], 0.75, 0.02)
check("bridge: sqrt(1/2 log 1000) about 1.9", sqrt(0.5*log(1000)), 1.86, 0.005)
finish()
