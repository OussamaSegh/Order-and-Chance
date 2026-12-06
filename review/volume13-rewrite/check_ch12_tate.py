"""Volume 13, Chapter 12 (Tate's thesis): the functional equation of Corollary dirichletFE checked numerically for
primitive characters modulo 3, 4, 5, 7, 8 (including complex ones), the root numbers of Exercise rootnumber, the local
integral (1-1/p)/(1-p^{-1-s}), the Hecke residue normalisation, the constant C_K of the adelic Minkowski lemma."""
import cmath, math
import mpmath as mp
from common import check, check_true, finish
mp.mp.dps = 30
def make_chars(N):
    import sympy
    units = [a for a in range(1, N) if math.gcd(a, N) == 1]
    res = []
    if N == 8:
        tabs = [{1: 1, 3: -1, 5: -1, 7: 1}, {1: 1, 3: 1, 5: -1, 7: -1}]  # (8/.) even? and (-8/.)
        for t in tabs: res.append([t.get(a % 8, 0) for a in range(N)])
        return res
    g = sympy.primitive_root(N); phi = len(units)
    for k in range(1, phi):
        w = cmath.exp(2j * math.pi * k / phi)
        tab = [0] * N
        for e in range(phi): tab[pow(g, e, N)] = w**e
        # primitive iff not induced from a divisor: for prime N or N=4 every nontrivial char is primitive
        res.append(tab)
    return res
def Lam(s, chi, N):
    a = 0 if abs(chi[N - 1] - 1) < 1e-9 else 1
    L = mp.dirichlet(s, [mp.mpc(c) for c in chi])
    return mp.pi**(-(s + a) / 2) * mp.gamma((s + a) / 2) * L, a
ok = True
for N in [3, 4, 5, 7, 8]:
    for chi in make_chars(N):
        cb = [complex(c).conjugate() for c in chi]
        tau_cb = sum(cb[c] * cmath.exp(2j * math.pi * c / N) for c in range(N))
        for s in [mp.mpf('0.3') + 2j, mp.mpf('0.7') - 1j, mp.mpf('2.5')]:
            lhs, a = Lam(s, cb, N)
            rhs, _ = Lam(1 - s, chi, N)
            rhs = (-1j)**a * tau_cb * mp.power(N, -s) * rhs
            if abs(lhs - rhs) > 1e-15 * max(1, abs(lhs)): ok = False; print("FE fails", N, chi, s, lhs, rhs)
check_true("Lambda(s, chibar) = (-i)^a tau(chibar) N^-s Lambda(1-s, chi) for all primitive chi mod 3,4,5,7,8", ok)
# root numbers of real characters
def tau(chi, N): return sum(chi[c] * cmath.exp(2j * math.pi * c / N) for c in range(N))
real = {3: [0, 1, -1], 4: [0, 1, 0, -1], 5: [0, 1, -1, -1, 1], 8: [0, 1, 0, -1, 0, -1, 0, 1]}
for N, chi in real.items():
    a = 0 if chi[N - 1] == 1 else 1
    eps = tau(chi, N) / (1j**a * math.sqrt(N))
    check(f"root number of the real character mod {N}", abs(eps - 1), 0, 1e-12)
check("tau mod 3 = i sqrt3", abs(tau(real[3], 3) - 1j * math.sqrt(3)), 0, 1e-12)
check("tau mod 8 = sqrt8", abs(tau(real[8], 8) - math.sqrt(8)), 0, 1e-12)
check("cos(2pi/5) = (sqrt5-1)/4", math.cos(2 * math.pi / 5), (math.sqrt(5) - 1) / 4, 1e-15)
# local integral
p, s = 3, 0.7
lhs = sum(p**(-k * s) * p**(-k) * (1 - 1 / p) for k in range(200))
check("int_{Z_p} |x|^s dx = (1-1/p)/(1-p^{-1-s})", lhs, (1 - 1 / p) / (1 - p**(-1 - s)), 1e-12)
check("Gamma_R(1)=1, Gamma_C(1)=1/pi", float(mp.pi**-0.5 * mp.gamma(0.5)) * math.pi * float(2 * (2 * mp.pi)**-1), 1, 1e-12)
check_true("C_K exponent: 2^{n-r1-r2} pi^{-r2} = (2/pi)^{r2} for n = r1 + 2 r2",
           all(abs(2**(r1 + 2 * r2 - r1 - r2) * math.pi**(-r2) - (2 / math.pi)**r2) < 1e-12 for r1 in range(4) for r2 in range(4)))
