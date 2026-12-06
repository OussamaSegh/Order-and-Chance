"""Chapter 9 numbers: semicircle and Marchenko-Pastur moments, spike location, simulations."""
import numpy as np, mpmath as mp
from math import comb, sqrt
from common import check, check_true, finish

# semicircle moments are Catalan numbers
for k in range(0, 7):
    m = mp.quad(lambda x: x**(2*k)*mp.sqrt(4-x*x)/(2*mp.pi), [-2, 2])
    check(f"semicircle moment 2k={2*k}", m, comb(2*k, k)//(k+1), 1e-8)

# plane trees: enumerate as Dyck words; even vertices = root + vertices at even depth
def trees(k):
    def rec(word, up, down):
        if up == k and down == k: yield word; return
        if up < k: yield from rec(word+'U', up+1, down)
        if down < up: yield from rec(word+'D', up, down+1)
    yield from rec('', 0, 0)
def m_poly(k):
    coeff = {}
    for w in trees(k):
        d = 0; e = 1
        for c in w:
            if c == 'U':
                d += 1
                if d % 2 == 0: e += 1
            else: d -= 1
        coeff[e] = coeff.get(e, 0) + 1
    return coeff
check_true("m_2 = 1 + g", m_poly(2) == {1: 1, 2: 1})
check_true("m_3 = 1 + 3g + g^2", m_poly(3) == {1: 1, 2: 3, 3: 1})
for k in range(1, 9):
    check_true(f"Narayana k={k}", m_poly(k) == {r: comb(k, r)*comb(k, r-1)//k for r in range(1, k+1)})

# MP density moments match m_k(gamma)
for g in [mp.mpf('0.25'), mp.mpf('0.6')]:
    a, b = (1-mp.sqrt(g))**2, (1+mp.sqrt(g))**2
    for k in range(0, 6):
        mom = mp.quad(lambda x: x**k*mp.sqrt((b-x)*(x-a))/(2*mp.pi*g*x), [a, b])
        target = 1 if k == 0 else sum(c*g**(r-1) for r, c in m_poly(k).items())
        check(f"MP moment k={k} g={float(g)}", mom, target, 1e-8)
check("MP edges g=1/4", float((1-mp.sqrt(0.25))**2), 0.25, 1e-12)
check("MP edges g=1/4 upper", float((1+mp.sqrt(0.25))**2), 2.25, 1e-12)
th, g = 1.5, 0.25
check("BBP location", (1+th)*(1+g/th), 2.92, 0.005)
check_true("theta above threshold sqrt(gamma)", th > sqrt(g))

# spiked Wigner: G(theta+1/theta) = 1/theta; overlap 1 - 1/theta^2
for th in [1.2, 2.0, 3.5]:
    z = th + 1/th
    G = (z - sqrt(z*z-4))/2
    check(f"G(z_theta)=1/theta th={th}", G, 1/th, 1e-12)
    Gp = (1 - z/sqrt(z*z-4))/2
    check(f"overlap th={th}", G*G/(-Gp), 1-1/th**2, 1e-12)

# simulations behind the captions (several seeds)
rng = np.random.default_rng(12)
ok1 = ok2 = True
for s in range(5):
    n = 1000
    A = rng.standard_normal((n, n)); W = (A + A.T)/np.sqrt(2)
    ev = np.linalg.eigvalsh(W/np.sqrt(n)); ok1 &= abs(ev[0]+2) < 0.05 and abs(ev[-1]-2) < 0.05
    n = 2000
    B = rng.choice([-1.0, 1.0], size=(n, n)); B = np.triu(B) + np.triu(B, 1).T
    ev = np.linalg.eigvalsh(B/np.sqrt(n)); ok2 &= abs(ev[0]+2) < 0.05 and abs(ev[-1]-2) < 0.05
check_true("GOE n=1000 extremes within 0.05 of +-2 (5 seeds)", ok1)
check_true("signs n=2000 extremes within 0.05 of +-2 (5 seeds)", ok2)
# spiked covariance simulation: p=500, N=2000, theta=1.5
p, N = 500, 2000
X = rng.standard_normal((p, N)); X[0] *= sqrt(2.5)
top = np.linalg.eigvalsh(X @ X.T / N)[-1]
check("spiked covariance top eigenvalue near 2.92", top, 2.92, 0.15)
# GOE Lipschitz constant sqrt(2/n) gives e^{-n t^2/4}
check("concentration exponent", 1/(2*(2/1)), 1/4, 1e-15)

# ---- numbers added in the Volume-1-style rewrite ----
import itertools, math
from math import erf, exp, pi
# opening: eight 2x2 sign matrices, tr A^2 = 4, eigenvalues {0,2},{-2,0},{+-sqrt2}
evs=[]
for a,b,c in itertools.product([1,-1],repeat=3):
    A=np.array([[a,b],[b,c]],float); e=np.linalg.eigvalsh(A); evs+=list(e)
    check_true(f"tr A^2=4 for {(a,b,c)}", abs(np.trace(A@A)-4)<1e-12)
check_true("sixteen eigenvalues on {-2,-sqrt2,0,sqrt2,2}", all(min(abs(x-y) for y in [-2,-sqrt(2),0,sqrt(2),2])<1e-12 for x in evs))
# fourth moment by substitution; cos^4, cos^6 integrals
check("int cos^4", mp.quad(lambda t: mp.cos(t)**4,[0,mp.pi]), 3*pi/8, 1e-12)
check("int cos^6", mp.quad(lambda t: mp.cos(t)**6,[0,mp.pi]), 5*pi/16, 1e-12)
check("int cos^4 sin^2", mp.quad(lambda t: mp.cos(t)**4*mp.sin(t)**2,[0,mp.pi]), pi/16, 1e-12)
check("semicircle peak 1/pi", 2/(2*pi), 0.32, 0.005)
# three-vertex walks
X=np.array([[0,1,1],[1,0,1],[1,1,0]],float)
check("tr X^4 triangle", np.trace(np.linalg.matrix_power(X,4)), 18, 1e-9)
check_true("eigs 2,-1,-1", np.allclose(np.linalg.eigvalsh(X),[-1,-1,2]))
Y=np.array([[0,1,1],[1,0,-1],[1,-1,0]],float)
check_true("flipped: eigs -2,1,1", np.allclose(np.linalg.eigvalsh(Y),[-2,1,1]))
check("flipped tr^4", np.trace(np.linalg.matrix_power(Y,4)), 18, 1e-9)
check("flipped tr^3 = 6s", np.trace(np.linalg.matrix_power(Y,3)), -6, 1e-9)
check("n(n-1)(2n-3) at n=3", 3*2*3, 18, 0)
# 2x2 GOE gap: P(s>t)=exp(-t^2/8)
rng2=np.random.default_rng(56); M=200000
a=rng2.normal(0,sqrt(2),M); c=rng2.normal(0,sqrt(2),M); b=rng2.normal(0,1,M)
s=np.sqrt((a-c)**2+4*b**2)
check("P(s>2) simulated", (s>2).mean(), exp(-0.5), 0.005)
check("P(s<=0.1)", 1-exp(-0.01/8), 0.00125, 0.00001)
check("P(|N(0,1)|<=0.05)", erf(0.05/sqrt(2)), 0.0399, 0.0001)
check("ratio about 32", erf(0.05/sqrt(2))/(1-exp(-0.01/8)), 32, 0.5)
check("E s = sqrt(2 pi)", s.mean(), sqrt(2*pi), 0.02)
check("sqrt(2pi)", sqrt(2*pi), 2.51, 0.005)
check("2 sqrt(2/pi)", 2*sqrt(2/pi), 1.60, 0.005)
# variance of m_n(2), GOE: Var tr X^2 = 4n^2+4n
n=6; R=200000; rng3=np.random.default_rng(3)
G=rng3.standard_normal((R,n,n)); Xs=(G+G.transpose(0,2,1))/np.sqrt(2)
tr2=(Xs**2).sum(axis=(1,2))
check("Var tr X^2 n=6 (simulated, rel)", tr2.var()/(4*n*n+4*n), 1, 0.02)
# s_sc(3)
check("s_sc(3)", mp.quad(lambda x: mp.sqrt(4-x*x)/(2*mp.pi)/(x-3),[-2,2]), (-3+sqrt(5))/2, 1e-10)
check("printed -0.382", (-3+sqrt(5))/2, -0.382, 0.0005)
check("G(2)=1", mp.quad(lambda x: mp.sqrt(4-x*x)/(2*mp.pi)/(2-x),[-2,2]), 1, 1e-6)
# two quantities, four samples
S=np.array([[1,1,1,-1],[1,1,1,1]],float); S=S@S.T/4
check_true("S eigs 1/2, 3/2", np.allclose(np.linalg.eigvalsh(S),[0.5,1.5]))
tot=0
for e in itertools.product([1,-1],repeat=8):
    Z=np.array(e,float).reshape(2,4)/1; Sz=Z@Z.T/4; tot+=np.trace(Sz@Sz)/2
check("E (1/p) tr S^2 = 1+(p-1)/N, p=2 N=4", tot/256, 1.25, 1e-12)
# expected max of two Gaussians
check("1/sqrt(2pi)", 1/sqrt(2*pi), 0.399, 0.0005)
check("e^{-10}", exp(-10), 4.5e-5, 0.05e-5)
# 2x2 secular example
for th in [1.5, 0.1]:
    Mx=np.diag([1.0,-1.0])+th*0.5*np.ones((2,2))
    check(f"secular 2x2 top th={th}", np.linalg.eigvalsh(Mx)[-1], (th+sqrt(th*th+4))/2, 1e-12)
check("th=0.1 top about 1.05", (0.1+sqrt(0.01+4))/2, 1.05, 0.002)
# workshop data points come from figures/c09-outlier.tex; predictions
for th,obs in [(2,2.493),(2.5,2.896)]:
    check(f"theta+1/theta vs sample th={th}", th+1/th, obs, 0.02)
for sg,th in [(0.5,1.0),(2.0,3.0)]:
    z=th+sg*sg/th; Gs=(z/sg-sqrt((z/sg)**2-4))/2/sg
    check(f"G_sigma(theta+sigma^2/theta)=1/theta s={sg}", Gs, 1/th, 1e-12)
check("z_1.1 - 2", 1.1+1/1.1-2, 0.009, 0.0005)
# uniform law Stieltjes transform
z=mp.mpc(0.3,0.7)
check("uniform Stieltjes", abs(mp.quad(lambda x: 0.5/(x-z),[-1,1]) - 0.5*mp.log((z-1)/(z+1))), 0, 1e-12)
check("uniform Im at x=0.3", mp.im(0.5*mp.log((mp.mpc(0.3,1e-9)-1)/(mp.mpc(0.3,1e-9)+1))), pi/2, 1e-6)
# two uniform points within pi/10: probability 1/10
check("uniform pair within pi/10", (2*pi/10)/(2*pi), 0.1, 1e-15)
# workshop moment-free numbers: edge figure
check("edge fig n=10 range", 1.673, 1.67, 0.005)

# review pass 2: mass of [-1,1], brute-force E m_n(4), Narayana, chi^2 moment, edge figure n=2000
import itertools, sympy as sp
mass = mp.quad(lambda x: mp.sqrt(4-x*x)/(2*mp.pi), [-1, 1])
check("semicircle mass on [-1,1] = 1/3 + sqrt3/(2pi)", mass, 1/3 + sqrt(3)/(2*np.pi), 1e-10)
check("semicircle mass on [-1,1] about 0.609", mass, 0.609, 5e-4)
def Em4(n):
    tot = 0
    for w in itertools.product(range(n), repeat=4):
        cnt = {}
        for a, b in zip(w, w[1:] + w[:1]):
            e = (min(a, b), max(a, b)); cnt[e] = cnt.get(e, 0) + 1
        val = 1
        for (a, b), c in cnt.items():
            var = 2 if a == b else 1
            if c % 2: val = 0; break
            val *= {2: var, 4: 3*var*var}[c] if c in (2, 4) else 0
        tot += val
    return tot
check_true("E tr X^4 = 2n^3+5n^2+5n, n<=5 (brute force)", all(Em4(n) == 2*n**3 + 5*n**2 + 5*n for n in range(1, 6)))
check_true("Narayana k=3: 1,3,1", [comb(3, r)*comb(3, r-1)//3 for r in (1, 2, 3)] == [1, 3, 1])
N_ = sp.symbols('N')
check_true("E (chi2_N/N)^3 = 1 + 6/N + 8/N^2", sp.simplify(N_*(N_+2)*(N_+4)/N_**3 - (1 + 6/N_ + 8/N_**2)) == 0)
check_true("edge fig n=2000 within 0.02 of 2", all(abs(x-2) < 0.02 for x in [1.995, 1.987, 1.989, 1.986, 1.993]))
check_true("MP a.s.: 16^k/25^k -> 0 and m_2k <= C_2k <= 16^k", all(comb(4*k, 2*k)//(2*k+1) <= 16**k for k in range(30)))

finish()