# ---- numbers added in the Volume 1-style rewrite ----
from fractions import Fraction as Fr
def frac_p(x, p):
    """fractional part {x}_p of a rational x: the r in Z[1/p] cap [0,1) with x - r in Z_p."""
    x = Fr(x); d = x.denominator; k = 0
    while d % p == 0: d //= p; k += 1
    if k == 0: return Fr(0)
    pk = p**k; num = (x.numerator * pow(d, -1, pk)) % pk   # x = num/pk + (p-integral)
    return Fr(num, pk)
def integral_at(x, p): return Fr(x).denominator % p != 0
check_true("opening: {7/12}_2 = 1/4, {7/12}_3 = 1/3", frac_p(Fr(7,12),2) == Fr(1,4) and frac_p(Fr(7,12),3) == Fr(1,3))
check_true("phases of 7/12: 1/4 + 1/3 - 7/12 = 0 and 90+120+150 = 360", Fr(1,4)+Fr(1,3)-Fr(7,12) == 0 and (-210) % 360 == 150)
check_true("{5/12}_2 = 3/4, {5/12}_3 = 2/3, 5/12 = 3/4 + 2/3 - 1", frac_p(Fr(5,12),2)==Fr(3,4) and frac_p(Fr(5,12),3)==Fr(2,3) and Fr(3,4)+Fr(2,3)-1==Fr(5,12))
r = frac_p(Fr(1,12),2) + frac_p(Fr(2,9),3)
check_true("example adele: {1/12}_2 = 3/4, {2/9}_3 = 2/9, r = 35/36", frac_p(Fr(1,12),2)==Fr(3,4) and frac_p(Fr(2,9),3)==Fr(2,9) and r==Fr(35,36))
from sympy import primerange
comps = {2: Fr(1,12), 3: Fr(2,9), 5: Fr(1)}
check_true("x_f - 35/36 integral at every prime < 100 (values -8/9, -3/4, 1/36, -35/36)",
           all(integral_at(comps.get(p, Fr(0)) - r, p) for p in primerange(2, 100))
           and comps[2]-r == Fr(-8,9) and comps[3]-r == Fr(-3,4) and comps[5]-r == Fr(1,36))
check_true("nearest rational: floor(0.4 - 35/36) = -1, q = -1/36, d_inf = 77/180 in [0,1)",
           math.floor(Fr(2,5) - r) == -1 and r - 1 == Fr(-1,36) and Fr(2,5) + Fr(1,36) == Fr(77,180) and 0 <= Fr(77,180) < 1)
check("int_{Z_2} |x|_2 dx = sum 2^-k 2^-k-1 = 2/3", sum(2.0**-k * 2.0**(-k-1) for k in range(80)), 2/3, 1e-15)
check("(1-1/2)/(1-2^-2) = 2/3", (1 - 0.5) / (1 - 0.25), 2/3, 1e-15)
check_true("d^x mass of every shell p^k Z_p^x is 1 (p=2,3,5; k<6)",
           all(Fr(p, p-1) * p**k * Fr(1, p**k) * Fr(p-1, p) == 1 for p in (2,3,5) for k in range(6)))
w = cmath.exp(2j*math.pi/3)
check("transform of 1_{3Zhat} at 1/9: (1 + e(1/3) + e(2/3))/9 = 0", abs((1 + w + w*w)/9), 0, 1e-15)
check_true("cosets of 9Zhat in 3Zhat: x/9 for x=3,6 gives phases e(1/3), e(2/3)", Fr(3,9)==Fr(1,3) and Fr(6,9)==Fr(2,3))
# idele example x = (5; 6 at 2; 1 elsewhere)
check_true("idele example: |x| = 5*|6|_2 = 5/2, q = 2, u_2 = 3, u_3 = 1/2 = 2 mod 3, u = 11 mod 12",
           Fr(5)*Fr(1,2) == Fr(5,2) and (11 % 4, 11 % 3) == (3, 2) and (2*2) % 3 == 1)
check("idele class figure: t = 5/2 placed at 3.5 + 1.4 log2(5/2)", 3.5 + 1.4*math.log2(2.5), 5.351, 1e-3)
# exercise c12:ex:idelesplit
q = Fr(-1)*2*Fr(1,5)
u2, u5, u3 = Fr(10)/q, Fr(1,5)/q, Fr(1)/q
check_true("ex idelesplit: content 15/2, q = -2/5, t = 15/2, u_2 = -25, u_5 = -1/2, u = 7 mod 20",
           Fr(3)*Fr(1,2)*5 == Fr(15,2) and q == Fr(-2,5) and Fr(-3)/q == Fr(15,2) and u2 == -25 and u5 == Fr(-1,2)
           and (-25) % 4 == 3 and (-pow(2,-1,5)) % 5 == 2 and 7 % 4 == 3 and 7 % 5 == 2)
# chi_4 and chi_3 at 0 and 1
chi4 = [0, 1, 0, -1]; chi3 = [0, 1, -1]
check("L(1,chi_4) = pi/4", mp.dirichlet(1, chi4), mp.pi/4, 1e-20)
check("L(0,chi_4) = 1/2", mp.dirichlet(0, chi4), 0.5, 1e-20)
check("Lambda_4(1) = 2 pi^-1 Gamma(1) pi/4 = 1/2", 2/mp.pi*mp.gamma(1)*mp.pi/4, 0.5, 1e-20)
check("Lambda_4(0) = pi^-1/2 Gamma(1/2) L(0,chi4) = 1/2", mp.pi**-0.5*mp.gamma(0.5)*mp.dirichlet(0, chi4), 0.5, 1e-20)
check("L(1,chi_3) = pi/(3 sqrt3)", mp.dirichlet(1, chi3), mp.pi/(3*mp.sqrt(3)), 1e-20)
check("L(0,chi_3) = 1/3", mp.dirichlet(0, chi3), mp.mpf(1)/3, 1e-20)
check("Lambda_3(1) = sqrt3/pi * pi/(3 sqrt3) = 1/3", mp.sqrt(3)/mp.pi*mp.pi/(3*mp.sqrt(3)), mp.mpf(1)/3, 1e-20)
check("Cesaro mean of partial sums 1,0,0,... (M=30000) -> 1/3", sum(1 for k in range(30000) if k % 3 == 0)/30000, 1/3, 1e-4)
check("Cesaro mean for chi_4: partial sums 1,1,0,0,... -> 1/2", sum(1 for k in range(40000) if k % 4 in (0, 1))/40000, 0.5, 1e-4)
# Lambda figure
check("Lambda(1/2) = -3.977", mp.pi**-0.25*mp.gamma(0.25)*mp.zeta(0.5), -3.97696622550651, 1e-12)
check("Lambda(2) = pi/6 = Lambda(-1)", mp.pi**-1*mp.zeta(2), mp.pi**0.5*mp.gamma(-0.5)*mp.zeta(-1), 1e-20)
# Mertens figure
P = 1.0
for p in primerange(2, 1001): P *= 1 - 1/p
check("prod_{p<=1000}(1-1/p) = 0.081", P, 0.08097, 1e-4)
check("e^-gamma / log 1000 = 0.0813", math.exp(-float(mp.euler))/math.log(1000), 0.08128, 1e-4)
# workshop: root number mod 5 with chi(2) = i
z = cmath.exp(2j*math.pi/5)
chi5 = {1: 1, 2: 1j, 4: -1, 3: -1j}
tau5 = sum(chi5[c]*z**c for c in range(1, 5))
eps5 = tau5/(1j*math.sqrt(5))
check("workshop: tau = 2i sin(2pi/5) - 2 sin(4pi/5)", abs(tau5 - (2j*math.sin(2*math.pi/5) - 2*math.sin(4*math.pi/5))), 0, 1e-14)
check("workshop: tau ~ -1.1756 + 1.9021i", abs(tau5 - (-1.1756 + 1.9021j)), 0, 1e-4)
check("workshop: |tau|^2 = 5 (1.3820 + 3.6180)", abs(tau5)**2, 5, 1e-13)
check("workshop: eps ~ 0.8507 + 0.5257i", abs(eps5 - (0.8507 + 0.5257j)), 0, 1e-4)
check("workshop: tau^2 = -sqrt5 (1+2i)", abs(tau5**2 + math.sqrt(5)*(1+2j)), 0, 1e-13)
check("workshop: eps^2 = (1+2i)/sqrt5", abs(eps5**2 - (1+2j)/math.sqrt(5)), 0, 1e-14)
check("workshop: eps^4 = (-3+4i)/5", abs(eps5**4 - (-3+4j)/5), 0, 1e-14)
check("workshop: 4 s1^2 - 4 s2^2 = -sqrt5", 4*math.sin(4*math.pi/5)**2 - 4*math.sin(2*math.pi/5)**2, -math.sqrt(5), 1e-14)
check("workshop: 8 s1 s2 = 2 sqrt5", 8*math.sin(4*math.pi/5)*math.sin(2*math.pi/5), 2*math.sqrt(5), 1e-14)
import sympy
X = sympy.symbols('X'); al = sympy.Rational(-3,5) + sympy.Rational(4,5)*sympy.I
check_true("workshop: minimal polynomial of (-3+4i)/5 is X^2 + 6/5 X + 1 (not integral)",
           sympy.expand((X - al)*(X - sympy.conjugate(al))) == X**2 + sympy.Rational(6,5)*X + 1)
check_true("workshop: eps^m != 1 for m <= 2000 (consistent)", all(abs(eps5**m - 1) > 1e-6 for m in range(1, 2001)))
chib = {c: complex(v).conjugate() for c, v in chi5.items()}
taub = sum(chib[c]*z**c for c in range(1, 5))
check("mission: eps(chibar) = conj eps(chi) and eps(chi) eps(chibar) = 1", abs(taub/(1j*math.sqrt(5)) * eps5 - 1), 0, 1e-14)
# Minkowski examples
check("C_K for Q(sqrt-5) = (2/pi) sqrt20 ~ 2.85", 2/math.pi*math.sqrt(20), 2.847, 1e-3)
check_true("Z[sqrt-5]: smallest norms in P=(2,1+sqrt-5) are 4 then 6",
           sorted(set(a*a+5*b*b for a in range(-6,7) for b in range(-3,4) if (a-b) % 2 == 0 and (a,b) != (0,0)))[:2] == [4, 6])
check("Q(sqrt-5): 4 sqrt20 / pi ~ 5.69", 4*math.sqrt(20)/math.pi, 5.694, 1e-3)
check("Q(i): C_K = 4/pi, threshold |z|^2 >= 8/pi ~ 2.546", 8/math.pi, 2.546, 1e-3)
check_true("Q(i): smallest norm of a nonzero element of (1+i) is 2",
           min(a*a+b*b for a in range(-4,5) for b in range(-4,5) if (a+b) % 2 == 0 and (a,b) != (0,0)) == 2)
# bridge
check_true("bridge: 31 = 2^2 + 27, 4^3 = 2 mod 31; 37 not x^2+27y^2 and 2 not a cube mod 37",
           31 == 2**2 + 27 and pow(4,3,31) == 2 and not any(x*x+27*y*y == 37 for x in range(7) for y in range(2))
           and 2 not in {pow(a,3,37) for a in range(1,37)} and 37 % 3 == 1)
check("theta(1) ~ 1.0864", float(mp.jtheta(3, 0, mp.exp(-mp.pi))), 1.0864, 1e-4)

# ---- second review pass ----
check("ex v13-extra-12-4: theta(2) = 1.003735", float(mp.jtheta(3, 0, mp.exp(-2*mp.pi))), 1.003735, 1e-6)
check("ex v13-extra-12-4: theta(1/2) = 1.419495", float(mp.jtheta(3, 0, mp.exp(-mp.pi/2))), 1.419495, 1e-6)
check("ex v13-extra-12-4: theta(1/2)/sqrt2 = 1.003735", float(mp.jtheta(3, 0, mp.exp(-mp.pi/2))/mp.sqrt(2)), 1.003735, 1e-6)
check("ex v13-extra-12-4: 2e^{-pi/2} = 0.415759, 2e^{-2pi} = 0.003735, 2e^{-8pi} < 1e-10",
      2*math.exp(-math.pi/2) + 2*math.exp(-2*math.pi), 0.415759 + 0.003735, 1e-6)
check_true("2e^{-8 pi} < 1e-10", 2*math.exp(-8*math.pi) < 1e-10)
# root-number figure: every plotted point is a root number, and every root number is plotted
import re, pathlib
fig = pathlib.Path(__file__).resolve().parents[2] / "volume13-arithmetic/figures/c12-rootnumbers.tex"
txt = fig.read_text().split("legend")[0] if "legend" in fig.read_text() else fig.read_text()
pts = []
for line in txt.splitlines():
    if line.startswith("\\fill") and "1.5" not in line.split("(")[1][:4]:
        m = re.search(r"\(([-0-9.]+),([-0-9.]+)\)", line)
        x, y = float(m.group(1)), float(m.group(2))
        if "rectangle" in line: x, y = x + 0.028, y + 0.028
        pts.append((round(x, 3), round(y, 3)))
want = []
for p in (5, 7, 11, 13):
    g = sympy.primitive_root(p)
    for k in range(1, p - 1):
        if 2*k == p - 1: continue
        wk = cmath.exp(2j*math.pi*k/(p - 1)); ch = {pow(g, e, p): wk**e for e in range(p - 1)}
        a = 0 if abs(ch[p - 1] - 1) < 1e-9 else 1
        e_ = sum(ch[c]*cmath.exp(2j*math.pi*c/p) for c in range(1, p))/(1j**a*math.sqrt(p))
        want.append((round(e_.real, 3), round(e_.imag, 3)))
check_true("root-number figure: 24 complex root numbers mod 5, 7, 11, 13 plotted where they belong",
           len(pts) == 24 and all(any(abs(x - u) + abs(y - v) < 2e-3 for (u, v) in want) for (x, y) in pts)
           and all(any(abs(x - u) + abs(y - v) < 2e-3 for (x, y) in pts) for (u, v) in want))
finish()
